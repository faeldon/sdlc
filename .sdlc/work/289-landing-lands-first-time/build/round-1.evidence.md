# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8b3cf06e-46e0-411b-bdf3-2f94ed4b37af
Task: build

### Call 1

Command:
    ls .sdlc/work/289-landing-lands-first-time && cat .sdlc/work/289-landing-lands-first-time/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Several fixes for one change.** One `decisions.md` line can hold several asks in the person's words, and one fix round per change keeps `land-fix`'s round accounting as it is.

    ## Verification

    - `./check.sh`: ruff clean, format clean, every test passing, `claude plugin validate --strict` passing.
    - `uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_defaults.py -n auto`: the new tests for R1–R11 and R13–R15 pass.
    - `uv run --quiet --script scripts/sdlc.py drift` from the change's checkout reports nothing after `record`.
    - `uv run --quiet --script scripts/sdlc.py accept <NNN>` passes the sections for R12–R14 and R16.
    - **The person's:** land a real batch of two changes with one fix each through `/sdlc-factory:land`, and confirm both fixes are made in one train. When one ejects on a gate fault, confirm its next landing replays the resolution with no reso

    ## Boundaries

    - **Always:** gate and review a replayed resolution like any resolution, and read the far-behind bound and every fix's id from the base branch and `decisions.md`, never from the command line's words.
    - **Asks first:** nothing new. The `behind` signal puts the batch in front of the person through the existing question, and `leave one out` stays theirs.
    - **Never:** rebase or rebuild a change before the yes, replay a resolution a review or refusal ejected, replay part of a conflict, or touch a host's git config.

    ?? .sdlc/work/289-landing-lands-first-time/
    384732f0 File 2026-12-07-11
    cf8b3afd File 2026-12-07-10
    a945d19e File 2026-12-07-9

### Call 2

Command:
    ls .sdlc/work/289-landing-lands-first-time/runs; wc -l plugins/factory/scripts/*.py tests/test_land.py tests/test_train.py; grep -n "def \|SIGNAL_KINDS\|\"behind\"\|DEFAULTS = \|RUN_STEPS\|TRAIN_STEPS\|RESOLVE_RECORDS" plugins/factory/scripts/landing.py | head -200
Exit: 0
Output:
    3014:def _train_run(main: Path) -> int:
    3023:def _run_env(main: Path) -> dict[str, str]:
    3031:def _run_one(main: Path, argv: list[str], cwd: Path) -> tuple[int, dict | None, str]:
    3044:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    3073:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    3079:    def stop(reason: str, way_on: str) -> tuple[None, dict]:
    3119:    if nxt not in RUN_STEPS or not name or not reading.get("worktree"):
    3121:    templates = list(RUN_STEPS[nxt])
    3138:def _clearance_now(main: Path, reading: dict) -> dict:
    3148:def _run_end(main: Path, reading: dict, undos: list[dict], stopped: dict | None = None) -> int:
    3181:def _met_lock(result: dict) -> bool:
    3191:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    3212:def _run_loop(main: Path) -> int:
    3291:def _settle_counter(root: Path) -> None:
    3305:def _rebase_settling(
    3326:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
    3343:    marker, the agent's reply and the other records (`RESOLVE_RECORDS`), and continues, so the
    3496:    own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record, factory.UNRECORDED)
    3574:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    3604:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:

### Call 3

Command:
    sed -n 1,104p plugins/factory/scripts/landing.py
Exit: 0
Output:
        "uncommitted outside the change's folder": (
            "its worktree holds edits outside the change's folder ({rest}): commit or remove them, "
            "then rerun /sdlc-factory:land {id}"
        ),
        "HEAD isn't the landing's commit": (
            "its worktree isn't at the landing's commit, so the landing's record couldn't be saved "
            "with it: check git log in its worktree, then rerun /sdlc-factory:land {id}, or "
            "/sdlc:close {id} by hand"
        ),
        "the landing's record couldn't be added to the commit": (
            "the landing's record couldn't be saved with its commit: run git status in its worktree, "
            "then rerun /sdlc-factory:land {id}"
        ),
    }


    AMEND_OTHER = (
        "the landing's record couldn't be saved: read what the landing printed, then rerun "
        "/sdlc-factory:land {id}, or /sdlc:close {id} by hand"
    )

### Call 4

Command:
    sed -n 690,976p plugins/factory/scripts/landing.py
Exit: 0
Output:
                batch.append(entry)
        clear = bool(batch) and not any(c["signals"] for c in batch)
        trunk = factory._base(root)
        base = trunk or "the base branch"
        gated = bool(trunk) and factory._base_check(root, trunk) is not None
        question = land_question(batch, base, cfg["land"]["moves"], gated) if batch else None
        return factory.emit({
            "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
            "question": question, "shown": land_shown(batch) if batch else None,
            "auto": cfg["land"]["auto"], "limit": cfg["land"]["batch"],
            "warnings": warnings,
        })  # fmt: skip


    # What a landing files and retires, held in the change's folder until `sdlc.py close` lands it
    # in the `Close` commit: copies of `sdlc.py`'s `ENTRIES` and `RETIRE_LINE_RE`, pinned by tests.
    ENTRIES = "entries.md"


    RETIRE_RE = re.compile(r"^Retire (\d{4}-\d{2}-\d{2}-\d+):\s*(.*)$")

### Call 5

Command:
    grep -n "def _land\b\|def _land(\|\"land\": {\|def _changed_paths\|def _base(\|RESOLVE_RECORDS =\|def vouched\|def append_ledger\|def _ledger_line\|def vouch\b\|def vouch(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    231:    "land": {"auto": True, "batch": 5, "moves": 3},
    724:def _land(root: Path) -> tuple[dict, list[str]]:
    975:def _base(root: Path) -> str | None:
    1113:def _changed_paths(root: Path, base: str) -> list[str]:
    4338:def _ledger_line(change: str, record: str, text: str) -> str:
    4373:def vouched(root: Path, folder: Path, path: Path) -> bool:
    8238:RESOLVE_RECORDS = (

### Call 6

Command:
    sed -n 220,240p plugins/factory/scripts/factory.py; sed -n 715,775p plugins/factory/scripts/factory.py; sed -n 970,990p plugins/factory/scripts/factory.py; sed -n 1105,1135p plugins/factory/scripts/factory.py; sed -n 4300,4420p plugins/factory/scripts/factory.py; sed -n 8225,8260p plugins/factory/scripts/factory.py
Exit: 0
Output:
    )  # fmt: skip


    COUNTER = ".sdlc/last-id"
    # The most commits `resolve` carries past a conflict in the counter alone, so it never spins.
    RESOLVE_STEPS = 20


    # ---------------------------------------------------------------- what escaped, and old code
    #
    # The eval replays the reviewers on the diffs that let real bugs through, and the review looks at
    # code no change touches. Both read what `sdlc.py` writes (the register's `[bug]` entries, the
    # `Close` commits' `Sdlc-Fixes` and `Sdlc-Base` lines) with copies of its parsing, pinned to it by
    # tests, since this plugin's cached copy has no `sdlc.py`. Neither writes the register: a review's
    # bugs reach it only through `/sdlc:bug`.

    INBOX = Path(".sdlc") / "work" / "inbox.md"
    BUG_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[bug\]\s*(.+)$")
    NIT_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[nit\]")
    FIELD_RE = re.compile(r"^(Severity|Paths|Introduced by):\s*(.+)$")

### Call 7

Command:
    sed -n 3290,3575p plugins/factory/scripts/landing.py
Exit: 0
Output:
            factory._git(root, "rebase", "--abort")
            if named is not None:
                named[1]["stacking"] = None
                write_train(root, named[0])
            why = "a second conflict: the rebase was aborted, ship it by hand"
            plain = (
                f"its rebase conflicted a second time and was undone: /sdlc:ship {num} by hand brings "
                f"it up to date with {base}"
            )
            return _land_refused(root, folder, {}, why, plain)
        if named is not None and named[1].get("stacking"):
            _stacked_now(root, folder, named[0], named[1])
        _train_cleared(root, folder)
        head = factory._git(root, "rev-parse", "--short", "HEAD")
        return factory.emit({"change": folder.name, "resolved": resolved, "carried": carried,
                     "state": "resolved", "dropped": dropped, "head": head})  # fmt: skip


    def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
        """The landing review of round `land-<n>`, and the step it takes next: `gate` (the script's

### Call 8

Command:
    sed -n 1979,2000p plugins/factory/scripts/landing.py; sed -n 2100,2630p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if verdict["next"] == "pass":
                continue
            if verdict["next"] == "stop":
                return ejecting(name, "; ".join(verdict["problems"]), "review")
            if verdict["next"] == "accept":
                # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                cleared = checks_clearance(tree, folder, state["changes"][name])
                shown = {"clear": cleared["clear"], "why": cleared["why"]}
                return done(cleared["step"], name, verdict=verdict, checks=shown)
            return done(verdict["next"], name, verdict=verdict)
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
        """As the train turns to change `name`, each committed live change after it records the step
        `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't
        stacked, `close after` it once it is. A change mid-rebase, or whose record is a stop, is left
        as it is. For the board alone: the train never reads the record."""
        live = train_live(state)

### Call 9

Command:
    sed -n 2822,3140p plugins/factory/scripts/landing.py
Exit: 0
Output:
        templates = list(RUN_STEPS[nxt])
        if nxt == "fix" and reading.get("asked"):
            templates = templates[1:]
        verdict = reading.get("verdict") or {}
        roles = verdict.get("missing") if nxt == "review" else verdict.get("mend")
        fill = {"change": name, "by": reading.get("by"), "onto": reading.get("onto"),
                "ask": reading.get("ask")}  # fmt: skip
        groups = []
        for template in templates:
            cwd = main if template[0] == "train" or "--close" in template else Path(reading["worktree"])
            each = roles or [] if "{role}" in template else [None]
            groups.append([
                ([part.format(**fill, role=role) for part in template], cwd) for role in each
            ])  # fmt: skip
        return groups, None


    def _clearance_now(main: Path, reading: dict) -> dict:
        """`checks_clearance()` for the change a reading names, from the train's state and its
        `checks.md` as they are now; not clear when no live train names it."""

### Call 10

Command:
    sed -n 3604,3711p plugins/factory/scripts/landing.py; sed -n 238,306p plugins/factory/scripts/landing.py
Exit: 0
Output:
            snap = factory.read_snapshot(folder, done[-1]) if done else None
            base = factory._base(root)
            if snap is None or base is None:
                unseen = files
            else:
                now = factory._tree_hashes(root, base)
                unseen = [f for f in files if now.get(f) != snap.get(f)]
            if unseen:
                signals.append(
                    "a conflict resolved by sdlc.py resolve after the last review round: "
                    + ", ".join(unseen)
                )
        marker = folder / "runs" / "land-resolved"
        if marker.is_file():
            lines = marker.read_text(encoding="utf-8").splitlines()
            m = LANDED_ROUND_RE.match(lines[0].strip()) if lines else None
            n = int(m.group(1)) if m else 0
            if not n or land_verdict(root, folder, cfg, n, settled=True)["next"] != "pass":
                signals.append(LANDING_RESOLVED)
        return signals

### Call 11

Command:
    grep -n 'land-{n}.md\|land-{.*}\.md"\|"land-%\|f"land-{' plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head -40; grep -n "train-resolve" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7126:            told = evidence_mend(state["problems"], f"reviews/land-{n}/{role}.md")
    plugins/factory/scripts/factory.py:7301:        label = f"land-{land_round(folder)}" if task in LAND_TASKS else f"round-{rnd}"
    plugins/factory/scripts/factory.py:7424:        rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
    plugins/factory/scripts/factory.py:7852:    return folder / "build" / f"land-{n}.ask.md"
    5871:    "resolve": "resolve", "train-resolve": "resolve", "land-fix": "fix", "land-review": "review",
    5934:    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    5942:    "train-resolve": "resolver", "land-fix": "builder", "land-arbitrate": "arbiter",
    5948:    "land-mend": "mend", "resolve": "land", "train-resolve": "land", "land-fix": "land",
    5959:    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    5965:# What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    6016:        "train-resolve": {"main": "count base change files",
    6034:                         "decided", "resolve", "train-resolve", "land-fix", "land-review",
    6986:    fresh session of its own (`train-resolve`), told every change in the train, its spec and its
    7016:    if task == "train-resolve":
    7035:            this = " " + prompt_part("train-resolve", "this") if name == folder.name else ""
    7038:                    "train-resolve",
    7049:            "train-resolve", "main", count=len(listed), base=base, change=folder.name,
    7055:                "train-resolve", "deleted", path=each["path"], side=each["side"],
    7247:    if task == "train-resolve" and role not in (None, "resolver"):
    7248:        why = f"train-resolve runs the resolver, never the {role}: drop --role, or pass resolver"

### Call 12

Command:
    sed -n 6980,7095p plugins/factory/scripts/factory.py
Exit: 0
Output:
            main = prompt_part(
                "land-checks", "main", approved=listed(cleared["approved"]),
                current=listed(cleared["current"]), changed=listed(cleared["changed"]),
                removed=listed(cleared["removed"]),
            )  # fmt: skip
            return head + main, land_checks_path(folder, n), False
        ask = land_ask(folder, n)
        if task == "land-fix":
            if ask is None:
                return f"no fix was asked for in landing round {n}: run land-fix --ask first"
            return (
                head + prompt_part("land-fix", "main", ask=ask) + f"\n\n{check_line(folder)}",
                folder / "build" / f"land-{n}.md",
                False,
            )
        if task == "land-mend":
            cfg, _ = load_config(root)
            state = landing.land_verdict(root, folder, cfg, n)
            if state["next"] != "mend" or role not in state.get("mend", []):

### Call 13

Command:
    sed -n 7095,7160p plugins/factory/scripts/factory.py; grep -n "land-.*\.md.*evidence\|evidence_problems(root, folder, folder / \"build\"" plugins/factory/scripts/*.py | head
Exit: 0
Output:
                return _NO_FORK.format(base=base)
            return (
                head + prompt_part("land-review", "main", round=n, what=what, diff=diff),
                where / f"{role}.md",
                False,
            )
        reviews = {}
        for file in where.glob("*.md"):
            lines = file.read_text(encoding="utf-8").splitlines()
            found = opening(lines, VERDICT_RE) if file.name != VERIFIED else None
            if found:
                at, m = found
                changes = [c.group(1) for c in map(CHANGE_RE.match, lines[at + 1 :]) if c]
                reviews[file.stem] = {"verdict": m.group(1), "changes": changes}
        asked = [f"- {i}: {name}: {c}" for i, name, c in asked_changes(reviews)]
        if not asked:
            return f"landing round {n} asks for no change: there is nothing to verify"
        if (diff := _land_diff(root, base)) is None:
            return _NO_FORK.format(base=base)
        return (

### Call 14

Command:
    grep -rn "land-review\b\|\[land-review\]" plugins/factory --include=*.toml --include=*.md -l | head; grep -rn "resolved = \|^resolved" plugins/factory/prompts* 2>/dev/null | head; ls plugins/factory
Exit: 0
Output:
    (eval):1: no matches found: --include=*.toml
    agents
    NOTICE
    prompts
    README.md
    scripts
    skills

### Call 15

Command:
    ls plugins/factory/prompts; grep -rn -A3 "resolved" plugins/factory/prompts/land-review* 2>/dev/null | head -20
Exit: 0
Output:
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-fix.md
    land-review.md
    mend.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md
    plugins/factory/prompts/land-review.md:16:## resolved
    plugins/factory/prompts/land-review.md-17-
    plugins/factory/prompts/land-review.md:18:its conflicts resolved while landing, in build/land-${round}.md
    plugins/factory/prompts/land-review.md-19-
    plugins/factory/prompts/land-review.md-20-## clean
    plugins/factory/prompts/land-review.md-21-

### Call 16

Command:
    grep -n "fix" plugins/factory/skills/land/SKILL.md | head -40; grep -n "\[land\]\|moves = \|batch = \|--fix" plugins/factory/README.md docs/REFERENCE.md | head -20; cat templates/checks.md; grep -n "check" plugins/factory/agents/reviewer-test.md | head; grep -rn "a fix to one change" plugins/ skills/ docs/ | head
Exit: 0
Output:
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## <What the check proves, as its name>

    <Why only a revert could fail it, in a sentence.>

    ```sh
    <the command, asserting inside itself: grep -q, test, a script's exit code>
    ```
    26:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    34:check`; run only the named tests a finding rests on.
    37:reply, to answer it again. A test you run to check a claim is a named one, run in the foreground.
    39:## What to check
    48:  file moved, a key renamed) is an acceptance check: ask for it as a section of the change's
    49:  `checks.md` instead of a test in the suite. **Never run a check yourself**, nor anything copied
    54:  check proves is covered.
    88:When a requirement can't be tested as written (it isn't checkable, or two requirements conflict),
    109:verified: recorded in the change's `findings.md`), what is well covered, each check in
    110:`checks.md` and what you expect of it, and the test command you ran with its count.
    plugins/factory/skills/land/SKILL.md:153:the batch too, and asks for a fix to one change in it before it is gated, another impact for one

### Call 17

Command:
    sed -n 145,200p plugins/factory/skills/land/SKILL.md; sed -n 40,56p plugins/factory/agents/reviewer-test.md; sed -n 660,672p plugins/factory/README.md; sed -n 110,125p plugins/factory/README.md; sed -n 875,885p plugins/factory/README.md; sed -n 1748,1760p docs/REFERENCE.md; grep -n "checks.md\|<the command" plugins/factory/agents/builder.md | head
Exit: 0
Output:
    landing step recorded as it starts in `runs/land-step.md` for the board's landing track
    (`land-verdicts --record` adds a stop and why, a plain line over the tool's words), its acceptance
    checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved, each recording
    its step before the commit; the loop runs `accept` itself only as stacked and cleared, and the
    own (`runs/<agent>.sessions` in the change's folder; its permission mode is `.sdlc/factory.toml`'s
    `mode`, read from the base branch, see the factory's README) counts as a run of that role, its own
    read-only sub-agents as runs of theirs, never as the person's stages. A change `/sdlc-factory:land`
    landed owes `land` in place of `ship` and `close`: one approval per batch, which approves itself on a
    batch with no risk signal (`[land] auto` in `.sdlc/factory.toml`, read from the base branch, default
    on; `[land] batch`, default 5). The batch lands as a train: stacked in order, the base branch's
    check run once at the tip, each change closed in order by close's fast-forward, so the base
    branch's first-parent line reads as it does for changes landed one at a time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
    nobody gave is `auto=1` on `Sdlc-Totals`, never a stop, and its ship and close read `auto` on
    `Sdlc-Happy`, which no first-time rate counts. A landing the factory's autopilot made
    (`/sdlc-factory:autopilot`, its `[autopilot]` table in `.sdlc/factory.toml`, read from the base
    branch and off until `enabled = true`) is `by=autopilot`, `autopilot=1` on `Sdlc-Totals` beside
    `auto=`, and its ship and close read `autopilot`: three values, never read as one another, and
    79:`.sdlc/work/NNN-slug/checks.md`, one `sh` block that exits 0 while the outcome holds and leaves the tree
    95:<the command, asserting inside itself: grep -q, test, a script's exit code>
    216:never stands in for a test the repo could run, and never goes in `checks.md`.

### Call 18

Command:
    grep -n "^def \|^@pytest" tests/test_train.py | head -150
Exit: 0
Output:
    2330:def test_a_train_fix_already_made_goes_on_to_the_gate(tmp_path, capsys, monkeypatch) -> None:
    2353:def test_a_fix_the_gate_needs_is_made_before_the_gate(tmp_path, capsys, monkeypatch) -> None:
    2392:def test_train_run_starts_a_rounds_reviewers_together(tmp_path, capsys, monkeypatch) -> None:
    2418:@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    2419:def test_a_killed_train_run_resumes(tmp_path, capsys, monkeypatch) -> None:
    2467:def _killed_at_its_gate(tmp_path: Path, capsys, popen: dict, kill) -> None:
    2508:@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    2509:def test_a_train_run_killed_at_its_gate_resumes(tmp_path, capsys) -> None:
    2519:@pytest.mark.portable
    2520:@pytest.mark.skipif(os.name != "nt", reason="kills a process tree with taskkill, on Windows")
    2521:def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
    2542:def test_an_ejection_is_recorded_and_amended_in(tmp_path, capsys) -> None:
    2588:@pytest.mark.portable
    2589:def test_the_cores_train_gate_copy_reads_every_gate_line() -> None:
    2614:def test_a_stopped_trains_rows_name_it(tmp_path, capsys) -> None:
    2633:def test_an_ejection_that_cant_be_recorded_still_ejects(tmp_path, capsys) -> None:
    2649:def test_a_stop_that_cant_be_recorded_still_stops(tmp_path, capsys) -> None:
    2668:def test_a_stop_before_any_change_moved_leaves_no_row(tmp_path, capsys) -> None:
    2767:@pytest.mark.portable
    2768:@pytest.mark.parametrize("command", READ_ONLY_PASSES)

### Call 19

Command:
    sed -n 1,100p tests/test_train.py; sed -n 313,520p tests/test_train.py
Exit: 0
Output:
            assert _git(trees[k], "rev-parse", "HEAD^") == heads[k - 1], f"{k + 1} on {k}"
            own = _git(trees[k], "rev-list", f"main..{trees[k].name}").splitlines()
            assert own == list(reversed(heads[: k + 1])), "exactly changes 1..k, one commit each"
            dirty = _git(trees[k], "status", "--porcelain").splitlines()
            assert all(f".sdlc/work/{trees[k].name}/" in d for d in dirty), (
                "only the folder's records are uncommitted, for the close to amend in; nothing stashed"
            )
        stacked = readings[-1]["changes"]
        assert [stacked[t.name]["stacked"] for t in trees] == heads
        assert all(stacked[t.name]["pre"] != stacked[t.name]["stacked"] for t in trees[1:])
        assert stacked[trees[0].name]["pre"] == heads[0], "the first change didn't move"
        assert "merge" not in " ".join(_git(root, "reflog", "--format=%gs").splitlines()[:5])


    @needs_uv
    def test_a_train_of_three_lands_as_three_closes(tmp_path, capsys) -> None:
        """R9: the base branch's first-parent line reads A, Close A, B, Close B, C, Close C, and
        `closed_changes()` reads three records in that order, each `sha` its `Close`'s parent, each
        intent shipped with its metrics from its `Close` commit."""
        root, trees = _three(tmp_path)

### Call 20

Command:
    sed -n 735,800p tests/test_train.py; sed -n 885,1000p tests/test_train.py
Exit: 0
Output:
        assert argv[argv.index("--model") + 1] == "sonnet", argv
        session = out["session"]
        assert (runs / "resolver.sessions").read_text(encoding="utf-8").split() == [session]
        assert (builder.read_bytes() if builder.is_file() else None) == before, "builder's untouched"
        rows = costs.read_text(encoding="utf-8").splitlines()
        assert rows[: len(rows_before)] == rows_before
        added = [json.loads(r) for r in rows[len(rows_before) :]]
        assert [(r["role"], r["model"], r["session"]) for r in added] == [
            ("resolver", "sonnet", session)
        ], added
        code, out = _run(capsys, factory.landing.cmd_resolve, trees[1], "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert (trees[1] / "notes.txt").read_bytes() == untouched, "R10: left as the rebase left it"
        assert (trees[1] / ".sdlc" / "last-id").read_text(encoding="utf-8").strip() == "002"
        dirty = _git(trees[1], "status", "--porcelain").splitlines()
        assert not any("resolver.sessions" in d for d in dirty), "the session id went into the commit"
        committed = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/runs/resolver.sessions")
        assert committed.split() == [session]
        readings = drive_train(factory, root, capsys)
        assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]

### Call 21

Command:
    sed -n 1,200p tests/train_driver.py
Exit: 0
Output:
                n = out["verdict"]["round"]
                for role in out["verdict"]["reask"]:
                    again = reask or mend
                    if again is not None:
                        again(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                    with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n} reask\n")
            elif nxt == "fix":
                assert fix is not None, out
                if not out["asked"]:
                    code, done = _run(
                        capsys, factory.landing.cmd_land_fix, tree, num, out["ask"], False
                    )
                    assert code == 0, done
                fix(tree)
                code, done = _run(capsys, factory.landing.cmd_land_fix, tree, num, None, True)
                assert code == 0, done

### Call 22

Command:
    sed -n 798,850p tests/test_train.py; sed -n 200,260p tests/train_driver.py
Exit: 0
Output:
    plan = json.loads(Path(os.environ["TRAIN_AGENTS"]).read_text(encoding="utf-8"))
    start = time.time()
    entry = plan.get(f"{cwd.name}:{agent}") or plan.get(agent) or {}
    markers = [n for n in ("SDLC_FACTORY_AUTOPILOT_RUN", "SDLC_FACTORY_TRAIN_RUN") if n in os.environ]
    log = Path(os.environ["TRAIN_AGENTS_LOG"])
    lines = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
    calls = [json.loads(x) for x in lines]
    again = entry.get("once") and any(c["agent"] == agent and c["change"] == cwd.name for c in calls)
    if again:
        entry = {"reply": entry.get("then_reply")}
    for path, text in (entry.get("write") or {}).items():
        (cwd / path).parent.mkdir(parents=True, exist_ok=True)
        (cwd / path).write_text(text, encoding="utf-8")
    if entry.get("block"):
        flag = Path(entry["block"])
        if not flag.exists():
            flag.write_text("blocking\\n", encoding="utf-8")
            Path(entry["block"] + ".started").write_text("started\\n", encoding="utf-8")
            while True:
                time.sleep(0.2)

### Call 23

Command:
    sed -n 2267,2395p tests/test_train.py; grep -n "signal_kinds\|SIGNAL_KINDS\|def test_.*fix\|def _land_repo\|def _ready\|^def _" tests/test_land.py | head -60
Exit: 0
Output:
    3217:def _bound(root: Path, moves: int) -> None:
    3224:def _pass_behaviour(folder: Path, n: int) -> None:
    3231:def _agents_sections(text: str) -> list[str]:
    3345:def _registered(root: Path) -> Path:
    3355:def _file_idea(root: Path, register: Path, n: int) -> None:
    3510:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    3521:def _builder_edits(tree: Path, captured: dict):
    3564:def test_a_fix_asked_at_landing_is_built_gated_and_reviewed_at_depth(
    3619:def test_a_fix_amends_the_builders_new_files_and_refuses_a_stray(
    3670:def test_a_fix_commit_needs_an_ask(tmp_path, capsys) -> None:
    3723:def _already_made(root: Path, capsys, slug: str, by: str = "person") -> tuple[Path, Path, dict]:
    3743:def test_a_fix_already_made_goes_on_without_a_commit(tmp_path, capsys) -> None:
    3760:def test_a_fix_already_made_is_still_a_signal(tmp_path, capsys) -> None:
    3776:def test_a_fix_asked_with_its_land_round_folder_gone_is_not_a_traceback(
    3795:def test_a_fix_is_asked_by_its_line_in_decisions_md_never_on_a_command_line(
    3830:def test_a_fix_at_landing_is_never_landed_by_auto_later(tmp_path, capsys) -> None:
    3873:def _land_step(folder: Path) -> dict | None:
    3878:def _committed_step(tree: Path, folder: Path, rev: str = "HEAD") -> dict | None:
    4068:def _landed_holding(tmp_path: Path, capsys) -> tuple[Path, Path]:
    4308:def _ci(state: str) -> dict:

### Call 24

Command:
    sed -n 1,64p tests/test_land.py; sed -n 175,260p tests/test_land.py; sed -n 440,480p tests/test_land.py; sed -n 821,860p tests/test_land.py; sed -n 1130,1180p tests/test_land.py
Exit: 0
Output:
        text = LAND_SKILL.read_text(encoding="utf-8")
        flat = " ".join(text.split())
        assert "--impact <NNN>=<part>" in flat
        assert all(f"`{part}`" in flat for part in factory.IMPACTS), "names the four values"
        answers = factory.landing.land_question([_entry("001-a")], "main").rsplit(" (", 1)[1]
        quoted = [ln for ln in text.splitlines() if ln.startswith("> `Land <n> changes")]
        assert len(quoted) == 1 and quoted[0].endswith(f"({answers}`"), quoted
        assert "yes, with a change" in answers
        description = " ".join(text.split("description:", 1)[1].split("\n", 1)[0].split())
        assert "or the one the person gives" in description, description


    def test_no_doc_names_yes_with_a_fix() -> None:
        """275 R9: the answer is `yes, with a change` everywhere the factory or the README speaks;
        only the change folders, whose history keeps the old words, still say the old one."""
        factory_files = (ROOT / "plugins" / "factory").rglob("*")
        kept = (".md", ".py", ".toml")
        paths = [ROOT / "README.md", *(p for p in factory_files if p.is_file() and p.suffix in kept)]
        stale = [p.relative_to(ROOT).as_posix() for p in paths
                 if "yes, with a fix" in p.read_text(encoding="utf-8")]  # fmt: skip

### Call 25

Command:
    grep -rn '"fix"\]\|get("fix")\|\["fix"\]\|fix=args\|"--fix"' plugins/ scripts/ | grep -v "^plugins/factory/scripts/landing.py:2[0-9][0-9][0-9]:.*next" | head -20; grep -n "land.\(batch\|moves\)\|batch and moves" docs/REFERENCE.md plugins/factory/README.md tests/*.py | head
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2107:    fix = named[0].get("fix") if named else None
    plugins/factory/scripts/landing.py:2466:        out["fix"] = {"change": stored["change"], "ask": stored["ask"]}
    plugins/factory/scripts/landing.py:2573:    fix = state.get("fix")
    plugins/factory/scripts/factory.py:9836:    arg("--fix", metavar="NNN=R<n>", help="with --begin: the person's fix to make"),
    scripts/sdlc.py:1362:    out["fix"] = [e["id"] for e in out["entries"] if e["disposition"] == "fix"]
    scripts/sdlc.py:4412:    unanswered = found["open"] + found["fix"]
    scripts/sdlc.py:9067:    fix = [e for e in findings if e["disposition"] == "fix"]
    tests/test_autopilot.py:334:    got = ap.land_batch(tmp_path, state, [stepped, plain])
    tests/test_autopilot.py:540:    assert state["config"]["land_batch"] == 5, "land.batch fixed at --begin"
    tests/test_autopilot.py:1061:    wait, unless the ready ones already fill `land.batch`; with nothing nearly ready it begins."""
    tests/test_land.py:737:    assert "as often as main moves while landing, up to 5 times" in moving, "the base's land.moves"
    tests/test_land.py:3221:    _git(root, "commit", "-q", "-m", f"land.moves = {moves}")
    tests/test_land.py:3425:    assert cfg["land"]["moves"] == 3 and any("land.moves" in w for w in warnings), warnings
    tests/test_skills.py:194:    "sdlc-factory:land": ["factory.land", "factory.land.moves"],
    tests/test_train.py:1525:    _git(root, "commit", "-q", "-m", "land.moves = 1")
    tests/test_train.py:1616:    _git(root, "commit", "-q", "-m", "land.moves = 1")
    tests/test_train.py:2046:    """171 R13: a train that reads `stop` (past `land.moves`) stops the loop with the train's own

### Call 26

Command:
    sed -n 9820,9860p plugins/factory/scripts/factory.py; sed -n 3410,3430p tests/test_land.py; grep -n "fix" plugins/factory/scripts/board.py scripts/board.py 2>/dev/null | grep -i train | head
Exit: 0
Output:
        """R5: `[land] moves` is read from the base branch's `factory.toml`: a change that sets its
        own gets the default, and a bad value is a warning and the default."""
        root = _repo(tmp_path)
        assert factory.load_config(root)[0]["land"]["moves"] == 3, "the default"
        _git(root, "checkout", "-q", "-b", "change")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 10\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a change raises its own bound")
        assert factory.load_config(root)[0]["land"]["moves"] == 3, "never the change's own"
        _git(root, "checkout", "-q", "main")
        _bound(root, 0)
        cfg, warnings = factory.load_config(root)
        assert cfg["land"]["moves"] == 3 and any("land.moves" in w for w in warnings), warnings
        _bound(root, 2)
        assert factory.load_config(root)[0]["land"]["moves"] == 2


    # ---------------------------------------------------------------- what no review read (104)
    97:# making the person's fix sits at the rebase, as does a train stacking the change or a change

### Call 27

Command:
    sed -n 1796,1812p tests/test_train.py; grep -n "^needs_uv" tests/test_train.py; sed -n 260,330p tests/train_driver.py
Exit: 0
Output:
        on the agent's first call in that worktree alone, every later call replying `then_reply` (a
        passing one when unset) and doing nothing else. Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
        log = tmp_path / "agents.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls

### Call 28

Command:
    grep -rn 'fix="\|fix=\[' tests/ | head -30; grep -rn "cmd_train(" plugins/ tests/*.py | grep -v "def cmd_train" | grep -v "root, begin=\|root)\|root, run\|root, stop\|root, eject\|root, cancel" | head
Exit: 0
Output:
    tests/test_train.py:2283:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="auto", fix="1=R1"
    tests/test_train.py:2287:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix="1=R9"
    tests/test_train.py:2291:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix="1=R1"
    tests/test_train.py:2323:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix="1=R1"
    tests/test_train.py:2368:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix="1=R1"
    tests/test_findings.py:349:    assert " fix=" not in sdlc.findings_trailer(found["entries"])
    tests/test_evals.py:573:        ws = Path(tempfile.mkdtemp(prefix="e-", dir=parent))
    tests/test_land.py:3730:        capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person", fix="1=R1"
    plugins/factory/scripts/factory.py:9845:    return landing.cmd_train(
    plugins/factory/scripts/landing.py:5:(`cmd_train()`, its state `TRAIN_STATE` in the git common dir, and `train --run`'s loop under
    plugins/factory/scripts/landing.py:1520:    bringing the change up to date is the train's (`cmd_train()`, `resolve --onto`), never a

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for p in ["tests/test_train.py", "tests/test_land.py"]:
        f = Path(p); t = f.read_text()
        t = t.replace('fix="1=R1"', 'fix=["1=R1"]').replace('fix="1=R9"', 'fix=["1=R9"]')
        f.write_text(t)
    EOF
    grep -n 'fix=\[' tests/test_train.py tests/test_land.py
Exit: 0
Output:
    tests/test_train.py:2283:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="auto", fix=["1=R1"]
    tests/test_train.py:2287:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R9"]
    tests/test_train.py:2291:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"]
    tests/test_train.py:2323:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"]
    tests/test_train.py:2368:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"]
    tests/test_land.py:3730:        capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person", fix=["1=R1"]

### Call 30

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "fix_for_each or bad_fix or top_level_fix or stored_fix_once" 2>&1 | tail -15
Exit: 0
Output:
                    return factory.emit({"refusals": ["train --begin --fix needs --by person: a fix is "
                                                      "asked for in the person's yes"]}, 1)  # fmt: skip
    >           ident, _, ask = fix.partition("=")
                                ^^^^^^^^^^^^^
    E           AttributeError: 'list' object has no attribute 'partition'

    plugins/factory/scripts/landing.py:2422: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_train_begin_refuses_a_bad_fix[twice] - Attri...
    FAILED tests/test_train.py::test_train_begin_refuses_a_bad_fix[outsider] - At...
    FAILED tests/test_train.py::test_a_train_makes_a_fix_for_each_change_before_the_gate
    FAILED tests/test_train.py::test_train_run_makes_the_stored_fix_once - Attrib...
    FAILED tests/test_train.py::test_a_train_state_with_one_top_level_fix_still_makes_it
    FAILED tests/test_train.py::test_train_begin_refuses_a_bad_fix[unticked] - At...
    6 failed, 1 passed in 10.94s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/landing.py"); t = f.read_text()
    old_begin = t[t.index("    stored = None\n    if fix:\n"):t.index("    given, why = _persons_impacts(picked, by, impacts or [])\n")]
    new_begin = '''    stored, why = _stored_fixes(picked, by, fix or [])
        if why:
            return factory.emit({"refusals": [why]}, 1)
    '''
    t = t.replace(old_begin, new_begin)
    t = t.replace('''                          **approved[r["change"]],
                              **({"impact": given[r["change"]]} if r["change"] in given else {})}''',
    '''                          **approved[r["change"]],
                              **({"impact": given[r["change"]]} if r["change"] in given else {}),
                              **({"fix": stored[r["change"]]} if r["change"] in stored else {})}''')
    t = t.replace('''        "began": factory._utc_now(), "fix": stored,
        }  # fmt: skip
        write_train(main, state)
        out = {"state": "begun", "order": state["order"], "by": by, "base": base, "tip": tip}
        if stored:
            out["fix"] = {"change": stored["change"], "ask": stored["ask"]}
        return factory.emit(out)
    ''', '''        "began": factory._utc_now(),
        }  # fmt: skip
        write_train(main, state)
        out = {"state": "begun", "order": state["order"], "by": by, "base": base, "tip": tip}
        if stored:
            out["fixes"] = [{"change": n, "ask": stored[n]["ask"]} for n in state["order"]
                            if n in stored]  # fmt: skip
        return factory.emit(out)


    def _stored_fixes(
        picked: list[dict], by: str | None, fixes: list[str]
    ) -> tuple[dict[str, dict], str | None]:
        """The person's fixes (147 R9, 289 R8, R9), each `<NNN>=R<n>`, by change: only on `--by
        person`, each a change in the batch, one a change, and each id a ticked `(person, fix)` line
        in that change's `decisions.md`. Each is made once, as soon as its change is stacked, before
        the gate, by `train`'s `fix` step. Or why not."""
        if fixes and by != "person":
            return {}, ("train --begin --fix needs --by person: a fix is asked for in the person's "
                        "yes")  # fmt: skip
        stored: dict[str, dict] = {}
        for item in fixes:
            ident, _, ask = item.partition("=")
            at = next((r for r in picked if factory.names_change(r["change"], ident)), None)
            if at is None:
                return {}, f"--fix names {ident}, which isn't in the batch"
            if at["change"] in stored:
                return {}, (f"--fix gives {at['change']} two fixes: {stored[at['change']]['ask']}, "
                            f"{ask}: ask for both in one line of its decisions.md")  # fmt: skip
            tree = Path(at["worktree"])
            if read_fix_words(tree / factory.work_rel(tree) / at["change"], ask) is None:
                return {}, (f"{ask} isn't a `- [x] {ask} (person, fix): …` line in {at['change']}'s "
                            "decisions.md")  # fmt: skip
            stored[at["change"]] = {"ask": ask, "round": None, "done": False}
        return stored, None
    ''')
    # reading
    t = t.replace('''    fix = state.get("fix")
        for name in live:
            mine, tree = state["changes"][name], trees[name]''', '''    for name in live:
            mine, tree = state["changes"][name], trees[name]''')
    t = t.replace('''        if fix and fix["change"] == name and not fix.get("done"):
                return done("fix", name, ask=fix["ask"], asked=fix.get("round") is not None)''',
    '''        fix = _fix_of(state, name)
            if fix and not fix.get("done"):
                return done("fix", name, ask=fix["ask"], asked=fix.get("round") is not None)''')
    # _train_fix
    old_tf = t[t.index("def _train_fix("):t.index("# ---------------------------------------------------------------- the landing train")]
    new_tf = '''def _fix_of(state: dict, name: str) -> dict | None:
        """The fix a train stores for change `name`: on its own entry (289 R8), or, in a state written
        before each change kept its own, the one top-level `fix` when it names `name` (R10)."""
        mine = state["changes"].get(name) or {}
        if mine.get("fix"):
            return mine["fix"]
        old = state.get("fix")
        return old if old and old.get("change") == name else None


    def _train_fix(root: Path, folder: Path, opened: int | None = None, done: bool = False) -> None:
        """The fix a train stores for change `folder` (R9), marked as `land-fix` takes it: the round
        `--ask` opened, then done once `--commit` amended it in, so the train's `fix` step is taken
        once, and a loop killed between the two resumes past the `--ask`. On whichever form the state
        holds it (`_fix_of()`)."""
        named = train_names(root, folder)
        fix = _fix_of(named[0], folder.name) if named else None
        if not fix:
            return
        if opened is not None:
            fix["round"] = opened
        if done:
            fix["done"] = True
        write_train(root, named[0])


    '''
    t = t.replace(old_tf, new_tf)
    t = t.replace('''    cancel: bool = False,
        fix: str | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        """The landing train.''', '''    cancel: bool = False,
        fix: list[str] | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        """The landing train.''')
    t = t.replace('''    names them, in `verdict`), `fix` (the person's fix stored at `--begin --fix <NNN>=R<n>`,
        once that change sits in the stack''', '''    names them, in `verdict`), `fix` (the person's fix for a change, one `--begin --fix
        <NNN>=R<n>` each, stored on its entry, once that change sits in the stack''')
    t = t.replace('''    fix: str | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        if why := factory.by_refusal(main, by):''', '''    fix: list[str] | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        if why := factory.by_refusal(main, by):''')
    f.write_text(t)
    g = Path("plugins/factory/scripts/factory.py"); u = g.read_text()
    u = u.replace('''    arg("--fix", metavar="NNN=R<n>", help="with --begin: the person's fix to make"),''',
    '''    arg(
            "--fix",
            action="append",
            metavar="NNN=R<n>",
            help="with --begin: the person's fix to make, once for each change",
        ),''')
    g.write_text(u)
    EOF
    grep -n "fix is asked\|stored = \|_stored_fixes\|_fix_of" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2051:        why = f"landing round {n} hasn't passed: a fix is asked only after it does"
    2102:def _fix_of(state: dict, name: str) -> dict | None:
    2116:    holds it (`_fix_of()`)."""
    2118:    fix = _fix_of(named[0], folder.name) if named else None
    2425:    stored, why = _stored_fixes(picked, by, fix or [])
    2468:def _stored_fixes(
    2476:        return {}, ("train --begin --fix needs --by person: a fix is asked for in the person's "
    2613:        fix = _fix_of(state, name)
    [This command modified 2 files you've previously read: plugins/factory/scripts/landing.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 32

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py tests/test_land.py -k "fix" 2>&1 | tail -8
Exit: 0
Output:
    >       assert not factory.read_train(root)["fix"].get("done")
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'fix'

    tests/test_land.py:3750: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_fix_already_made_goes_on_without_a_commit
    1 failed, 17 passed in 96.02s (0:01:36)

### Call 33

Command:
    sed -n 3723,3760p tests/test_land.py
Exit: 0
Output:
    @needs_uv
    def test_a_fix_already_made_goes_on_without_a_commit(tmp_path, capsys) -> None:
        """181 R5: nothing edited, and the builder's report answers `FIX: ALREADY MADE` with its
        evidence: `--commit` exits 0 with nothing fixed, leaves `HEAD` as it was, and marks the
        train's stored fix done."""
        root = _repo(tmp_path)
        tree, folder, _ = _already_made(root, capsys, "made")
        head = _git(tree, "rev-parse", "HEAD")
        assert not factory.read_train(root)["fix"].get("done")
        code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
        assert code == 0, out
        assert (out["fixed"], out["already_made"], out["round"]) == ([], True, 1), out
        assert out["head"] == _git(tree, "rev-parse", "--short", "HEAD")
        assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
        assert factory.read_train(root)["fix"]["done"] is True


    @needs_uv
    def test_a_fix_already_made_is_still_a_signal(tmp_path, capsys) -> None:

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_land.py"); t = f.read_text()
    t = t.replace('''    assert not factory.read_train(root)["fix"].get("done")''', '''    assert not factory.read_train(root)["changes"][tree.name]["fix"].get("done")''')
    t = t.replace('''    assert factory.read_train(root)["fix"]["done"] is True''', '''    assert factory.read_train(root)["changes"][tree.name]["fix"]["done"] is True''')
    f.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_fix_already_made_goes_on_without_a_commit 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.76s

### Call 35

Command:
    grep -rn "SIGNAL_KINDS\|\"held\", \"unread\"\|auto_off" plugins/factory/scripts/autopilot.py tests/*.py plugins/factory/README.md docs/*.md | head -20
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:194:    kinds = {*factory.landing.SIGNAL_KINDS, *RISK_FACTORS}
    plugins/factory/scripts/autopilot.py:195:    base_risk = {**{k: RISK_OTHER for k in factory.landing.SIGNAL_KINDS}, **RISK_WEIGHTS}
    tests/test_autopilot.py:230:    base = {k: ap.RISK_OTHER for k in factory.landing.SIGNAL_KINDS}
    tests/test_autopilot.py:258:    `SIGNAL_KINDS`; and `land-check` prints them as `signal_kinds`."""
    tests/test_autopilot.py:289:    assert set(kinds) <= set(L.SIGNAL_KINDS)
    tests/test_autopilot.py:290:    assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"

### Call 36

Command:
    sed -n 250,300p tests/test_autopilot.py; grep -n "risk\]\|RISK_OTHER\|signal kinds\|kinds" plugins/factory/README.md | head
Exit: 0
Output:
        kinds: list[str] = []
        signals, _ = L.land_signals(
            folder, root, "ESCALATE", {"land": {"auto": False}}, pre, unreviewed=None, kinds=kinds
        )
        assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
        assert set(kinds) <= set(L.SIGNAL_KINDS)
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
        assert kinds[signals.index("impact: major")] == "impact"
        assert kinds[signals.index(L.LANDING_FIXED)] == "fixed"
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (None, "boom"))
        kinds = []
        signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)
        assert kinds == ["unread"] and len(signals) == 1
        # `land-check` prints each change's kinds beside its signals.
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (pre, ""))
        monkeypatch.setattr(
            factory,
    686:[autopilot.risk_weights]                   # each landed change's signal kinds; any other is 1
    813:(`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
    814:(`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.

### Call 37

Command:
    sed -n 3205,3230p tests/test_land.py; sed -n 300,315p tests/test_autopilot.py
Exit: 0
Output:
        )
        _recorded(folder / "reviews" / f"land-{n}" / "behaviour.md")


            factory,
            "ready",
            lambda root: [{"change": NAME, "worktree": str(root), "decision": "READY", "overlaps": []}],
        )
        monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])
        monkeypatch.setattr(L, "unrecovered", lambda paths, recover: [])
        monkeypatch.setattr(L, "land_question", lambda *a, **k: "the question")
        monkeypatch.setattr(L, "land_shown", lambda batch: "shown")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        entry = out["batch"][0]
        assert (
            len(entry["signal_kinds"]) == len(entry["signals"]) and "sensitive" in entry["signal_kinds"]
        )


    def test_autopilot_holds_a_change_with_a_person_step(tmp_path, monkeypatch) -> None:

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_autopilot.py"); t = f.read_text()
    old = '''        folder, root, "ESCALATE", {"land": {"auto": False}}, pre, unreviewed=None, kinds=kinds
        )'''
    new = '''        folder, root, "ESCALATE", {"land": {"auto": False}}, pre, unreviewed=None, kinds=kinds,
            behind=(25, ["src/a.py"]),
        )'''
    assert old in t
    t = t.replace(old, new)
    f.write_text(t)

    f = Path("tests/test_land.py"); t = f.read_text()
    anchor = '''def _pass_behaviour(folder: Path, n: int) -> None:'''
    new = '''def _behind_by(root: Path, n: int, start: int = 0) -> None:
        """The base branch moves on by `n` commits, the first of them editing README.md's last line,
        which the change's first line leaves alone."""
        for k in range(start, start + n):
            if k == 0:
                (root / "README.md").write_text("one\\ntwo\\nthree, said main\\n", encoding="utf-8")
                _git(root, "commit", "-q", "-am", "main edits README")
            else:
                _move(root, k)


    def _behind_entry(root: Path, capsys) -> dict:
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0, batch
        return batch["batch"][0]


    @needs_uv
    def test_a_far_behind_change_signals_behind(tmp_path, capsys) -> None:
        """289 R1: a change 19 commits behind the base (bound 20) has no `behind` signal; at 25 it
        has one, naming the count, a path both changed, and `leave one out`, so the batch isn't clear;
        and `land-check`'s `signal_kinds` names it."""
        root = _repo(tmp_path)
        tree = _ready(root, "stale", "stale's one")
        _behind_by(root, 19)
        entry = _behind_entry(root, capsys)
        assert "behind" not in entry["signal_kinds"], entry["signals"]
        _behind_by(root, 6, start=19)
        entry = _behind_entry(root, capsys)
        assert entry["change"] == tree.name and "behind" in entry["signal_kinds"], entry
        said = entry["signals"][entry["signal_kinds"].index("behind")]
        assert "25 commits behind main" in said and "README.md" in said, said
        assert "leave one out" in said, said
        assert "elsewhere-" not in said, "only the paths both sides changed"
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert batch["clear"] is False
        assert "behind" in factory.landing.SIGNAL_KINDS


    def test_the_behind_bound_is_the_base_branchs(tmp_path) -> None:
        """289 R2: `[land] behind` is read from the base branch alone, a whole number above 0,
        default 20; a change's own is never read, and a bad value warns and leaves the default."""
        root = _repo(tmp_path)
        assert factory.load_config(root)[0]["land"]["behind"] == 20, "the default"
        _git(root, "checkout", "-q", "-b", "change")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "factory.toml").write_text("[land]\\nbehind = 5\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a change lowers its own bound")
        assert factory.load_config(root)[0]["land"]["behind"] == 20, "never the change's own"
        _git(root, "checkout", "-q", "main")
        for bad in ("0", "true", '"5"'):
            (root / ".sdlc").mkdir(exist_ok=True)
            (root / ".sdlc" / "factory.toml").write_text(f"[land]\\nbehind = {bad}\\n", "utf-8")
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", f"land.behind = {bad}")
            cfg, warnings = factory.load_config(root)
            assert cfg["land"]["behind"] == 20, bad
            assert any("land.behind" in w for w in warnings), (bad, warnings)
        (root / ".sdlc" / "factory.toml").write_text("[land]\\nbehind = 5\\n", encoding="utf-8")
        _git(root, "commit", "-q", "-am", "land.behind = 5")
        assert factory.load_config(root)[0]["land"]["behind"] == 5


    ''' + anchor
    t = t.replace(anchor, new, 1)
    f.write_text(t)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_land.py tests/test_autopilot.py -k "far_behind or behind_bound or every_signal_has_a_kind" 2>&1 | tail -8
Exit: 0
Output:
    E           001-stale and 'behind' in [])

    tests/test_land.py:3253: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - TypeError: lan...
    FAILED tests/test_land.py::test_the_behind_bound_is_the_base_branchs - KeyErr...
    FAILED tests/test_land.py::test_a_far_behind_change_signals_behind - Assertio...
    3 failed in 2.82s

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    g = Path("plugins/factory/scripts/factory.py"); u = g.read_text()
    u = u.replace('''    "land": {"auto": True, "batch": 5, "moves": 3},''', '''    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},''')
    old = u[u.index("def _land(root: Path)"):u.index("def _gate_jobs(")]
    new = '''def _land(root: Path) -> tuple[dict, list[str]]:
        """`[land]` as the base branch holds it: `auto`, whether a batch with no risk signal lands
        without asking, `batch`, the most changes one landing takes, `moves`, the most times a
        landing follows the base branch moving under a change before it closes, and `behind`, how
        many commits behind the base branch a change is before `land-check` signals it (289 R1). A
        change can't turn any of them for itself."""
        table = _base_factory(root).get("land", {})
        out, warnings = dict(DEFAULTS["land"]), []
        if not isinstance(table, dict):
            return out, ["land must be a table of auto, batch, moves and behind"]
        for key, value in table.items():
            if key == "auto" and isinstance(value, bool):
                out["auto"] = value
            elif (
                key in ("batch", "moves", "behind")
                and isinstance(value, int)
                and not isinstance(value, bool)
                and value > 0
            ):
                out[key] = value
            else:
                warnings.append(
                    f"land.{key} must be auto = true|false, batch, moves or behind = a whole number"
                )
        return out, warnings


    '''
    u = u.replace(old, new)
    g.write_text(u)

    f = Path("plugins/factory/scripts/landing.py"); t = f.read_text()
    t = t.replace('''    "sensitive", "irreversible", "issue", "ci", "impact", "escalated", "open", "assumed",''',
    '''    "sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open", "assumed",''')
    t = t.replace('''    unreviewed: list[str] | None = (),
        kinds: list[str] | None = None,
    ) -> tuple[list, list]:''', '''    unreviewed: list[str] | None = (),
        kinds: list[str] | None = None,
        behind: tuple[int, list[str]] | None = None,
    ) -> tuple[list, list]:''')
    t = t.replace('''    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
        the same order (216 R25)."""
        signals, excluded = [], []''', '''    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
        the same order (216 R25). `behind` is how far the change's branch is behind the base branch
        and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
        commits or more (289 R1): advice, never an exclusion."""
        signals, excluded = [], []''')
    t = t.replace('''        add("ci", said + (f": {ci['url']}" if ci.get("url") else ""))
        impact = read_impact(folder)''', '''        add("ci", said + (f": {ci['url']}" if ci.get("url") else ""))
        bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
        if behind and behind[0] >= bound:
            count, shared = behind
            both = f"; both changed {', '.join(shared[:5])}" if shared else ""
            add("behind", f"{count} commits behind {factory._base(worktree) or 'the base branch'}"
                f"{both}: leave one out to rebuild it on today's base")  # fmt: skip
        impact = read_impact(folder)''')
    t = t.replace('''        kinds: list[str] = []
            signals, excluded = land_signals(
                folder, worktree, r["decision"], cfg, pre or {}, unreviewed=unreviewed, kinds=kinds
            )''', '''        kinds: list[str] = []
            signals, excluded = land_signals(
                folder, worktree, r["decision"], cfg, pre or {}, unreviewed=unreviewed, kinds=kinds,
                behind=_behind_base(worktree, base) if base else None,
            )''')
    t = t.replace('''def cmd_land_check(root: Path, idents: list[str]) -> int:''', '''def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
        """How many commits the base branch has that the change's branch lacks, and the paths both
        the change (`factory._changed_paths()`) and the base changed since their merge base, each
        read with `-z` and compared as POSIX paths (289 R1). (0, []) when git can't tell."""
        branch = factory.current_branch(worktree)
        count = factory._git(worktree, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{base}")
        if not (count and count.isdigit()):
            return 0, []
        fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD")
        moved = _z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,
                           f"refs/heads/{base}") if fork else None  # fmt: skip
        mine = set(factory._changed_paths(worktree, base))
        return int(count), [p for p in moved or [] if p in mine]


    def cmd_land_check(root: Path, idents: list[str]) -> int:''')
    f.write_text(t)
    EOF
    grep -n "def current_branch\|def _z_listing" plugins/factory/scripts/*.py; uv run --group dev pytest -q -n 3 tests/test_land.py tests/test_autopilot.py -k "far_behind or behind_bound or every_signal_has_a_kind" 2>&1 | tail -8
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1762:def _z_listing(root: Path, *args: str) -> list[str] | None:
    plugins/factory/scripts/factory.py:576:def current_branch(root: Path) -> str:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...                                                                      [100%]
    3 passed in 19.43s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_train.py -k "keeps_its_stages" 2>&1 | tail -6
Exit: 0
Output:
    E       KeyError: 'conflict'

    tests/test_train.py:959: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_stack_conflict_keeps_its_stages_and_records_its_resolution
    1 failed, 208 deselected in 4.48s

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/landing.py"); t = f.read_text()
    old = '''        if files:
                factory._record_land(root, folder, "stack")
                return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
                             "onto": onto, "round": factory.land_round(folder)})  # fmt: skip'''
    new = '''        if files:
                # What each side held, read as the rebase stops, before any agent can stage (289 R3).
                mine["conflict"] = _conflict_stages(root)
                write_train(root, state)
                factory._record_land(root, folder, "stack")
                return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
                             "onto": onto, "round": factory.land_round(folder)})  # fmt: skip'''
    assert old in t; t = t.replace(old, new)

    old = '''    own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record, factory.UNRECORDED)'''
    new = '''    own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record, factory.UNRECORDED,
               LAND_RESOLUTION)  # fmt: skip'''
    assert old in t; t = t.replace(old, new)

    old = '''    for f in [*files, *carried]:
            factory._git(root, "add", "--", f)
        # The resolution's marker'''
    new = '''    kept = named[1].get("conflict") if named is not None else None
        if kept:
            _write_resolution(root, folder, n, kept)
        for f in [*files, *carried]:
            factory._git(root, "add", "--", f)
        # The resolution's marker'''
    assert old in t; t = t.replace(old, new)

    old = '''    if done.returncode:
            factory._git(root, "rebase", "--abort")
            if named is not None:
                named[1]["stacking"] = None
                write_train(root, named[0])'''
    new = '''    if named is not None:
            named[1].pop("conflict", None)
            named[1].pop("replayed", None)
        if done.returncode:
            factory._git(root, "rebase", "--abort")
            if named is not None:
                named[1]["stacking"] = None
                write_train(root, named[0])'''
    assert old in t; t = t.replace(old, new)

    old = '''    if named is not None and named[1].get("stacking"):
            _stacked_now(root, folder, named[0], named[1])
        _train_cleared(root, folder)'''
    new = '''    if named is not None and named[1].get("stacking"):
            _stacked_now(root, folder, named[0], named[1])
        elif named is not None:
            write_train(root, named[0])
        _train_cleared(root, folder)'''
    assert old in t; t = t.replace(old, new)

    old = '''def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:'''
    new = '''# A train's resolution of a stack conflict (289 R4): `land-<n>`, then one line for each conflicted
    # path, `<stage-2 id> <stage-3 id> <resolved blob id> <path>` (`-` for a side or a result that
    # isn't there), the ids first so a path with a space reads. Vouched by the records ledger, kept in
    # the change's pre-train commit by a gate's ejection, and replayed on its next stack while each
    # path's sides are the same (`_replay()`).
    LAND_RESOLUTION = Path("runs") / "land-resolution"


    def _conflict_stages(root: Path) -> dict[str, list[str]]:
        """Each conflicted path's stage-2 and stage-3 blob ids (`-` for a side that isn't there),
        from `git ls-files -u -z`, read once as the rebase stops."""
        found: dict[str, list[str]] = {}
        for row in (factory._git(root, "ls-files", "-u", "-z") or "").split("\\0"):
            meta, tab, path = row.partition("\\t")
            parts = meta.split()
            if tab and len(parts) == 3 and parts[2] in ("2", "3"):
                found.setdefault(path, ["-", "-"])[int(parts[2]) - 2] = parts[1]
        return found


    def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
        """`LAND_RESOLUTION` for round `n`: each path's kept stage ids and its resolved file's blob,
        written into the object store (`hash-object -w`) so a later stack can replay it. Its ledger
        line goes first; a record the ledger can't vouch for is never written."""
        lines = [f"land-{n}"]
        for path, (ours, theirs) in kept.items():
            blob = factory._git(root, "hash-object", "-w", "--", path) if (root / path).is_file() else None
            lines.append(f"{ours} {theirs} {blob or '-'} {path}")
        text = "\\n".join(lines) + "\\n"
        target = folder / LAND_RESOLUTION
        try:
            factory._vouch(root, folder, target, text)
        except OSError:
            return
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\\n")


    def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:'''
    assert old in t; t = t.replace(old, new)
    f.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "keeps_its_stages" 2>&1 | tail -6
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 208 deselected in 4.34s

### Call 42

Command:
    grep -n "^def _git\b\|^def _git(" -A 14 plugins/factory/scripts/factory.py; sed -n "$(grep -n 'def _amend_record' plugins/factory/scripts/landing.py | cut -d: -f1),+24p" plugins/factory/scripts/landing.py; grep -n "def ready" -A 30 plugins/factory/scripts/factory.py | grep -n "stage\|shipped" | head
Exit: 0
Output:
        if dirty is None:
            return "git status couldn't be read"
        rel = folder.relative_to(root).as_posix() + "/"
        stray = [p for p in dirty if not p.startswith(rel) and p not in also]
        if stray:
            return f"uncommitted outside the change's folder: {', '.join(stray)}"
        if dirty:
            if f"\n{factory.LANDED}: " not in "\n" + (
                factory._git(root, "log", "-1", "--format=%B") or ""
            ):
                return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
            factory._git(root, "add", "--", rel, *also)
            if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
                return "the landing's record couldn't be added to the commit"
        return None


    def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:
    11:7590-        # `shipped` with its worktree still open: a landing stopped after its commit, to finish.
    12:7591-        if meta.get("stage") not in ("test", "shipped") or decision is None:

### Call 43

Command:
    grep -rn "vouched" tests/test_records_ledger.py tests/test_modules.py | head; grep -n "def vouched" -A 3 scripts/factory_records.py
Exit: 0
Output:
    tests/test_records_ledger.py:67:    assert factory.vouched(root, folder, record)
    tests/test_records_ledger.py:74:def test_vouched_reads_the_ledger_alone(tmp_path, capsys) -> None:
    tests/test_records_ledger.py:76:    another change's folder, or at another record path, are unvouched; a missing ledger, or one
    tests/test_records_ledger.py:85:    assert factory.vouched(root, folder, record)
    tests/test_records_ledger.py:88:    assert not factory.vouched(root, folder, record)
    tests/test_records_ledger.py:91:    assert factory.vouched(root, folder, record)
    tests/test_records_ledger.py:96:    assert not factory.vouched(root, other.parent.parent, other), "another change's"
    tests/test_records_ledger.py:99:    assert not factory.vouched(root, folder, moved), "another record path"
    tests/test_records_ledger.py:110:    assert factory.vouched(root, folder, record), "a garbled line is skipped"
    tests/test_records_ledger.py:112:    assert not factory.vouched(root, folder, record), "no ledger vouches nothing"
    1255:def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:
    1256-    """Whether `ledger` holds the line for this version of the record, as `factory.py`'s
    1257-    `vouched()` reads it: a missing or unreadable ledger vouches nothing, a garbled line is
    1258-    skipped."""

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_train.py"); t = f.read_text()
    old = '''    assert _git(trees[1], "show", f"HEAD:{rel}").startswith("land-1\\n") or _git(
            trees[1], "show", f"HEAD:{rel}"
        ).startswith("land-1"), "kept on a gate's ejection"'''
    assert old in t
    t = t.replace(old, '''    assert _git(trees[1], "show", f"HEAD:{rel}").startswith("land-1"), "kept on a gate's ejection"''')
    old = '''    assert _git(second, "status", "--porcelain") == "" or all(
            rel not in ln for ln in _git(second, "status", "--porcelain").splitlines()
        ), "committed with the rest"
        assert "conflict" not in factory.read_train(root)["changes"][second.name] or not (
            factory.read_train(root)["changes"][second.name]["conflict"]
        ), "cleared once resolved"'''
    assert old in t
    t = t.replace(old, '''    assert not any(rel in ln for ln in _git(second, "status", "--porcelain").splitlines())
        assert not factory.read_train(root)["changes"][second.name].get("conflict"), "cleared"''')
    f.write_text(t)
    d = Path("tests/train_driver.py"); u = d.read_text()
    old = '''        elif nxt == "resolve":
                assert resolve is not None, out
                resolve(tree, out["files"])'''
    assert old in u
    u = u.replace(old, '''        elif nxt == "resolve":
                # A replayed resolution (289 R6) is already written: only `--continue` runs.
                if not out.get("replayed"):
                    assert resolve is not None, out
                    resolve(tree, out["files"])''')
    u = u.replace('''`resolve(tree, files)` writes a resolution;''', '''`resolve(tree, files)` writes a resolution, unless the reading says it was `replayed`;''')
    d.write_text(u)
    EOF
    uv run --group dev pytest -q -n 5 tests/test_train.py -k "keeps_its_resolution or drops_it or replayed or replay" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: assert (None is None and [[['agent', '...--continue']]] == [[['resolve',...--continue']]]
    E
    E         At index 0 diff: [['agent', '002-b', '--task', 'train-resolve']] != [['resolve', '002-b', '--continue']]
    E         Left contains one more item: [['resolve', '002-b', '--continue']]
    E         Use -v to get more diff)
    E       KeyError: 'replayed'
    E       AssertionError: the resolver ran on a replayed resolution: ['README.md']
    E       AssertionError: a resolution a review stopped on is never replayed
    E       assert '.sdlc/work/002-second/runs/land-resolution' not in ['.sdlc/work/002-second/build/land-1.behaviour.evidence.md', '.sdlc/work/002-second/build/land-1.gate.md', '.sdlc/work...rk/002-second/build/round-1.files', '.sdlc/work/002-
    E        +  where ['.sdlc/work/002-second/build/land-1.behaviour.evidence.md', '.sdlc/work/002-second/build/land-1.gate.md', '.sdlc/work...rk/002-second/build/round-1.files', '.sdlc/work/002-second/build/round-1.md', '.sdlc/work/002-second/
    E        +    where <built-in method splitlines of str object at 0x826f57200> = '.sdlc/work/002-second/build/land-1.behaviour.evidence.md\n.sdlc/work/002-second/build/land-1.gate.md\n.sdlc/work/002-...rk/002-second/runs/land-step.md\n.sdlc/
    FAILED tests/test_train.py::test_train_run_skips_the_resolver_on_a_replay - A...
    FAILED tests/test_train.py::test_a_resolution_whose_side_changed_is_not_replayed
    FAILED tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack
    FAILED tests/test_train.py::test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it
    4 failed, 5 passed in 36.72s

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    g = Path("plugins/factory/scripts/factory.py"); u = g.read_text()
    old = u[u.index("def vouched(root: Path, folder: Path, path: Path) -> bool:"):u.index("# The roles whose agents can edit the change's worktree")]
    new = '''def vouched(root: Path, folder: Path, path: Path) -> bool:
        """Whether the record at `path`, in change `folder`, is one the script wrote: a ledger line
        names this change, this record's path and the hash of the file as it stands. A missing or
        unreadable file or ledger vouches nothing, and a line that won't parse is skipped."""
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return False
        return vouched_text(root, folder, path.relative_to(folder).as_posix(), text)


    def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
        """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
        names change `folder`, `record` (its POSIX path from the folder) and `text`'s hash."""
        where = _slot_dir(root)
        if where is None:
            return False
        try:
            want = json.loads(_ledger_line(folder.name, record, text))
            lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError, ValueError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True
            except ValueError:
                continue
        return False


    '''
    u = u.replace(old, new)
    g.write_text(u)

    f = Path("plugins/factory/scripts/landing.py"); t = f.read_text()
    # --onto: replay
    old = '''            mine["conflict"] = _conflict_stages(root)
                write_train(root, state)'''
    new = '''            mine["conflict"] = _conflict_stages(root)
                mine["replayed"] = _replay(root, folder, mine)
                write_train(root, state)'''
    assert old in t; t = t.replace(old, new)
    # _replay function, after _write_resolution
    old = '''def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:'''
    new = '''def _replay(root: Path, folder: Path, mine: dict) -> bool:
        """A resolution an earlier stack of this change kept (`LAND_RESOLUTION` in its pre-train
        commit, which only a gate's ejection or a stop leaves there) written again over the conflict
        the rebase just stopped on, as bytes, nothing staged, only when every condition holds: the
        record is vouched, names exactly the paths `mine["conflict"]` holds with the same stage-2 and
        stage-3 ids, every path has both sides (no modify/delete), and every result blob is still in
        the object store. Else nothing is written: True when it was replayed (289 R6)."""
        kept, pre = mine.get("conflict") or {}, mine.get("pre")
        if not kept or not pre:
            return False
        rel = folder.relative_to(root).as_posix() + "/" + LAND_RESOLUTION.as_posix()
        shown = subprocess.run(["git", "-C", str(root), "show", f"{pre}:{rel}"], capture_output=True)
        try:
            text = shown.stdout.decode("utf-8") if shown.returncode == 0 else ""
        except UnicodeDecodeError:
            return False
        if not text or not factory.vouched_text(root, folder, LAND_RESOLUTION.as_posix(), text):
            return False
        results: dict[str, str] = {}
        for line in text.splitlines()[1:]:
            parts = line.split(" ", 3)
            if len(parts) != 4 or kept.get(parts[3]) != parts[:2] or "-" in parts[:3]:
                return False
            results[parts[3]] = parts[2]
        if set(results) != set(kept):
            return False
        blobs = {}
        for path, sha in results.items():
            got = subprocess.run(["git", "-C", str(root), "cat-file", "blob", sha], capture_output=True)
            if got.returncode:
                return False
            blobs[path] = got.stdout
        for path, data in blobs.items():
            (root / path).write_bytes(data)
        return True


    def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:'''
    assert old in t; t = t.replace(old, new, 1)
    # reading: resolve carries replayed
    old = '''        if factory._rebasing(tree):
                return done("resolve", name, files=factory._conflicted(tree), round=factory.land_round(
                    tree / factory.work_rel(tree) / name))  # fmt: skip'''
    new = '''        if factory._rebasing(tree):
                return done("resolve", name, files=factory._conflicted(tree), round=factory.land_round(
                    tree / factory.work_rel(tree) / name), replayed=bool(mine.get("replayed")))  # fmt: skip'''
    assert old in t; t = t.replace(old, new)
    # run plan
    old = '''    if nxt == "fix" and reading.get("asked"):
            templates = templates[1:]'''
    new = '''    if nxt == "fix" and reading.get("asked"):
            templates = templates[1:]
        if nxt == "resolve" and reading.get("replayed"):
            templates = templates[1:]  # the kept resolution is written: no resolver (289 R6)'''
    assert old in t; t = t.replace(old, new)
    # eject
    old = '''    if mine.get("pre"):
            factory._record_land(tree, folder, "eject", [f"ejected from the train: {reason}"])'''
    new = '''    if mine.get("pre"):
            if cause != "gate":
                # A resolution a review or a refusal stopped on is never replayed (289 R5).
                (folder / LAND_RESOLUTION).unlink(missing_ok=True)
            factory._record_land(tree, folder, "eject", [f"ejected from the train: {reason}"])'''
    assert old in t; t = t.replace(old, new)
    old = '''    mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
                    failed=None)  # fmt: skip'''
    new = '''    mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
                    failed=None, conflict=None, replayed=None)  # fmt: skip'''
    assert old in t; t = t.replace(old, new)
    f.write_text(t)
    EOF
    uv run --group dev pytest -q -n 5 tests/test_train.py -k "keeps_its_resolution or drops_it or replayed or replay or keeps_its_stages" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    10 passed in 35.25s

### Call 46

Command:
    grep -rn "land-resolved" plugins/ scripts/ | grep -v "^\S*:\s*#" | head -20; cat plugins/factory/prompts/land-review.md | head -30; grep -n "def prompt_part" -A 15 plugins/factory/scripts/factory.py | head -25
Exit: 0
Output:
    ## asked

    the builder made a fix the person asked for while landing, in build/land-${round}.md. The person asked: ${ask}
    6112:def prompt_part(name: str, key: str, /, **values: object) -> str:
    6113-    """Part `key` of prompt file `name`, its placeholders filled with `values`, each as it is: the
    6114-    filled text is never read for placeholders. `_task()` has refused a file that doesn't match
    6115-    before any part is asked for, so a mismatch here is the script's own bug. `name` and `key`
    6116-    are positional, so a placeholder may be called either."""
    6117-    parts = _prompt_file(name)
    6118-    if isinstance(parts, str):
    6119-        raise ValueError(parts)
    6120-    if values.keys() != PROMPT_PARTS[name][key]:
    6121-        raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
    6122-    return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})
    6123-
    6124-
    6125-# The person's words for a revised spec draft, written to `decisions.md` before the run's gate:
    6126-# the only way free text reaches an agent session, never through a shell argument.
    6127-REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")

### Call 47

Command:
    grep -n '"land-review": {' -A 8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    6030:        "land-review": {"main": "round what diff", "rebased": "base why", "resolved": "round",
    6031-                        "clean": "", "asked": "round ask"},
    6032-        "land-arbitrate": {"main": "round diff"},
    6033-        "land-checks": {"main": "approved current changed removed"},
    6034-        "autopilot": {"wave": "brief", "intent": "brief seed template"},
    6035-    }.items()
    6036-}  # fmt: skip
    6037-# The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    6038-# mend the landing review's.

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_train.py"); t = f.read_text()
    old = '''    assert not (folder / "build" / f"land-{n}.md").exists(), "no resolver's report"
    '''
    new = '''    assert not (folder / "build" / f"land-{n}.md").exists(), "no resolver's report"
        prompt, _, _ = factory._land_task(second, folder, "land-review", "code")
        assert "runs/land-resolution" in prompt and f"build/land-{n}.md" not in prompt, prompt
    '''
    assert old in t; t = t.replace(old, new); f.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "gate_ejected_resolution_is_replayed" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: Change folder: .sdlc/work/002-second. Worktree: <tmp>/pytest-of-<user>/pytest-2245/test_a_gate_ejected_resolution0/host/.claude/worktrees/002-second. Review landi
    E       assert ('runs/land-resolution' in "Change folder: .sdlc/work/002-second. Worktree: <tmp>/pytest-of-ja...it that isn't in that diff is not the change's, and a move is the script's to
    1 failed, 213 deselected in 21.60s

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/land-review.md"); t = p.read_text()
    old = '''## clean
    '''
    new = '''## replayed

    its conflicts resolved while landing by replaying, unchanged, the resolution an earlier landing of it made and kept in runs/land-resolution: no resolver ran this round, so read the resolved files in the diff

    ## clean
    '''
    assert old in t; p.write_text(t.replace(old, new, 1))
    g = Path("plugins/factory/scripts/factory.py"); u = g.read_text()
    old = '''"resolved": "round",
                            "clean": "", "asked": "round ask"},'''
    new = '''"resolved": "round",
                            "replayed": "", "clean": "", "asked": "round ask"},'''
    assert old in u; u = u.replace(old, new)
    old = '''        resolved = (folder / "runs" / "land-resolved").is_file()
            why = (
                prompt_part("land-review", "resolved", round=n)
                if resolved
                else prompt_part("land-review", "clean")
            )'''
    new = '''        marker = folder / "runs" / "land-resolved"
            said = marker.read_text(encoding="utf-8").splitlines() if marker.is_file() else []
            if said[2:3] == [landing.REPLAYED]:
                why = prompt_part("land-review", "replayed")
            elif said:
                why = prompt_part("land-review", "resolved", round=n)
            else:
                why = prompt_part("land-review", "clean")'''
    assert old in u; u = u.replace(old, new); g.write_text(u)

    f = Path("plugins/factory/scripts/landing.py"); t = f.read_text()
    old = '''    marker.write_text(
            f"land-{n}\\n" + ", ".join([*resolved, *carried]) + "\\n", encoding="utf-8", newline="\\n"
        )'''
    new = '''    replayed = [REPLAYED] if named is not None and named[1].get("replayed") else []
        marker.write_text(
            "\\n".join([f"land-{n}", ", ".join([*resolved, *carried]), *replayed]) + "\\n",
            encoding="utf-8", newline="\\n",
        )  # fmt: skip'''
    assert old in t; t = t.replace(old, new)
    old = '''LAND_RESOLUTION = Path("runs") / "land-resolution"
    '''
    new = '''LAND_RESOLUTION = Path("runs") / "land-resolution"
    # The third line of `runs/land-resolved` when its round's resolution was replayed, for the
    # landing review's prompt: no resolver wrote a report that round.
    REPLAYED = "replayed"
    '''
    assert old in t; t = t.replace(old, new)
    f.write_text(t)
    EOF
    uv run --group dev pytest -q -n 5 tests/test_train.py -k "replay or keeps_its or drops_it or resolution or resolve" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -10
Exit: 0
Output:
    31 passed in 115.31s (0:01:55)

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/landing.py"); t = f.read_text()
    old = '''    tip, its dirty records amended in first, a landing round opened when it moves: `current`
        (already there), `stacked`, or `conflict`, for `agent --task train-resolve`. Outside a train'''
    new = '''    tip, its dirty records amended in first, a landing round opened when it moves: `current`
        (already there), `stacked`, or `conflict`, for `agent --task train-resolve`. On a conflict it
        keeps each path's stage ids in the train's state (`_conflict_stages()`) before any agent runs,
        and replays the resolution the change's pre-train commit kept for the same sides
        (`_replay()`), when it can, so the train skips the resolver (289 R3, R6). Outside a train'''
    assert old in t; t = t.replace(old, new)
    old = '''    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()`, each
        read once, before anything is staged), then writes `runs/land-resolved`, stages the files, the'''
    new = '''    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()`, each
        read once, before anything is staged), then, in a train that kept the stages, writes the
        vouched `LAND_RESOLUTION` (`_write_resolution()`), then `runs/land-resolved`, stages the files, the'''
    assert old in t; t = t.replace(old, new)
    old = '''    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
        train-resolve`, then `resolve --continue`), `gate`'''
    new = '''    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
        train-resolve`, then `resolve --continue`, the agent skipped when `replayed`), `gate`'''
    assert old in t; t = t.replace(old, new)
    old = '''    `--eject` puts the change at fault back at its pre-train commit, its records and the reason
        amended in, and the rest re-stack;'''
    new = '''    `--eject` puts the change at fault back at its pre-train commit, its records and the reason
        amended in (its kept resolution with them on a gate's fault, removed on any other), and the
        rest re-stack;'''
    assert old in t; t = t.replace(old, new)
    f.write_text(t)
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests/test_train.py tests/test_land.py tests/train_driver.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_train.py tests/test_land.py tests/train_driver.py tests/test_autopilot.py
Exit: 1
Output:
    966 |     record = _git(second, "show", f"HEAD:{rel}").splitlines()
    967 |     blob = _git(second, "hash-object", "README.md")
    968 |     assert record == ["land-1", f"{stages['README.md'][0]} {stages['README.md'][1]} {blob} README.md"]
        |                                                                                                     ^^
    969 |     assert factory.vouched(second, _folder(second), second / rel), "the ledger vouches for it"
    970 |     assert not any(rel in ln for ln in _git(second, "status", "--porcelain").splitlines())
        |

    E501 Line too long (135 > 100)
      --> tests/train_driver.py:81:101
       |
    79 |     """Run the train as the land skill did, step by step, in process. With `begin`, first begin
    80 |     one over those worktrees' changes `by` auto or person, unless one is under way.
    81 |     `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed`; `review(folder, n, role)` a verdict (PASS by
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    82 |     default); `arbitrate(folder, verdict)` the arbiter's answer (every change dropped by default);
    83 |     `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
       |

    Found 7 errors.

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/landing.py"); t = f.read_text()
    reps = [
    ('''    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
        train-resolve`, then `resolve --continue`, the agent skipped when `replayed`), `gate` (`gate <NNN> --land`, at the tip or a
        bisected prefix),''', '''    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
        train-resolve`, then `resolve --continue`, the agent skipped when `replayed`), `gate` (`gate
        <NNN> --land`, at the tip or a bisected prefix),'''),
    ('''    names them, in `verdict`), `fix` (the person's fix for a change, one `--begin --fix
        <NNN>=R<n>` each, stored on its entry, once that change sits in the stack, before any gate: `land-fix --ask`, unless `asked`,
        `agent --task land-fix`, `land-fix --commit`),''', '''    names them, in `verdict`), `fix` (the person's fix for a change, one `--begin --fix
        <NNN>=R<n>` each, stored on its entry, once that change sits in the stack, before any gate:
        `land-fix --ask`, unless `asked`, `agent --task land-fix`, `land-fix --commit`),'''),
    ('''            return done("resolve", name, files=factory._conflicted(tree), round=factory.land_round(
                    tree / factory.work_rel(tree) / name), replayed=bool(mine.get("replayed")))  # fmt: skip''',
    '''            n = factory.land_round(tree / factory.work_rel(tree) / name)
                return done("resolve", name, files=factory._conflicted(tree), round=n,
                            replayed=bool(mine.get("replayed")))  # fmt: skip'''),
    ('''        blob = factory._git(root, "hash-object", "-w", "--", path) if (root / path).is_file() else None
    ''', '''        there = (root / path).is_file()
            blob = factory._git(root, "hash-object", "-w", "--", path) if there else None
    '''),
    ('''    read once, before anything is staged), then, in a train that kept the stages, writes the
        vouched `LAND_RESOLUTION` (`_write_resolution()`), then `runs/land-resolved`, stages the files, the
        marker,''', '''    read once, before anything is staged), then, in a train that kept the stages, writes the
        vouched `LAND_RESOLUTION` (`_write_resolution()`), then `runs/land-resolved`, stages the
        files, the marker,'''),
    ]
    for a, b in reps:
        assert a in t, a[:60]; t = t.replace(a, b)
    f.write_text(t)
    f = Path("tests/test_train.py"); t = f.read_text()
    a = '''    assert record == ["land-1", f"{stages['README.md'][0]} {stages['README.md'][1]} {blob} README.md"]'''
    b = '''    ours, theirs = stages["README.md"]
        assert record == ["land-1", f"{ours} {theirs} {blob} README.md"], record'''
    assert a in t; f.write_text(t.replace(a, b))
    f = Path("tests/train_driver.py"); t = f.read_text()
    a = '''    `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed`; `review(folder, n, role)` a verdict (PASS by
        default);'''
    b = '''    `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed`;
        `review(folder, n, role)` a verdict (PASS by default);'''
    assert a in t; f.write_text(t.replace(a, b))
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests/test_train.py tests/test_land.py tests/train_driver.py tests/test_autopilot.py 2>&1 | tail -3 && uv run --group dev ruff format plugins/factory/scripts tests/test_train.py tests/test_land.py tests/train_driver.py tests/test_autopilot.py
Exit: 0
Output:
       |

    Found 4 errors.
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted, 6 files left unchanged
    [This command modified 4 files you've previously read: tests/test_train.py, tests/test_autopilot.py, plugins/factory/scripts/landing.py, tests/train_driver.py. Call Read before editing.]

### Call 52

Command:
    uv run --group dev ruff check plugins/factory/scripts tests/test_train.py tests/test_land.py tests/train_driver.py tests/test_autopilot.py 2>&1 | grep -E "^\S+ |-->" ; git diff --stat
Exit: 0
Output:
    3488 |     vouched `LAND_RESOLUTION` (`_write_resolution()`), then `runs/land-resolved`, stages the
    3489 |     files, the marker, the agent's reply and the other records (`RESOLVE_RECORDS`), and continues, so the
    3490 |     rebased commit holds them and the worktree is clean; on a second conflict it aborts, which
    3491 |     takes the staged marker with it.
    E501 Line too long (143 > 100)
      --> tests/train_driver.py:82:101
    80 | …on, unless one is under way.
    81 | …the reading says it was `replayed`;
    82 | …t); `arbitrate(folder, verdict)` the arbiter's answer (every change dropped by default);
    83 | …assing one by default), recorded in
    84 | …t; `reask(folder, n, role)` the reply a
    Found 4 errors.
     plugins/factory/prompts/land-review.md |   4 +
     plugins/factory/scripts/factory.py     |  51 ++++---
     plugins/factory/scripts/landing.py     | 253 ++++++++++++++++++++++++++------
     tests/test_autopilot.py                |   9 +-
     tests/test_land.py                     |  70 ++++++++-
     tests/test_train.py                    | 254 ++++++++++++++++++++++++++++++++-
     tests/train_driver.py                  |  10 +-
     7 files changed, 574 insertions(+), 77 deletions(-)

### Call 53

Command:
    uv run --group dev ruff check plugins/factory/scripts tests/ && uv run --group dev ruff format --check plugins/factory/scripts tests/
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    142 files already formatted

### Call 54

Command:
    grep -n "checks.md\|builder.md\|PROMPT_RE\|<\[^" tests/test_defaults.py | head -20; grep -n "checks" scripts/sdlc.py | grep -in "template\|TEMPLATE_READS" | head
Exit: 0
Output:
    130:        if sdlc.PROMPT_RE.match(line):
    252:    prompted = [k for k, t in sdlc.doc_units(_text(answers)) if sdlc.PROMPT_RE.search(t)]
    255:    assert not sdlc.PROMPT_RE.search(_text(guide)), f"{guide} carries a prompt"
    268:    assert sdlc.PROMPT_RE.search(answers[PERSON_CHECKS])
    295:    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    296:    assert f"````markdown\n{_text('templates/checks.md')}````" in builder

### Call 55

Command:
    grep -n "^PROMPT_RE" scripts/sdlc.py; sed -n 120,140p tests/test_defaults.py; sed -n 285,300p tests/test_defaults.py
Exit: 0
Output:
        for line in _unfenced(text):
            if line.strip() == "---":
                problems.append(f"{name}: a `---` rule; sections are separated by `##` headings")
            elif m := sdlc.HEADING_RE.match(line):
        path = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        spec = importlib.util.spec_from_file_location("factory_notes", path)
        factory = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(factory)
        assert _text("templates/notes.md") == factory.NOTES_HEAD
        assert "unticked `- [ ]` line" in factory.NOTES_HEAD


    def test_the_factory_builder_starts_checks_from_the_same_text_as_the_template() -> None:
        """The factory's cached copy has no `templates/`, so the builder carries the text itself."""
        builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
        assert f"````markdown\n{_text('templates/checks.md')}````" in builder


    # This repo's own answers to the guides it ships. Only what is this plugin's alone lives there:
    # every block sits under a heading the guide has, so a reader can place it, and none restates the

### Call 56

Command:
    grep -rln "asserting inside itself" --exclude-dir=.git . | grep -v "^./.sdlc/work/[0-9]" 
Exit: 0
Output:
    plugins/factory/agents/builder.md
    templates/checks.md

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old = "<the command, asserting inside itself: grep -q, test, a script's exit code>"
    new = ("<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning "
           "prose greps a short token, or joins lines first (tr '\\n' ' ' < <file> | grep -qF '…'), so a "
           "rewrap can't fail it>")
    for p in ("templates/checks.md", "plugins/factory/agents/builder.md"):
        f = Path(p); t = f.read_text(); assert t.count(old) == 1, p; f.write_text(t.replace(old, new))
    EOF
    grep -n "joins lines first" templates/checks.md plugins/factory/agents/builder.md
Exit: 0
Output:
    templates/checks.md:13:<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr '\n' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    plugins/factory/agents/builder.md:95:<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr '\n' ' ' < <file> | grep -qF '…'), so a rewrap can't fail i

### Call 58

Command:
    grep -n "^def acceptance\|^def checks_of\|^def read_checks\|^def parse_checks" -A 25 scripts/sdlc.py | head -60
Exit: 0
Output:
    1245-        return out
    1246-    try:
    1247-        text = path.read_text(encoding="utf-8")
    1248-    except (OSError, UnicodeDecodeError) as e:
    1249-        out["problems"].append(f"{CHECKS} can't be read: {e}")
    1250-        return out
    1251-    if is_unfilled(path):
    1252-        out["problems"].append(f"{CHECKS} is still the template: fill it or delete it")
    1253-        return out
    1254-    sections: list[tuple[str | None, list[str]]] = [(None, [])]
    1255-    fence: list[str] | None = None
    1256-    sh = False
    1257-    for line in text.splitlines():
    1258-        if FENCE_RE.match(line):
    1259-            if fence is None:
    1260-                fence, sh = [], bool(SH_FENCE_RE.match(line))
    1261-            else:
    1262-                if sh:
    1263-                    sections[-1][1].append("\n".join(fence))
    1264-                fence = None

### Call 59

Command:
    grep -n "acceptance(" scripts/sdlc.py | head; grep -n "^def run_checks\|^def _run_check\b\|^def run_acceptance\|^def cmd_accept" -A 30 scripts/sdlc.py | grep -n "def \|_sh(\|subprocess" | head
Exit: 0
Output:
    1239:def acceptance(folder: Path) -> dict:
    1949:        for detail in acceptance(folder)["problems"]:
    2965:    return {"change": path.name, **acceptance(path)}
    3029:    found = acceptance(path)
    1:3021:def cmd_accept(root: Path, ident: str) -> int:
    13:3033-    def text(out: str | bytes | None) -> str:
    22:3042-            run = subprocess.run(
    23:3043-                _sh(check["command"]),
    29:3049-                stdin=subprocess.DEVNULL,

### Call 60

Command:
    sed -n 3021,3100p scripts/sdlc.py
Exit: 0
Output:
        arg("id", help="the 3-digit id, e.g. 025"),
        arg("--shipping", action="store_true", help=SHIPPING_HELP),
    )
    def cli_accept(root: Path, home: Path, args) -> int:
        if args.shipping:
            _mark_shipping(root, args.id, "gate")
        return cmd_accept(root, args.id)


    # ---------------------------------------------------------------- the gate, run by hand
    #
    # `gate` runs the base branch's `[commands] check` on a change built by hand and records the
    # attempt in its folder's `build/gate.md`, in the shape `factory.py gate` writes
    # `build/round-<N>.gate.md`, so the board and status read both alike. The constants below are
    # `factory.py`'s, copied (each plugin is cached on its own) and pinned to it by a test; the record's
    # own copies (its path, regexes, reader and placeholders) are `factory_records`'.
    GATE_TIMEOUT = 30 * 60
    GATE_TAIL = 80
    # How long the hand gate waits for the records ledger's lock: `factory.py`'s `RECORDS_LOCK_WAIT`.
    LEDGER_LOCK_WAIT = 30.0

### Call 61

Command:
    grep -n "^import re\|^import" tests/test_land.py | head; grep -n "def cmd_new" scripts/sdlc.py
Exit: 0
Output:
    11:import contextlib
    12:import importlib.util
    13:import io
    14:import json
    15:import shutil
    16:import subprocess
    17:import sys
    20:import pytest
    2259:def cmd_new(

### Call 62

Command:
    sed -n "$(grep -n 'def cmd_new' scripts/sdlc.py | cut -d: -f1),+12p" scripts/sdlc.py
Exit: 0
Output:
    def cmd_new(
        root: Path,
        given_slug: str,
        tier: int,
        title: str | None,
        worktree: bool = False,
        base: str | None = None,
    ) -> int:
        home = main_root(root)
        slug = slugify(given_slug)
        if not slug:
            print(f"⚠  {given_slug!r} doesn't reduce to a usable slug", file=sys.stderr)
            return 1

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_land.py"); t = f.read_text()
    t = t.replace("import json\nimport shutil\n", "import json\nimport re\nimport shutil\n", 1)
    anchor = "def _pass_behaviour(folder: Path, n: int) -> None:"
    new = '''def test_a_check_joining_lines_survives_a_rewrap(tmp_path, capsys) -> None:
        """289 R15: on a prose file whose phrase a rewrap split across two lines, the check written to
        the template's rule (its own example, joining lines first) passes through the runner `sdlc.py
        accept` uses, and the single-line grep of the same phrase fails: the rule does what it says."""
        template = (ROOT / "templates" / "checks.md").read_text(encoding="utf-8")
        rule = next(ln for ln in template.splitlines() if "joins lines first" in ln)
        example = re.search(r"\\((tr .+?)\\)", rule).group(1)
        phrase = "a phrase that wraps"
        joined = example.replace("<file>", "NOTES.md").replace("…", phrase)
        root = _repo(tmp_path)
        (root / "NOTES.md").write_text("This is a phrase that\\nwraps across two lines.\\n", "utf-8")
        _git(root, "add", "NOTES.md")
        _git(root, "commit", "-q", "-m", "notes")
        assert sdlc.cmd_new(root, "rewrap", 1, None, worktree=True) == 0
        tree = next((root / ".claude" / "worktrees").iterdir())
        (_folder(tree) / "checks.md").write_text(
            "# Checks\\n\\n> Acceptance checks.\\n\\n"
            f"## Joined\\n\\n```sh\\n{joined}\\n```\\n\\n"
            f"## One line\\n\\n```sh\\ngrep -qF '{phrase}' NOTES.md\\n```\\n",
            encoding="utf-8",
        )
        capsys.readouterr()
        code = sdlc.cmd_accept(tree, "001")
        out = json.loads(capsys.readouterr().out)
        passed = {c["name"]: c["passed"] for c in out["checks"]}
        assert passed == {"Joined": True, "One line": False}, out
        assert code == 1


    '''
    t = t.replace(anchor, new + anchor, 1)
    f.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "survives_a_rewrap" tests/test_defaults.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 264 deselected in 2.85s

### Call 64

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -30
Exit: 0
Output:
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/289-landing-lands-first-time/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/289-landing-lands-first-time/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"

### Call 65

Command:
    uv run --quiet --script scripts/sdlc.py drift > /tmp/drift289.json; python3 -c "
    import json; d=json.load(open('/tmp/drift289.json'))
    print({k:v for k,v in d.items() if k in ('breaking','refresh','report','templates','pending')})
    print([k for k in d])
    t=d.get('templates'); print(json.dumps(t)[:800])
    "; grep -n "drift" tests/test_defaults.py tests/*.py | grep "def test" | head
Exit: 0
Output:
    {'breaking': [], 'refresh': [], 'report': []}
    ['base', 'version', 'breaking', 'refresh', 'report', 'docs']
    null
    tests/test_defaults.py:375:def test_drift_lines_name_each_fix() -> None:
    tests/test_defaults.py:375:def test_drift_lines_name_each_fix() -> None:
    tests/test_indicators.py:383:def test_a_test_whose_code_moved_without_it_is_drifted() -> None:
    tests/test_indicators.py:399:def test_a_test_moved_with_its_code_is_not_drifted() -> None:
    tests/test_indicators.py:410:def test_a_deleted_test_is_never_drifted() -> None:
    tests/test_indicators.py:418:def test_a_change_too_large_to_pair_drifts_nothing() -> None:
    tests/test_indicators.py:438:def test_drift_skips_what_skip_says_and_reads_only_tests() -> None:
    tests/test_indicators.py:447:def test_a_test_drifts_only_with_the_code_it_loads() -> None:
    tests/test_indicators.py:463:def test_a_golden_never_drifts() -> None:
    tests/test_readiness.py:372:def test_anything_drift_finds_is_not_complete(

### Call 66

Command:
    grep -c "" .sdlc/setup.json; grep -n "checks\|templates" .sdlc/setup.json | head
Exit: 0
Output:
    91
    75:  "templates": {
    77:    "checks.md": "sha256:d4ba97e6351ca8b5",

### Call 67

Command:
    sed -n 70,91p .sdlc/setup.json; grep -n "def cmd_record" -A 30 scripts/sdlc.py | grep -n "templates\|argv\|def " | head
Exit: 0
Output:
        }
      },
      "templates": {
        "changelog.md": "sha256:48b581908d580275",
        "checks.md": "sha256:d4ba97e6351ca8b5",
        "direction.md": "sha256:c5ad891b8c064f84",
        "findings.md": "sha256:c95ac4fbe44e63ba",
        "inbox.md": "sha256:77c328fccf86dfd3",
        "intent.md": "sha256:bfb0464c4b5e5f71",
        "issue.md": "sha256:8244f74828b145b1",
        "notes.md": "sha256:b7a4be5bca95078c",
        "plan.md": "sha256:c8f2e95ebf1071df",
        "retro.md": "sha256:8e93d7de4549d43a",
        "spec.md": "sha256:700e676d1ec5ee22"
      },
      "created": [],
      "gitignore_line": false,
      "attribution": true
    }
    1:10121:def cmd_record(root: Path, created: list[str], gitignore_line: bool) -> int:

### Call 68

Command:
    sed -n 10121,10175p scripts/sdlc.py | grep -v "^\s*$" | head -50; grep -n '"record",' -A 8 scripts/sdlc.py | head -12
Exit: 0
Output:
        (root / MANIFEST).write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
        print(f"  wrote  {MANIFEST}  (plugin {manifest['version']}, {len(docs)} doc(s))")
        return 0
    @command(
        "record",
        "write .sdlc/setup.json: the defaults setup offered, for the next drift",
    138:    "close", "sync", "lookup", "config", "readiness", "drift", "record", "reset", "update",
    139-    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    140-)  # fmt: skip
    141-
    142-
    143-# Stage 6 is "maintain", which loops back to a new intent rather than being a stage a folder sits
    144-# in — so it has no entry here. `dropped` is terminal and exempt from artifact checks. `spike` is
    145-# exploration meant to be thrown away: entered from any stage, left by setting the stage it left,
    146-# owing nothing, and measured apart from rework at close.
    --
    10172:    "record",
    10173-    "write .sdlc/setup.json: the defaults setup offered, for the next drift",

### Call 69

Command:
    uv run --quiet --script scripts/sdlc.py record && git diff .sdlc/setup.json
Exit: 0
Output:
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index cd35b853..ad20b1e4 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -1,5 +1,5 @@
     {
    -  "version": "1.12.0",
    +  "version": "1.13.0",
       "config_keys": [
         "archive.command",
         "archive.target",
    @@ -74,7 +74,7 @@
       },
       "templates": {
         "changelog.md": "sha256:48b581908d580275",
    -    "checks.md": "sha256:d4ba97e6351ca8b5",
    +    "checks.md": "sha256:934a60413bb0c211",
         "direction.md": "sha256:c5ad891b8c064f84",
         "findings.md": "sha256:c95ac4fbe44e63ba",
         "inbox.md": "sha256:77c328fccf86dfd3",

### Call 70

Command:
    sed -n 265,278p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    - **`checks`**: a `checks.md` changed since the yes whose every added or edited command passes the
      read-only list: the approver, in a fresh session, judges the changes (`agent <NNN> --task
      land-checks`), its reply filed in `.sdlc/work/NNN-slug/build/land-<n>.checks.md` under the hash
      of the file it judged; `CHECKS: HARMLESS` clears them, anything else stops at `accept`.
    - **`fix`**: the stored fix, once, as soon as that change sits in the stack (after its conflict's
      resolution, if it had one), before any gate: `land-fix <NNN> --ask R<n>`, the change's own
      builder (`agent <NNN> --task land-fix`), `land-fix <NNN> --commit`; the train then stacks what
      is above it on the fixed commit, so the tip's gate and every reviewer at the run's depth read it.
      A builder that finds the fix already made edits nothing and answers `FIX: ALREADY MADE` with its
      `## Evidence`: `--commit` then amends nothing (`already_made`) and the train goes on to the gate
      and the review as for any fix; with no such answer, an empty fix still stops.
      A fix made while landing stays a signal for the change, so a later landing never passes it by
      itself.
    - **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/skills/land/SKILL.md"); t = f.read_text()
    reps = [
    ("""the batch too, and asks for a fix to one change in it before it is gated, another impact for one
    or more changes than its approver's, or both. For a fix, take the change and the person's words
    for it from what they typed in Other, or else ask for both as plain text.""",
    """the batch too, and asks for a fix for one or more changes in it before they are gated, another
    impact for one or more changes than its approver's, or both. For each fix, take the change and the
    person's words for it from what they typed in Other, or else ask for both as plain text."""),
    ("""**A fix the person asked for** (`yes, with a change`), only for the change it named: write their
    words at the end of the change's `decisions.md`, in its folder in its worktree (`Write` it with a
    `# Decisions` heading first when it doesn't exist), as a ticked line, `- [x] R<n> (person, fix):
    <their words, as they gave them>`, `<n>` one past the highest `R` there, and pass
    `--fix <NNN>=R<n>` to `--begin`. The words never go on the command line, only their id.""",
    """**Each fix the person asked for** (`yes, with a change`), one for each change they named: write
    their words at the end of that change's `decisions.md`, in its folder in its worktree (`Write` it
    with a `# Decisions` heading first when it doesn't exist), as one ticked line for the change,
    `- [x] R<n> (person, fix): <their words, as they gave them>`, `<n>` one past the highest `R`
    there, and pass one `--fix <NNN>=R<n>` to `--begin` for each change. The words never go on the
    command line, only their id."""),
    ("""fix and the impacts, with `--by person` only):""", """fixes and the impacts, with `--by person` only):"""),
    ("""- **`fix`**: the stored fix, once, as soon as that change sits in the stack (after its conflict's""",
    """- **`fix`**: each stored fix, once, as soon as its change sits in the stack (after its conflict's"""),
    ]
    for a, b in reps:
        assert a in t, a[:50]; t = t.replace(a, b)
    f.write_text(t)
    EOF
    grep -n "fix and the\|fixes and the" -B2 plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    191-
    192-Then begin the train over the batch, in `land-check`'s order, with who passed the gate (and the
    193:fixes and the impacts, with `--by person` only):
    [This command modified 1 file you've previously read: plugins/factory/skills/land/SKILL.md. Call Read before editing.]

### Call 72

Command:
    grep -n "\*\*\`resolve\`\*\*\|\*\*\`eject\`\*\*\|behind" -A 6 plugins/factory/skills/land/SKILL.md | head -30
Exit: 0
Output:
    22-change at its depth, the arbiter kept what was real, and the approver decided.
    23-
    24-**Every step is `sdlc`'s own.** `factory.py` runs the `sdlc.py` of its own version, beside it (the
    25-clone's, or the marketplace cache's), for `ship` and `close`: the stamp, the staging, the merge,
    26-the archive, the push, each one the code `/sdlc:ship` and `/sdlc:close` run. It never copies
    --
    108:behind its own prompt: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    109-<NNN> --skip "declined at landing"`. A change already `noted` is shown as it stands: the cases never
    110-run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
    111-`shown` and question carry each result: under a change's cases, each that failed with its graders
    112-and where its traces are, each that hit the environment, and a skip with why; and the question,
    113-`its failed or skipped skills' cases approved as shown`, whose yes approves them as `/sdlc:ship`'s
    114-`wrong` answers one.
    --
    233:- **`resolve`**: the stack conflicts. The resolver, an agent of its own in a fresh session, told
    234-  every change in the train, its spec and its diff, resolves the files (`agent <NNN> --task
    235-  train-resolve`); the script stages them with the agent's reply and continues the rebase
    236-  (`resolve <NNN> --continue`). A resolved conflict is reviewed again by every reviewer at the
    237-  run's depth, and **a change in a batch that passed itself closes only once that review
    238-  passes**.

### Call 73

Command:
    sed -n 115,130p plugins/factory/skills/land/SKILL.md; sed -n 238,250p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    `land.auto` off. A
    change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    complete build round's reviewers read its files as they now stand. The script decides both;
    report them as it words them.

      passes**.
    - **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip,
      a train of one included, on the commit that lands, before any reviewer reads any change,
      recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`.
      A red tip is bisected by prefix, at most ⌈log₂ n⌉ more gates, until the change at fault is
      found.
    - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
      stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
      path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
      sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
      `.sdlc/work/NNN-slug/build/land-<n>.build.md`. Never bisected: a red build stops the train.
    - Each of these records, `build/land-accept.md` too, is vouched for by the script in its records
      ledger in the git common dir as it is written; one the script didn't write is never read as a

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/skills/land/SKILL.md"); t = f.read_text()
    reps = [
    ("""decision still open or assumed, an issue someone filed (`closes:`), a resolved conflict no""",
    """decision still open or assumed, an issue someone filed (`closes:`), a branch at least `[land]
    behind` commits behind the base branch (`behind`, with the paths both changed: `leave one out`
    rebuilds it on today's base), a resolved conflict no"""),
    ("""  (`resolve <NNN> --continue`). A resolved conflict is reviewed again by every reviewer at the
      run's depth,""", """  (`resolve <NNN> --continue`). A change the gate ejected keeps its resolution: when its next
      stack meets the same conflict, the script writes that resolution again and the reading says
      `replayed`, so only `resolve <NNN> --continue` runs. A resolved conflict is reviewed again by
      every reviewer at the run's depth,"""),
    ]
    for a, b in reps:
        assert a in t, a[:50]; t = t.replace(a, b)
    f.write_text(t)

    f = Path("plugins/factory/README.md"); t = f.read_text()
    reps = [
    ("""moves = 3                                  # the most times a landing follows the base branch
    """, """moves = 3                                  # the most times a landing follows the base branch
    behind = 20                                # commits behind the base branch before land-check
                                               # signals a change (`behind`)
    """),
    ("""  tip is bisected by prefix and the change at fault is ejected, back to its commit as it was before
      the train with the reason and the gate file in its commit, while the rest land; nothing of it
      reaches the base branch.""", """  tip is bisected by prefix and the change at fault is ejected, back to its commit as it was before
      the train with the reason and the gate file in its commit, while the rest land; nothing of it
      reaches the base branch. A change the gate ejected keeps its stack's conflict resolution
      (`runs/land-resolution`), and its next stack replays it with no resolver when the conflict's
      two sides are the same; one a review or a refusal ejected is resolved afresh. A change at least
      `[land] behind` commits behind the base branch is a signal, so you see it before the yes."""),
    ("""`--fix`, `--eject` and `--stop`;""", """`--fix`, once for each change, `--eject` and `--stop`;"""),
    ]
    for a, b in reps:
        assert a in t, a[:50]; t = t.replace(a, b)
    f.write_text(t)

    f = Path("docs/REFERENCE.md"); t = f.read_text()
    a = """on; `[land] batch`, default 5)."""
    assert a in t
    t = t.replace(a, """on; `[land] batch`, default 5; `[land] behind`, default 20, the commits a change's branch may be
    behind the base branch before `land-check` signals it).""")
    f.write_text(t)
    EOF
    git diff docs/REFERENCE.md plugins/factory/README.md | head -60
Exit: 0
Output:
       times, but past a move that touches only the register it rebases each change as it closes, with
    @@ -665,6 +668,8 @@ retry = 5                                  # minutes to the next try when the ho
     auto = true                                # a batch with no risk signal lands without asking
     batch = 5                                  # the most changes one landing takes
     moves = 3                                  # the most times a landing follows the base branch
    +behind = 20                                # commits behind the base branch before land-check
    +                                           # signals a change (`behind`)

     [autopilot]                                # /sdlc-factory:autopilot, read from the base branch
     # enabled = true                           # off until set: autopilot refuses to begin
    @@ -877,7 +882,7 @@ session, its prompt, model and reply's file, and the session ids under `runs/` t
     byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
     `agent` runs first); the changes ready to land and their order (`ready`); the landing's batch, its
     signals and its question (`land-check`), the train and its next step (`train`, with `--begin`, its
    -`--fix`, `--eject` and `--stop`; `train --run`, the loop that takes each step, under the run lock,
    +`--fix`, once for each change, `--eject` and `--stop`; `train --run`, the loop that takes each step, under the run lock,
     and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`, `land-verdicts`), each
     landing step recorded as it starts in `runs/land-step.md` for the board's landing track
     (`land-verdicts --record` adds a stop and why, a plain line over the tool's words), its acceptance
    [This command modified 1 file you've previously read: plugins/factory/skills/land/SKILL.md. Call Read before editing.]

### Call 75

Command:
    uv run --quiet --script scripts/sdlc.py accept 289
Exit: 0
Output:
          "command": "tr '\\n' ' ' < plugins/factory/agents/reviewer-test.md | tr -s ' ' | grep -qF 'a rewrap breaks it while the text is still there'",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs name `behind`, a fix for each change, and a kept resolution (R16)",
          "command": "grep -qE '^behind = 20 +#' plugins/factory/README.md && tr '\\n' ' ' < plugins/factory/README.md | tr -s ' ' | grep -qF '`--fix`, once for each change' && grep -qF 'runs/land-resolution' plugins/factory/README.md && grep -
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 76

Command:
    uv run --group dev pytest -q -n 6 tests/test_train.py tests/test_land.py tests/test_autopilot.py tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_records_ledger.py 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: brtxubm49). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-289-landing-lands-first-time/8b3

### Call 77

Command:
    tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-289-landing-lands-first-time/8b3cf06e-46e0-411b-bdf3-2f94ed4b37af/tasks/brtxubm49.output
Exit: 0
Output:
    ........................................................................ [ 98%]
    .................                                                        [100%]
    1168 passed, 1 skipped in 822.19s (0:13:42)

    [exited with code 0]

### Call 78

Command:
    uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_nothing_local.py tests/test_windows.py tests/test_hand_gate.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 34%]
    ........................................................................ [ 69%]
    ...............................................................          [100%]
    207 passed in 25.81s

### Call 79

Command:
    uv run --group dev pytest -q -n 6 tests/test_train.py::test_a_train_makes_a_fix_for_each_change_before_the_gate tests/test_train.py::test_train_begin_refuses_a_bad_fix tests/test_train.py::test_a_train_state_with_one_top_level_fix_still_makes_it tests/test_train.py::test_train_run_makes_the_stored_fix_once tests/test_train.py::test_a_stack_conflict_keeps_its_stages_and_records_its_resolution tests/test_train.py::test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it tests/test_train.py::test_a_stopped_train_keeps_its_resolution tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack tests/test_train.py::test_a_resolution_whose_side_changed_is_not_replayed tests/test_train.py::test_train_run_skips_the_resolver_on_a_replay tests/test_land.py::test_a_far_behind_change_signals_behind tests/test_land.py::test_the_behind_bound_is_the_base_branchs tests/test_land.py::test_a_check_joining_lines_survives_a_rewrap tests/test_land.py::test_a_fix_already_made_goes_on_without_a_commit tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_defaults.py::test_the_factory_builder_starts_checks_from_the_same_text_as_the_template
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 82.04s (0:01:22)

### Call 80

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script scripts/sdlc.py vet 289
Exit: 2
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    377 files already formatted
    usage: sdlc.py [-h]
                   {status,new,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,sync,lookup,config,readines
                   ...
    sdlc.py: error: unrecognized arguments: 289

### Call 81

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    377 files already formatted
    ■ Problems: 0
        none ✅

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path(".sdlc/work/289-landing-lands-first-time/plan.md"); t = f.read_text()
    old = t[t.index("## Tests\n"):t.index("## Rollback\n")]
    new = '''## Tests

    - R1: `test_land.py::test_a_far_behind_change_signals_behind` (19 behind with bound 20 → none; 25
      → a `behind` signal naming the count, the shared path and `leave one out`, in `signal_kinds`,
      the batch not clear); `test_autopilot.py::test_every_signal_has_a_kind` reaches `behind`.
    - R2: `test_land.py::test_the_behind_bound_is_the_base_branchs`.
    - R3, R4: `test_train.py::test_a_stack_conflict_keeps_its_stages_and_records_its_resolution`
      (the resolver `git add`s first; the record is in the stacked commit and vouched).
    - R5: `test_train.py::test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it`,
      `test_a_stopped_train_keeps_its_resolution`.
    - R6, R7: `test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack` (no
      resolver, `replayed: true`, the round asks every reviewer, no stop for a missing
      `build/land-<n>.md`, `LANDING_RESOLVED` until the review passes, the review's prompt names the
      replay), `test_a_resolution_whose_side_changed_is_not_replayed`,
      `test_train_run_skips_the_resolver_on_a_replay`.
    - R8: `test_train.py::test_a_train_makes_a_fix_for_each_change_before_the_gate`.
    - R9: `test_train.py::test_train_begin_refuses_a_bad_fix` (four ways, nothing written).
    - R10: `test_train.py::test_a_train_state_with_one_top_level_fix_still_makes_it`.
    - R11: `test_train_run_makes_the_stored_fix_once` asserts `fixes`, and no `fix` key.
    - R12, R13, R14, R16: `checks.md` sections; R13's builder copy by
      `test_defaults.py::test_the_factory_builder_starts_checks_from_the_same_text_as_the_template`.
    - R15: `test_land.py::test_a_check_joining_lines_survives_a_rewrap`, which runs the template's own
      example through `sdlc.py accept`.

    '''
    t = t.replace(old, new)
    t = t.replace('''- `plugins/factory/prompts/land-review.md`: a `## replayed` part beside `## resolved`.''',
    '''- `plugins/factory/prompts/land-review.md`: a `## replayed` part beside `## resolved`, chosen when
      `runs/land-resolved`'s third line is `replayed` (written by `--continue` on a replayed round).''')
    t = t.replace('''  - `_train_fix()`: marks the fix on whichever form the state holds.''', '''  - `_train_fix()`: marks the fix on whichever form the state holds (`_fix_of()`).
      - `factory.vouched_text()`: `vouched()` for a record's text read from a commit, which the
        replay checks.''')
    f.write_text(t)
    EOF
    git status --short
Exit: 0
Output:
     M .sdlc/setup.json
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/prompts/land-review.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M templates/checks.md
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/289-landing-lands-first-time/

## Run 2

Session: 8b3cf06e-46e0-411b-bdf3-2f94ed4b37af
Task: fix

### Call 1

Command:
    grep -nE "FAILED|Error|error|^E  " .sdlc/work/289-landing-lands-first-time/build/round-1.gate.md | head -40
Exit: 0
Output:
    26:    E       AssertionError: assert {'reviewers':...els': {}, ...} == {'reviewers':...els': {}, ...}
    33:    tests/test_factory_loop.py:55: AssertionError
    56:    E       AssertionError: assert {('land-revie..., 'resolved')} == set()
    63:    tests/test_prompts.py:584: AssertionError
    80:    E       AssertionError: assert 'Change folde...er a finding.' == 'Change folde...er a finding.'
    89:    tests/test_prompts.py:512: AssertionError
    91:    FAILED tests/test_factory_loop.py::test_config_defaults_and_its_warnings - As...
    92:    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    93:    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-review-resolved]

### Call 2

Command:
    sed -n 15,90p .sdlc/work/289-landing-lands-first-time/build/round-1.gate.md; sed -n 40,60p tests/test_factory_loop.py; sed -n 490,590p tests/test_prompts.py
Exit: 0
Output:
        """164 R4: every part of every file is sent by some golden case, and every file and part on
        disk is one the script declares."""
        seen = set()
        real = factory.prompt_part

        def spy(name: str, key: str, /, **values) -> str:
            seen.add((name, key))
            return real(name, key, **values)

        monkeypatch.setattr(factory, "prompt_part", spy)
        for name in CASES:
            _render(name, tmp_path, monkeypatch)
        declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
        assert declared - seen == set()
        assert sorted(p.stem for p in PROMPTS.glob("*.md")) == sorted(factory.PROMPT_PARTS)
        for name in factory.PROMPT_PARTS:
            assert not isinstance(factory._prompt_file(name), str), name


    def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:

### Call 3

Command:
    grep -n "land-resolved\|def _land_review_resolved\|land-review-resolved" -A 8 tests/test_prompts.py | head -40
Exit: 0
Output:
    328:        c.write("runs/land-resolved", "")
    329-    if how == "asked":
    330-        c.write("build/land-1.ask.md", "Name the flag `keep_drafts`.\n")
    331-    return c.land("land-review", "code")
    332-
    333-
    334-def _land_arbitrate(c: Case) -> str:
    335-    c.write("reviews/land-1/code.md", "VERDICT: CHANGES\n- CHANGE: src/a.py:1: rename a\n")
    336-    c.write("reviews/land-1/test.md", "VERDICT: PASS\n")
    --
    470:    "land-review-resolved": lambda c: _land_review(c, "resolved"),
    471-    "land-review-asked": lambda c: _land_review(c, "asked"),
    472-    "land-arbitrate": _land_arbitrate,
    473-    "land-checks": _land_checks,
    474-    "land-mend-arbiter": lambda c: _land_mend(c, "arbiter"),
    475-    "land-mend-verdict": lambda c: _land_mend(c, "code"),
    476-    "land-mend-evidence": lambda c: _land_mend(c, "behaviour"),
    477-    # 216 R20: under autopilot alone, the spec-writer, builder and approver are asked for the
    478-    # contracts they'd break or relax; and autopilot's own two agents, the planner and the

### Call 4

Command:
    sed -n 318,328p tests/test_prompts.py && python3 - <<'EOF'
    from pathlib import Path
    g = Path("plugins/factory/scripts/factory.py"); u = g.read_text()
    old = '''        elif said:
                why = prompt_part("land-review", "resolved", round=n)'''
    new = '''        elif marker.is_file():
                why = prompt_part("land-review", "resolved", round=n)'''
    assert old in u; g.write_text(u.replace(old, new))
    f = Path("tests/test_factory_loop.py"); t = f.read_text()
    old = '''        "land": {"auto": True, "batch": 5, "moves": 3},
            "ui": factory.DEFAULTS["ui"],'''
    assert old in t
    f.write_text(t.replace(old, '''        "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},
            "ui": factory.DEFAULTS["ui"],'''))
    EOF
Exit: 0
Output:
    def _land_fix(c: Case) -> str:
        c.write("build/land-1.ask.md", "Name the flag `keep_drafts`.\n")
        assert factory.land_ask_path(c.folder, 1) == c.folder / "build" / "land-1.ask.md"
        return c.land("land-fix", "builder")


    def _land_review(c: Case, how: str) -> str:
        if how == "resolved":
            c.write("runs/land-resolved", "")

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_prompts.py"); t = f.read_text()
    old = '''    if how == "resolved":
            c.write("runs/land-resolved", "")
    '''
    new = '''    if how == "resolved":
            c.write("runs/land-resolved", "")
        if how == "replayed":  # 289 R7: no resolver ran, so no build/land-<n>.md to read
            c.write("runs/land-resolved", f"land-1\\nREADME.md\\n{factory.landing.REPLAYED}\\n")
    '''
    assert old in t; t = t.replace(old, new)
    old = '''    "land-review-resolved": lambda c: _land_review(c, "resolved"),
    '''
    assert old in t
    t = t.replace(old, old + '''    "land-review-replayed": lambda c: _land_review(c, "replayed"),
    ''')
    f.write_text(t)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "land-review-replayed" && git status --short tests/
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 92 deselected in 14.11s
     M tests/test_autopilot.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? tests/prompts/land-review-replayed.txt

### Call 6

Command:
    cat tests/prompts/land-review-replayed.txt; echo; git diff --stat tests/prompts/
Exit: 0
Output:
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, its conflicts resolved while landing by replaying, unchanged, the resolution an earlier landing of it made and kept in

### Call 7

Command:
    uv run --group dev pytest -q -n 6 tests/test_prompts.py tests/test_factory_loop.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 61%]
    ........................................................................ [ 91%]
    ....................                                                     [100%]
    236 passed in 12.37s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 9.25s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    381 files already formatted

