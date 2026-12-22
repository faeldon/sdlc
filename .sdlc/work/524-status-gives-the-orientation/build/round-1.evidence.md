# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc90d9dd-d184-443e-9510-b2ea6e95791d
Task: build

### Call 1

Command:
    cd .sdlc/work/524-status-gives-the-orientation && ls -la && cat intent.md spec.md plan.md; cat decisions.md notes.md entries.md 2>/dev/null; git status --short; git log --oneline | head -5
Exit: 0
Output:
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
    ?? ./
    856d6961 Close 523-lifecycle-tables
    6234b975 The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests
    0475d744 Close 526-ranking-cut-says-judged
    b1bf2322 The autopilot ranking's "… more" line says how many cut seeds the supervisor judged in scope
    919eb5df Close 525-deploy-drawer-opens

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py plugins/factory/prompts/* scripts/*.py plugins/factory/README.md; cat plugins/factory/prompts/orienting.md; grep -n "^def \|^class " plugins/factory/scripts/run_state.py; ls plugins/factory/skills plugins/factory/skills/* tests
Exit: 1
Output:
    (eval):1: no matches found: plugins/factory/scripts/*.py
    cat: plugins/factory/prompts/orienting.md: No such file or directory
    ugrep: warning: plugins/factory/scripts/run_state.py: No such file or directory
    (eval):1: no matches found: plugins/factory/skills/*

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation && cat plugins/factory/prompts/orienting.md skills/status/SKILL.md; wc -l scripts/*.py plugins/factory/scripts/*.py; ls tests skills/*; echo CPUS $SDLC_CPUS
Exit: 0
Output:
    Read the state from the scripts, never from this session's memory: a memory of the queue drifts
    from what the repo holds, and misses an open bug, a standing hold or a stalled change that the
    scripts would name. Before each update, read:

    - `sdlc.py status` (and `status --json` where a figure is needed): the changes in flight and
      their columns, what needs the person, the register's next up, the machine and the gate queue,
      any deploy owed, and the person's instructions, ranked first.
    - `factory.py sweep`: what stalled, and the steps whose process is gone without a record.
    - `factory.py train`: a train under way, its order and its step.
    - `factory.py instruct --list`: every open instruction, its words, its rank and its how-to-check
      words.

    Then follow each instruction's own how-to-check words: they say what shows where that instruction
    stands (a plan file, a count of seeds landed, a command another repo has), and the supervisor reads
    or runs what they name. An instruction with none is judged from the reads above.

    ### Status is one input

    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation && grep -n "stalled_of\|_stall_reading\|_stalled_changes\|touched_ago\|last_touched\|STALL_MINUTES\|_train_order\|train_run_held\|_ticket_alive\|factory_enabled\|train_order\|member_state\|read_land_step\|read_step\b\|read_train\|read_step(" -r scripts plugins/factory/scripts | cut -c1-190
Exit: 0
Output:
    plugins/factory/scripts/train.py:1777:    state = factory.read_train(main)
    scripts/board.html:1032:  const touched = c.touched_ago === null || c.touched_ago === undefined ? "never touched"
    scripts/board.html:1033:    : `last touched ${age(c.touched_ago)} ago`;
    scripts/board.html:1329:  if (k === "touched_ago" || k === "opened_ago") return v === null || v === undefined ? v : age(v);
    plugins/factory/scripts/run_state.py:31:but a record's, which are `run_records.py`'s, read as `factory.run_records.<name>` (`read_step()`
    scripts/retro.py:4038:    return sdlc._own_repo(home) or sdlc.factory_enabled(home)[0]
    plugins/factory/scripts/factory.py:2567:    train_ = read_train(root)
    plugins/factory/scripts/factory.py:2568:    at = run_records.member_state(train_, folder.name)
    plugins/factory/scripts/factory.py:4656:        old = run_records.read_step(path.read_text(encoding="utf-8", errors="replace"))
    plugins/factory/scripts/factory.py:4680:    old = run_records.read_step(before or "") or {}
    plugins/factory/scripts/factory.py:4796:        old = run_records.read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    plugins/factory/scripts/factory.py:4805:    state = read_train(root)
    plugins/factory/scripts/factory.py:6270:def _ticket_alive(lock: Path) -> bool:
    plugins/factory/scripts/factory.py:6306:            if time.time() - path.stat().st_mtime > BUSY_STALE and not _ticket_alive(path):
    plugins/factory/scripts/factory.py:10124:    named = read_train(root)
    plugins/factory/scripts/factory.py:10702:    read-only, never created or removed (`_ticket_alive()`); None outside git, where none can be
    plugins/factory/scripts/factory.py:10707:    return any(_ticket_alive(p) for p in where.glob(run_records.BUSY_GLOB.format(change)))
    plugins/factory/scripts/factory.py:10712:    idle more than `STALL_MINUTES` since `since`; None when liveness or the time can't be read."""
    plugins/factory/scripts/factory.py:10715:    idle = (now - _stamp_time(since)).total_seconds() > run_records.STALL_MINUTES * 60
    plugins/factory/scripts/factory.py:11417:def read_train(root: Path) -> dict | None:

### Call 5

Command:
    sed -n 90,400p plugins/factory/prompts/orienting.md
Exit: 0
Output:
    How an instruction's words, how-to-check words and short name are drafted, shown and recorded is
    the build skill's *Words about the queue* (`skills/build/words.md`). At each update the supervisor
    follows the how-to-check words to say where the instruction stands. They may name any command or
    file, outside the repo included. Nothing guards what it runs or reads: the repo's own scripts
    refuse what they should, every command still runs behind the session's permissions, and the
    person allows a write outside the repo.

    ### Claude Code's own features

    The supervisor reuses what Claude Code already has rather than building its own. `/goal` may hold
    a bounded stretch the person sets ("until 010 lands"), and a self-paced `/loop` may be a fallback
    heartbeat between events: both optional, both the person's to start, never the supervisor's.
    Claude Code's task list is not used: it is off on current models, and it isn't a record the next
    session can read. *Next for you* is a numbered list in the reply's markdown.

    ### After a summary

    A context summary cuts the skills' text, and this file's with it. After one, the factory's hook
    (`instruct --hook`) prints this file whole, then the open instructions, so no `Read` of it is
    needed; then read the state afresh, as *What to read* says, before saying where anything stands.

### Call 6

Command:
    sed -n 1,90p plugins/factory/prompts/orienting.md | tail -n +38; echo =======; cat skills/status/SKILL.md; ls skills/status tests; echo CPUS $SDLC_CPUS
Exit: 0
Output:
    test_ship_rounds.py
    test_short_questions.py
    test_skills.py
    test_spawn_git.py
    test_stage_lifecycle.py
    test_stalled.py
    test_status.py
    test_suite_shape.py
    test_supervisor.py
    test_surface.py
    test_train_lifecycle.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
    CPUS 1

### Call 7

Command:
    sed -n 280,330p scripts/run_records.py; echo ------; sed -n 600,630p scripts/run_records.py; echo -----; sed -n 700,775p scripts/run_records.py; echo ------; sed -n 1330,1450p scripts/run_records.py; echo -----; sed -n 1900,1975p scripts/run_records.py
Exit: 0
Output:
        return {
            "step": step.group(1), "round": int(rnd) if rnd else None,
            "moves": int(moves) if moves else None, "limit": int(limit) if limit else None,
            "since": field(SINCE_RE), "after": field(AFTER_RE),
            "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
            "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
            "waits": field(WAITS_RE),
        }  # fmt: skip


    def read_land_times(text: str) -> list[dict]:
        """`runs/land-times.jsonl`'s rows, as `factory.py`'s `read_land_times()` reads them (a test
        pins the two over a shared table): each `{"step", "round", "seconds"}`, a row that won't read
        passed over."""
        rows = []
        for line in text.splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue

### Call 8

Command:
    sed -n 870,915p scripts/sdlc.py; echo; echo -----; sed -n 4375,4500p scripts/sdlc.py; echo -----; sed -n 4940,5180p scripts/sdlc.py
Exit: 0
Output:
            )
        attempt = len(run_records.gate_attempts(path)) + 1
        output = run_records.placeholders(output, checkout, _hand_main(checkout))
        # The `python` the check's `PATH` finds first, as `factory.py gate` records it (332).
        python = run_records.placeholders(python_found(host_env()), checkout, _hand_main(checkout))
        tail = "".join(f"    {line}\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
        tail = tail or "    (no output)\n"
        tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
        section = (
            f"## Attempt {attempt}\n\nVerdict: {verdict}\nCommand: {command}\n"
            f"Build: {build}\nExit: {exit_text}\nPython: {python}\nSeconds: {seconds}\n"
            f"Waited: {waited}\n"
            f"Tree: {tree}\n\n"
            f"Last {GATE_TAIL} lines of its output:\n\n{tail}"
        )
        # The first line is the latest verdict; the attempts before it stay as they were.
        earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
        path.parent.mkdir(parents=True, exist_ok=True)
        text = f"GATE: {verdict}\n{earlier}\n{section}"

### Call 9

Command:
    sed -n 6970,7030p scripts/sdlc.py; echo -----; sed -n 7825,8110p scripts/sdlc.py
Exit: 0
Output:
    def touched_paths(entry: dict, folder: Path, home: Path, trunk: str | None) -> list[str]:
        """Every path the change has touched: what its branch changed against the base branch, and in
        a worktree of its own, its uncommitted edits. Nothing from the branch without a base branch."""
        paths = []
        if trunk:
            span = f"refs/heads/{trunk}...refs/heads/{entry['change']}"
            # `-z`, as `_dirty_paths()` reads them: unquoted, so both compare as the same text.
            out = _git(home, "diff", "-z", "--name-only", "--no-renames", span) or ""
            paths += out.split("\0")
        checkout = checkout_of(folder)
        if checkout.resolve() != home.resolve():
            paths += _dirty_paths(checkout)
        return [p for p in paths if p]


    def rebasing_branches(root: Path, trees: list[tuple[Path, str]] | None = None) -> set[str]:
        """The branches a rebase is stopped on: it detaches the worktree's HEAD, so `worktrees()` no
        longer names them, and `_change_trees()` reads each from the rebase's own record. `trees` is
        that list when the caller already has it."""
        trees = _change_trees(root) if trees is None else trees

### Call 10

Command:
    sed -n 13960,14560p scripts/sdlc.py
Exit: 0
Output:
    STATUS_WIDTH = 100


    def _cut(text: str, width: int) -> str:
        """`text` on one line of at most `width` characters, ending `…` when cut."""
        text = " ".join(text.split())
        return text if len(text) <= width else text[: width - 1].rstrip() + "…"


    # `status`'s sections for the open changes, the board's columns in its order (`column()`), Needs
    # you printed last, after Problems.
    STATUS_STATES = (
        ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
        ("ready", "Ready"), ("landing", "Landing"),
    )  # fmt: skip
    STATUS_TILDE = "    ~ = scaffolded from the template, not written yet"


    ...
    </persisted-output>

### Call 11

Command:
    sed -n 11405,11470p plugins/factory/scripts/factory.py; sed -n 10695,10760p plugins/factory/scripts/factory.py; sed -n 255,310p scripts/board.py; sed -n 465,540p scripts/board.py; sed -n 625,720p scripts/board.py
Exit: 0
Output:
    def unbuilt_row(entry: dict) -> dict:
        """`unbuilt_row`, the row's text, and `unbuilt_hover`, `D<n> (<source>): <question>` for each
        answer, at `test` while `unbuilt` (`run_records.unbuilt()`) names any; None and [] else."""
        found = (entry.get("unbuilt") or []) if entry.get("stage") == "test" else []
        return {
            "unbuilt_row": UNBUILT_ROW if found else None,
            "unbuilt_hover": [f"{u['id']} ({u['source']}): {u['question']}" for u in found],
        }


    # The three columns whose card waits on the person (457 R1), and so carries the row.
    WAITING = ("needs-you", "stalled", "ready")
    # An escalation's own needs at `test` (`sdlc.needs_of()`'s words), the open escalation's row.
    ESCALATION_NEEDS = ("decide ", "confirm ", "reconsider", "acknowledge ")
    ESCALATION_ONLY = ("gate it green", "read the escalation")
    # Each state's hover (457 R5): one fixed sentence.
    YOURS_WHY = {
        "landing-stopped": "The landing stopped at a step, and waits for you to fix what it names.",

### Call 12

Command:
    sed -n 13990,14300p scripts/sdlc.py
Exit: 0
Output:
            for w in nxt["warnings"]:
                print(f"    ⚠  {w}")

        # The person's open instructions about the queue (434 R8): standing notes the supervisor
        # keeps, never a step waiting on the person, so a section of their own, not Needs you.
        if a.get("instructions") or a.get("instruction_problems"):
            print(f"\n■ Your instructions: {len(a.get('instructions') or [])}")
            for line in a.get("instructions") or []:
                print(instruction_line(line))
            for p in a.get("instruction_problems") or []:
                print(f"    ⚠  {p}")

        # Nudges, not gates: one line each, only when it applies, and nothing runs. Never a problem:
        # `vet --strict` refuses on a problem, and a plugin update mustn't fail every host's.
        if a.get("setup"):
            print(f"\n■ Setup: {a['setup']}")
        if a.get("update"):
            print(f"\n■ Update: {a['update']}")
        if up := a.get("unpushed"):
            print(f"\n■ Unpushed: {unpushed_line(up)}  /sdlc:publish")

### Call 13

Command:
    sed -n 14300,14575p scripts/sdlc.py; grep -n "stalled" scripts/board.py scripts/board.html | cut -c1-200; grep -n "^def owed" -A28 scripts/run_records.py
Exit: 0
Output:
    659-def read_land_stop(folder: Path) -> dict | None:
    660-    """The stop a factory landing recorded in `folder`'s `runs/land-step.md`, a `stop` or a train's
    661-    `eject` (`LAND_STOPS`, as the board reads them): the step it stopped after (`after`, None when
    662-    the record names none) and its problems as the factory worded them, the plain line first. None
    663-    for a landing under way, no record, or one that won't read: a landing is the factory's until
    664-    its record says it stopped, so `status` never says it did on a guess; the board reads a
    665-    garbled record as a problem of its own."""
    666-    try:
    667-        lines = (folder / LAND_STEP).read_text(encoding="utf-8", errors="replace")
    668-    except OSError:
    669-        return None
    670-    lines = lines.splitlines()
    671-    step = STEP_RE.match(lines[0]) if lines else None
    672-    if not step or step.group(1) not in LAND_STOPS:
    673-        return None
    674-    after = [m.group(1) for m in map(AFTER_RE.match, lines) if m]
    675-    return {
    676-        "after": after[0] if after else None,
    677-        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
    678-    }

### Call 14

Command:
    sed -n 1,420p tests/test_stalled.py
Exit: 0
Output:
                    found[str(path)] = (path.read_bytes(), path.stat().st_mtime_ns)
        return found


    def test_status_reading_writes_nothing(tmp_path, capsys) -> None:
        """435 R12: `status --json` with a held busy lock and a stale owed record writes, creates and
        removes nothing, and finds the change live, never stalled."""
        root = _stalled_repo(tmp_path, capsys)
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        holder = _holding(common / factory.run_records.BUSY_NAME.format(NAME, "held"))
        try:
            _git(root, "status", "--porcelain")
            before = _tree(root, common)
            assert sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False)) == 0
            assert json.loads(capsys.readouterr().out)["changes"][0]["stalled"] is None
            assert _tree(root, common) == before
        finally:
            holder.communicate("", timeout=30)
        assert sdlc.busy_held(root, NAME) is False
        assert sdlc.busy_held(tmp_path / "nowhere", NAME) is None

### Call 15

Command:
    cat tests/test_train_lifecycle.py; grep -n "^def \|^    def " tests/test_status.py; sed -n 1,80p tests/test_status.py
Exit: 0
Output:
    @pytest.fixture(scope="module")
    def made(tmp_path_factory) -> dict[str, Path]:
        """The repos every case copies: `ready`, two changes ready to land and no train; and `begun`,
        a train begun over both."""
        where = tmp_path_factory.mktemp("trains")
        ready = _three(where, n=2)[0]
        begun = lifecycles.copy_repo(ready, where / "begun")
        assert factory.train.cmd_train(begun, begin=["001", "002"], by="auto") == 0
        return {"ready": ready, "begun": begun}


    @contextmanager
    def _lock(root: Path, held: bool = True):
        """The train's run lock, held as a loop holds it, by a descriptor of its own."""
        if not held:
            yield
            return
    ...
    </persisted-output>

### Call 16

Command:
    grep -n "train_order\|_train_order" -r tests docs plugins AGENTS.md | cut -c1-200; grep -n "def test_the_readme_names_cores_reads_of_the_factory" -A40 -r tests; grep -n "What sdlc reads and writes" -A75 plugins/factory/README.md; grep -n "sdlc:status" -r README.md docs AGENTS.md plugins skills guide defaults evals .sdlc/*.md scripts| cut -c1-260
Exit: 0
Output:
    skills/idea/SKILL.md:193:enabled, `/sdlc:intent` otherwise), or nothing, and `/sdlc:status` puts it forward.
    skills/intent/SKILL.md:51:argument that is an entry's id (`2026-10-01-2`, as `/sdlc:status` prints it) names that entry, and
    skills/intent/SKILL.md:228:`/sdlc:status` showed earlier. Other sessions open changes too, and a number shown here is only
    skills/retro/SKILL.md:3:description: Run a retrospective, the outermost loop — look across every change and release since the last one, from counts the script gathers, and make five passes (cost, architecture, process, product, direction).
    skills/retro/SKILL.md:444:  `/sdlc:status` puts forward only the phase that's next. A change to the review doc or to
    guide/process.md:16:`/sdlc:release`, `/sdlc:publish`, `/sdlc:retro`, `/sdlc:status`, `/sdlc:health` and
    guide/process.md:201:can't see. `/sdlc:status` counts them, and `/sdlc:ship` gives each a disposition: carried to a new
    guide/process.md:386:`/sdlc:status` puts open bugs first, most severe first. `/sdlc:intent <id>` opens the change that
    guide/process.md:453:release is out pushes what has landed since, alone. `/sdlc:status` says **Unpushed** when closed
    guide/process.md:461:`release.version_files`, nothing is bumped or pushed: `sdlc.py unreleased` and `/sdlc:status` still
    guide/process.md:484:owe but lack or never filled in, ideas marked `[building]` with nothing behind them, a `.sdlc/work/` git ignores, and a change counter that doesn't hold a number. `/sdlc:status` shows each open change's age.
    guide/process.md:565:- **Age of open intents.** `/sdlc:status` prints it. An intent at `stage: plan` for a month is a
    guide/process.md:586:1. `/sdlc:status`: see what's open and what it recommends next.
    guide/process.md:591:6. When `/sdlc:status` says Release due, `/sdlc:release`, then `/sdlc:publish` when it's time users had them.
    skills/ship/SKILL.md:3:description: Close out a change — run the repo's gate and any slow gate it configures, review the diff against the repo's review passes, including the change's own folder, then commit the code and the folder together
    evals/fixtures/built/change/.sdlc/work/001-reopen-drafts/intent.md:17:> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.
    evals/fixtures/built-tier2/change/.sdlc/work/002-rename-drafts/intent.md:17:> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.
    evals/fixtures/shipped/change/.sdlc/work/001-reopen-drafts/intent.md:18:> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.
    evals/fixtures/tier2-plan/change/.sdlc/work/002-draft-titles/intent.md:17:> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.
    scripts/retro.py:3984:    "sdlc:status": "outside",

### Call 17

Command:
    sed -n 55,330p tests/test_train_lifecycle.py
Exit: 0
Output:
    @pytest.mark.parametrize("command", STARTS)
    def test_no_build_starts_on_a_change_live_in_a_train(tmp_path, monkeypatch, capsys, command):
        """R11: `start --for build`, `patch` and `restart` refuse a change exactly in the states the
        member table's `builds` leaves out, `live` alone, naming the train and the way on and writing
        nothing; a state added to the table goes ahead, so the table is what they read."""
        assert set(lifecycles.states(MEMBER)) - set(MEMBER["builds"]) == {"live"}
        build, start = STARTS[command]

        def held(state: str | None) -> list[str]:
            root = _member(tmp_path / f"{state}-{len(list(tmp_path.iterdir()))}", state, build)
            before = _files(root / ".sdlc")
            code, out = _run(capsys, start, root)
            why = [r for r in out.get("refusals") or [] if "landing train" in r]
            assert bool(why) == bool(code), out
            assert not why or _files(root / ".sdlc") == before, "a refusal writes nothing"
            return why

        for state in lifecycles.states(MEMBER):
            assert bool(held(state)) == (state not in MEMBER["builds"]), state

### Call 18

Command:
    sed -n 330,760p tests/test_train_lifecycle.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_no_reader_of_either_state_is_left_out() -> None:
        """R9: every function in the scripts that reads the train's state or a change's in it is
        listed, and none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(root):\n    return factory.read_train(root)\n"
            "def carded(card):\n    return card.get('loop_idle')\n"
            "def taken(state):\n    return state['ejected']\n"
            "def other(state):\n    return state['order']\n"
        )
        assert lifecycles.found_in("train", sample, _reads) == {
            "train.asked", "train.carded", "train.taken"
        }  # fmt: skip
        assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left

### Call 19

Command:
    sed -n 3315,3360p tests/test_board.py; grep -n "^def \|^    def \|^@pytest.fix" tests/test_status.py; sed -n 1,110p tests/test_status.py; cat tests/in_process.py | head -80
Exit: 0
Output:
    # `test_every_module_cache_is_reset_or_named` fails on any other.
    EXEMPT = {
        "COMMANDS": "filled at import, by each `@command`",
        "LOOP_MARKERS": "put back after each call, as the call found it",
        "_GIT_MEMO": "a step starts with none and leaves the parent's emptied, as a process does",
        "_LOCK_DEPTH": "checked: a call is refused while it shows `_main_lock()` held",
        "RETIRED_KEYS": "a constant table no code writes",
        "_READING": "cleared by `_read_memory()` before each memory reading it keeps",
        "_LAST_READING": "rewritten by `_read_memory()` with each reading, before any reader takes it",
        "factory": "a binding, set to `factory.py`'s globals as the module loads",
        "sdlc": "a binding, set to `sdlc.py`'s globals as the module loads",
    }

    _DEPTH = [0]
    _REAL_POPEN = subprocess.Popen
    SCRIPTS = frozenset({"sdlc.py", "factory.py"})


    class InProcessRefused(AssertionError):
        """An in-process call met state a real child would never share: the test fails, naming it."""

### Call 20

Command:
    grep -n "orienting\|skills/status\|sdlc:status\|\"status\"" tests/test_skills.py tests/test_supervisor.py tests/test_next_up.py tests/test_modules.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_prompts.py tests/test_registry.py tests/test_comment_health.py | cut -c1-200; grep -n "def test_a_skill_s_side_files" -A45 tests/test_skills.py; grep -n "def test_status_reads_next_up_s_two_groups" -A30 -r tests
Exit: 0
Output:
    tests/test_skills.py-806-def test_intent_asks_what_a_change_reworks_and_writes_it() -> None:
    tests/test_skills.py-807-    """R7: rework is what people declare, so intent asks when the problem traces back, inside the
    tests/test_skills.py-808-    interview (no new stop), and writes the line with the other frontmatter lines."""
    tests/test_skills.py-809-    steps = _steps("intent")
    tests/test_skills.py-810-    assert "When the problem traces to an earlier change" in steps["1"]
    tests/test_skills.py-811-    assert "`reworks: [041]`" in steps["1"]
    tests/test_skills.py-812-    assert "`reworks:` line" in steps["3"] and "`reworks:` line under `depends_on:`" in steps["5"]
    tests/test_skills.py-813-
    tests/test_skills.py-814-
    tests/test_skills.py-815-@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    tests/test_skills.py-816-def test_no_skill_reads_the_file_pairs_rework_left_behind(skill: Path) -> None:
    tests/test_skills.py-817-    """R8: `rework_common` went with the file pairs; a skill naming it reads a key retro no longer
    tests/test_skills.py-818-    prints."""
    tests/test_skills.py-819-    assert "rework_common" not in _skill_text(skill)
    tests/test_skills.py-820-
    tests/test_skills.py-821-
    tests/test_skills.py-822-def test_retro_reranks_the_register_behind_its_one_approval() -> None:
    tests/test_skills.py-823-    """064 R2–R4: the direction pass proposes the changed `Priority:` and `Theme:` lines, never a
    tests/test_skills.py-824-    nit's or a built entry's, names retire candidates without removing them, asks in its one
    tests/test_skills.py-825-    question, and writes each line in place."""

### Call 21

Command:
    grep -n "Stalled\|stalled\|orient\|Machine\b.*line\|■ " docs/REFERENCE.md docs/CONTRIBUTING.md docs/PROCESS.md docs/FEATURES.md plugins/factory/README.md | cut -c1-240; ls .sdlc .sdlc/work; grep -n "2026-12-22-8" -A8 .sdlc/work/inbox.md
Exit: 0
Output:
    inbox.md
    15:## [2026-12-22-8] [nit] the status skill should say a put-back change's Landing line is a wait while its patch round runs
    16-
    17-Left undone by 519-patch-round-lifecycle, filed as a nit when it landed: `skills/status/SKILL.md` still says a put-back change's Landing line is always `→ /sdlc-factory:land NNN`; while a patch round runs it is now the wait for that roun
    18-See .sdlc/work/519-patch-round-lifecycle/notes.md in its commit.
    19-
    20-Theme: docs
    21-Paths: skills/status/SKILL.md
    22-Cost: S
    23-Value: med
    --
    28:One command to remember: the person invokes /sdlc:status whether or not the factory is enabled, and gets more when it is, rather than a separate orientation the supervisor gives. Its report becomes WHERE THINGS STAND (in progress, blocke
    29-After: 2026-12-22-7
    30-Theme: status
    31-Raised 2026-12-22.
    32-
    33-## [2026-12-22-13] [idea] PR landing: fold a teammate's fixups into the change's commit
    34-
    35-In PR mode a reviewer or teammate may push a fixup straight to a change's PR branch. P1
    36-(2026-12-21-6) refuses such a branch, naming the commits it didn't write. This lets close take them:

### Call 22

Command:
    ls .sdlc/work/524-status-gives-the-orientation/runs; git -C . log -3 --stat --format=%s -- '*checks.md' | head; git show 6234b975 --stat | head -40; git show 6234b975:.sdlc/work/523-lifecycle-tables/checks.md 2>/dev/null | head -60; grep -n "sdlc-path" plugins/factory/scripts/factory.py plugins/factory/skills/*/SKILL.md plugins/factory/prompts/* | head -12
Exit: 0
Output:
    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## the docs name each table

    The docs name each table by hand, in prose no test reads, so only an edit that takes the name out
    fails it.

    ```sh
    grep -q '^### The lifecycle tables$' docs/CONTRIBUTING.md && ! grep -q "patch round's states" docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE docs/CONTRIBUTING.md && grep -q PATCH_LIFECYCLE docs/CONTRIBUTING.md && grep -q TRAIN_LIFECYCLE do
    ```
    plugins/factory/scripts/factory.py:289:    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    plugins/factory/scripts/factory.py:11008:    "sdlc-path",
    plugins/factory/skills/land/SKILL.md:9:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
    plugins/factory/skills/land/SKILL.md:54:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path && \
    plugins/factory/skills/land/SKILL.md:73:a train follows the base branch moving under it before it stops. `sdlc-path` is the `sdlc.py`

### Call 23

Command:
    sed -n 915,932p docs/REFERENCE.md; echo ...; sed -n 996,1062p docs/REFERENCE.md; echo ...; sed -n 1246,1260p docs/REFERENCE.md; echo ...; sed -n 950,975p plugins/factory/README.md; sed -n 1030,1040p plugins/factory/README.md; sed -n 1244,1262p plugins/factory/README.md; sed -n 83p docs/FEATURES.md; sed -n 97p docs/FEATURES.md; sed -n 171p docs/FEATURES.md; sed -n 8,16p README.md; sed -n 120,126p README.md; sed -n 10,20p docs/PROCESS.md
Exit: 0
Output:
    | `/sdlc:intent` | to start a change: say why, in your words; it gets its own worktree and branch |
    | `/sdlc:spec` | for a substantial (Tier 2) change: numbered requirements and the design |
    | 1 | a small, contained change | `intent.md`, with a short Approach |
    | 2 | anything others rely on, or near an invariant | `intent.md`, `spec.md`, `plan.md` |

    `/sdlc:status` tells you where every open change is and what to do next, from any worktree. Requests
    not ready to be a change go in `.sdlc/work/inbox.md`, where `/sdlc:idea` files them from any
    checkout and the command status names starts a change from one (`/sdlc-factory:build <id>` with
    the factory enabled, else `/sdlc:intent <id>`); give one
    that a change, its patch round, a landing train and a deploy each go through.

    ## The change loop

    A Tier 1 change skips design; a Tier 0 change has no folder and is committed directly. Either way
    of building, by hand or by the factory, ends at the same ship and close. `/sdlc:status` and
    `/sdlc:dashboard` read every open change at any point and write nothing.

    ```mermaid
    flowchart TD
      update["/sdlc:update, when a session says a release is out<br/>calls: config, update<br/>runs: claude plugin update, per install"] --> wupdate["WAIT: /sdlc:update"]

### Call 24

Command:
    grep -n "stalled_of\|_stall_reading\|cli_status\|print_status\|_stalled_changes" -r tests | cut -c1-170; grep -n "factory_enabled\|enabledPlugins" -r tests | cut -c1-150 | head -20; sed -n 1,75p tests/lifecycles.py; grep -n "^def " tests/lifecycles.py; sed -n 2775,2800p tests/test_skills.py; sed -n 2935,2985p tests/test_skills.py; sed -n 1515,1545p tests/test_skills.py
Exit: 0
Output:
        hook = hooks["hooks"]["SessionStart"][0]["hooks"][0]
        assert hooks == {
            "description": hooks.get("description"),
            "hooks": {
                "SessionStart": [
                    {
                        "matcher": "compact",
                        "hooks": [
                            {"type": "command", "command": INSTRUCT_HOOK, "timeout": hook["timeout"]}
                        ],
                    }
                ],
            },
        }
        assert isinstance(hooks["description"], str) and hooks["description"]
        assert 0 < hook["timeout"] <= 30


    def test_the_factory_depends_on_sdlc_and_shares_its_version() -> None:
        factory, sdlc = _manifest(FACTORY), _manifest(ROOT)

### Call 25

Command:
    sed -n 1,130p tests/test_factory_sweep.py; grep -n "^def \|^    def " tests/test_factory_sweep.py | head -60; grep -n "^def _change\b" -A45 tests/factory_helpers.py; grep -n "^def _dirty_paths" -A25 scripts/sdlc.py; grep -n "^def park\b\|^def read_stop\b\|^def _park_deadline_at" -A25 scripts/run_records.py scripts/sdlc.py | cut -c1-150; sed -n 740,815p scripts/board.py; sed -n 540,625p scripts/board.py
Exit: 0
Output:
        entry["shipping"] = read(
            "its ship marker", lambda: sdlc.shipping_of(home, name, rec["stage"], now), None
        )
        # A landing in flight, as `status` reads it (`run_records.landing()`); its problem is the
        # track's own, already added where the track was read.
        entry["in_flight"] = sdlc.run_records.landing(folder, rec["stage"])[0]
        # And whether it has a place in a train, whose run lock `_mark_loops()` tries (401).
        entry["in_train"] = entry["in_flight"] and sdlc.run_records.in_train(folder, rec["stage"])
        entry["seen"] = read("its progress", lambda: sdlc.seen_stage(entry, folder, home, trunk), None)
        # A landing that stopped, as `run_records.read_land_stop()` reads it for `status`: from
        # the track already read, so the card and its column come from one reading of the record.
        landing = entry.get("progress") or {}
        entry["land_stop"] = (
            {"after": landing["after"], "problems": landing["problems"]}
            if landing.get("kind") == "land" and landing.get("stopped")
            else None
        )
        # A hold (291) at `plan` or `design`: what it waits on is set once every card is read.
        entry["held"] = (
            read(sdlc.run_records.HELD.as_posix(),

### Call 26

Command:
    grep -n "^def _change_trees\|^def worktrees\|^def held_by_rebase\|^def ready_to_close\|^def work_dir\|^def checkout_of\|^def _ledger_dir\|^def git_common_dir" -A24 scripts/sdlc.py | cut -c1-140; grep -rn "TRAIN_STATE\|train state\|train's \`order\`" scripts AGENTS.md docs plugins/factory/README.md plugins/factory/scripts | cut -c1-200; grep -n "LAND_STOPS" scripts/*.py
Exit: 0
Output:
    scripts/sdlc.py:4950:    """The factory's train under way, its `order`, read from `run_records.TRAIN_STATE` in the
    scripts/sdlc.py:4952:    only: core never writes the train state nor acts on it (463 R8)."""
    scripts/sdlc.py:4955:        text = (common / run_records.TRAIN_STATE).read_text(encoding="utf-8") if common else ""
    plugins/factory/scripts/landing.py:7:helpers both halves of the landing call. The train (`train`, its state `TRAIN_STATE` in the git
    plugins/factory/README.md:260:  put-back keeps it. A train state written before this held a fix the landing no longer makes:
    plugins/factory/README.md:1769:- **The train's run lock**, for the board and `status` (`train_run_held()`); the train state
    plugins/factory/README.md:1770:  (`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
    plugins/factory/scripts/train.py:9:The state: `TRAIN_STATE`, in the git common dir, never in a tree, written by `write_train()`
    plugins/factory/scripts/train.py:182:# state, `TRAIN_STATE` in the git common dir, never in a tree: each reading names the next step and
    plugins/factory/scripts/train.py:190:    return where / factory.run_records.TRAIN_STATE if where else None
    plugins/factory/scripts/train.py:1337:# A train state written before 456 holding a fix the landing no longer makes (R21): the reading
    plugins/factory/scripts/train.py:2029:    worktree, nor kept with no modes, as a train state from before 298 is (R11). Else nothing is
    plugins/factory/scripts/train.py:2074:    their merge base with it, rebased onto it, with no train state and no landing round: `current`,
    scripts/board.py:1070:    stopped = step in sdlc.run_records.LAND_STOPS
    scripts/run_records.py:269:# `LAND_STOPS` are the steps the board and `status` read as a stop, and `LAND_STEPS` the steps the
    scripts/run_records.py:272:LAND_STOPS = ("stop", "eject")
    scripts/run_records.py:661:    `eject` (`LAND_STOPS`, as the board reads them): the step it stopped after (`after`, None when
    scripts/run_records.py:672:    if not step or step.group(1) not in LAND_STOPS:
    scripts/run_records.py:684:    the landing's track (`LAND_STEPS`) other than a stop (`LAND_STOPS`). A record that doesn't open
    scripts/run_records.py:699:    return name in LAND_STEPS and name not in LAND_STOPS, None

### Call 27

Command:
    sed -n 540,725p tests/test_stage_lifecycle.py; sed -n 815,850p tests/test_stage_lifecycle.py; grep -n "HOME" tests/conftest.py | head; grep -n "def _train_waits" -A40 plugins/factory/scripts/train.py; grep -n "def write_train" -A25 plugins/factory/scripts/train.py; grep -n "def land_step_text" -A40 plugins/factory/scripts/factory.py
Exit: 0
Output:
    4782-def _record_land(
    4783-    root: Path, folder: Path, step: str, problems: list[str] = (), waits: str | None = None
    4784-) -> None:
    4785-    """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and
    4786-    round hold (the reviewers started together share one start); a `stop` or an `eject` records
    4787-    the step it stopped after, the one the record named, and `problems`; a change a train names
    4788-    carries its place, `TRAIN: k of n`, and the train's moves; a `wait` what it waits on
    4789-    (`WAITS:`). When the step or round changes, the one replaced (never a stop) is added to
    4790-    `runs/land-times.jsonl` with its seconds since its `SINCE:` and that `since`, for the board's
    4791-    typical times and `sdlc`'s close, which times the landing from the earliest. Each problem
    4792-    is written through `_placeholders()`, as the other records the change commits, so a refusal
    4793-    naming this machine's paths never fails the repo's scan."""
    4794-    path = folder / run_records.LAND_STEP
    4795-    try:
    4796-        old = run_records.read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    4797-    except OSError:
    4798-        old = None
    4799-    moves = folder / LAND_MOVES
    4800-    out = {
    4801-        "step": step, "round": land_round(folder) or None,

### Call 28

Command:
    sed -n 355,400p tests/test_status.py; sed -n 245,300p tests/test_status.py; grep -n "stalled\|owed" tests/test_board.py tests/test_modules.py tests/test_board_browser.py | cut -c1-160 | head -40; grep -n "orienting" -r docs plugins skills AGENTS.md README.md | cut -c1-220; sed -n 11000,11030p plugins/factory/scripts/factory.py; sed -n 50,80p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    from the supervisor ledger in the git common dir, ranked first: each line's `id`, `words`, its
    `rank` (1 at the top; none for a standing instruction), its how-to-check words (`check`) and the
    change numbers and seed ids it `names`. Run it again after a context summary, and before a step on
    a change or seed a line names, then act on what it shows: a line naming a change in the batch is
    shown with that change in Step 1, in the person's words. It records and never acts: a line that
    should stop a run does it through a hold, never through the ledger itself. Whether to land now or
    wait, and the update after the train ends, are the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing; after a
    context summary the factory's hook prints it, so no `Read` is needed then.

    `config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal
    lands without asking, `batch`, the most changes one landing takes, and `land.moves`, the most times
    a train follows the base branch moving under it before it stops. `sdlc-path` is the `sdlc.py`
    the landing runs; a refusal there (no `sdlc` installed, or another version) is a stop: say it,
    and stop. `train` says whether a train is **under way** (`under_way`): one is, when an earlier run
    of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
    changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it
    (`resume.md`); a second train is refused while one is under way. A reading with `running: true` is
    a loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` lists the changes `ready` would, in its order (a change after what it
    depends on), or those named: `batch`, each with its `intent` (its `title`, `problem` and

### Call 29

Command:
    python3 - <<'E'
    p='.sdlc/work/524-status-gives-the-orientation/plan.md'
    s=open(p).read()
    head=s.split("## Files to change")[0]
    body='''## Files to change

    - `scripts/run_records.py`: `train_members(text)`, a pure function beside `train_order()`: the
      train's order, each change with `member_state()`'s answer, or None for a text `read_train()`
      refuses. An `order` item that is no name, or an entry that is no table, never raises. The
      `TRAIN_STATE` comment, which says core reads only the `order`, is corrected.
    - `scripts/sdlc.py`:
      - `_stall_reading()`: with no owed record that reads, it also tries the busy lock and gives
        `halted` (a stop or a park recorded) and `last_step` (`run_records.read_step()`).
      - `stalled_of()`: stays pure. With no owed record it takes `last_step`'s step, else `build`, and
        `touched_ago` for how long it has sat.
      - `_stalled_changes()` (`--json`): adds `touched_ago` (`last_touched()`) for a factory change at
        `build` with no record, and only then.
      - `_train_text()`, shared by `_train_order()` and the new `train_of()`, which adds the run lock
        (`train_run_held()`) and each live change's own step (`read_land_step()`), its checkout found
        by `_change_trees()`; `_train_lines()` words it.
      - `print_status()`: `■ Factory: enabled` after the first line, `■ Train: <n>` after the board's
        states. `cli_status()` fills both, and `--json` gains `train`.
    - `scripts/board.py`: nothing. It already puts `touched_ago` on each card before `stalled_of()`,
      and takes every field `_stall_reading()` gives.
    - `skills/status/SKILL.md`: description, Step 1 (the factory line, the Train section, a patch
      round's wait), Step 3 rewritten. `skills/status/factory.md` (new): the factory's judgment.
    - `plugins/factory/prompts/orienting.md`: *The update* points at status's report.
    - Docs: `plugins/factory/README.md` (*What sdlc reads and writes of the factory's*, the owed
      record's lines, *The supervisor keeps you oriented*), `docs/REFERENCE.md`, `docs/FEATURES.md`,
      `README.md`, `AGENTS.md` (*The factory*).
    - Tests: `tests/test_status.py`, `tests/test_stalled.py`, `tests/test_train_lifecycle.py`, and
      `tests/test_modules.py` (the README's names). `checks.md` (new) for the prose.

    Reused: `factory_enabled()`, `last_touched()`, `busy_held()`, `_ticket_alive()`, `idle_for()`,
    `read_step()`, `read_land_step()`, `member_state()`, `LAND_STOPS`.

    ## Work order

    1. **The factory line** (R1, R2): `cli_status()` and `print_status()`.
    2. **A run with no owed record** (R3, R4, R8): `_stall_reading()`, `stalled_of()`,
       `_stalled_changes()`; the board follows.
    3. **The train** (R5 to R8): `train_members()`, then `train_of()`, then the section and `--json`,
       with the lifecycle cells.
    4. **The skill and its side file** (R9 to R16), with their `checks.md` sections.
    5. **The orientation prompt and the docs** (R17, R18), with theirs.
    6. The whole gate (R19).

    ## Tests

    - R1, R2: `test_status.py`, the settings files in the repo and an empty home.
    - R3: `test_stalled.py`, the rule on plain readings, then a real run's folder with no `owed.md`:
      inside the minutes, its lock held, a stop, a park, autopilot's loop.
    - R4: `test_stalled.py`, one repo read by `status`, `--json` and the board.
    - R5, R6: `test_status.py`, a train of a landed, a put-back, a waiting, a stopped and a gated
      change, the loop's lock free and held; no train; a garbled one.
    - R7: `test_train_lifecycle.py`, a table of texts read by both, and the readers' cells.
    - R8: `test_stalled.py` and `test_status.py`, both trees before and after, with every child
      process `status` starts recorded.
    - R9 to R13, R15 to R18: `checks.md`, since only a revert of the prose could fail them, beside the
      suite tests the spec names.
    - R14: `test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate`, and `checks.md`.
    - R19: the gate.

    ## Rollback

    `git revert <sha>` undoes it all: nothing is written outside the repo, and no record's format
    changes. `status --json` loses `train`, which nothing reads yet.
    '''
    open(p,'w').write(head+body)
    E
    cat tests/conftest.py | grep -n "home\|environ\|setenv" | head -20; grep -n '"enabledPlugins"' -A4 ~/.claude/settings.json | head; grep -n "^STEP_RE\|^STEP =\|^PARKED\|^STOPPED =" scripts/run_records.py; sed -n 2860,2880p tests/test_sdlc.py; sed -n 2935,2950p tests/test_sdlc.py
Exit: 0
Output:
        return user


    @pytest.mark.portable
    @pytest.mark.portable
    def test_factory_detection_runs_nothing(tmp_path: Path, monkeypatch) -> None:
        """R3: three files read, nothing run: no `claude plugin list`, no git, nothing of the
        factory's own."""
        user = _user_home(tmp_path, monkeypatch)
        _settings(user, "settings.json", _plugins(sdlc_factory=True))

        def refuse(*args, **kwargs):
            raise AssertionError(f"ran {args}")

        monkeypatch.setattr(subprocess, "run", refuse)
        monkeypatch.setattr(subprocess, "Popen", refuse)
        assert sdlc.factory_enabled(tmp_path) == (True, "user")


    # ---------------------------------------------------------------- what a change needs (107)

### Call 30

Command:
    cat >> tests/test_status.py <<'E'


    # ---------------------------------------------------------------- 524: the factory line, the train


    def _enabled(root: Path, monkeypatch, on: bool | None) -> None:
        """An empty home, and the repo's own settings file enabling the factory (`on`), disabling it,
        or, with None, no file."""
        home = root.parent / "home"
        home.mkdir(exist_ok=True)
        monkeypatch.setenv("HOME", str(home))
        monkeypatch.setenv("USERPROFILE", str(home))
        path = root / ".claude" / "settings.json"
        path.unlink(missing_ok=True)
        if on is not None:
            path.parent.mkdir(exist_ok=True)
            text = json.dumps({"enabledPlugins": {"sdlc-factory@sdlc": on}})
            path.write_text(text, encoding="utf-8", newline="\n")


    def test_status_says_the_plugin_is_enabled_right_after_its_first_line(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """524 R1: with the factory enabled for the repo, `■ Factory: enabled` is the second line, once;
        disabled or named by no settings file, nothing says it."""
        root = _repo(tmp_path)
        _enabled(root, monkeypatch, True)
        lines = _status(root, capsys, monkeypatch).splitlines()
        assert lines[1] == "■ Factory: enabled" and " open, " in lines[0], lines[:3]
        assert sum("■ Factory" in ln for ln in lines) == 1
        for off in (False, None):
            _enabled(root, monkeypatch, off)
            assert "■ Factory" not in _status(root, capsys, monkeypatch), off


    def test_status_without_the_plugin_never_names_it(tmp_path, capsys, monkeypatch) -> None:
        """524 R2: not enabled, with no run, no supervisor ledger and no train, no line of `status`
        holds the word, an open change and a register entry listed or not."""
        root = _repo(tmp_path)
        (root / ".git" / "sdlc-factory-supervisor.jsonl").unlink()
        register = root / ".sdlc" / "work" / "inbox.md"
        register.write_text(
            "# Inbox\n\n## [2026-12-18-3] [idea] Sort drafts by date\n\nSort them.\n",
            encoding="utf-8", newline="\n",
        )  # fmt: skip
        _enabled(root, monkeypatch, None)
        for flags in ((), ("--all",)):
            out = _status(root, capsys, monkeypatch, *flags)
            assert "reopen-drafts" in out and "Sort drafts by date" in out, out
            assert "factory" not in out.lower(), out
    E
    uv run --group dev pytest -q tests/test_status.py -k "plugin" 2>&1 | tail -15
Exit: 0
Output:
            """524 R1: with the factory enabled for the repo, `■ Factory: enabled` is the second line, once;
            disabled or named by no settings file, nothing says it."""
            root = _repo(tmp_path)
            _enabled(root, monkeypatch, True)
            lines = _status(root, capsys, monkeypatch).splitlines()
    >       assert lines[1] == "■ Factory: enabled" and " open, " in lines[0], lines[:3]
    E       AssertionError: ['<tmp>/pytest-of-<user>/pytest-4452/test_status_says_the_plugin_is0/repo/.sdlc/work — 1 open, 1 total   today: 2026-12-22', '', '■ Planned: 0']
    E       assert ('' == '■ Factory: enabled'
    E
    E         - ■ Factory: enabled)

    <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation/tests/test_status.py:417: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_status.py::test_status_says_the_plugin_is_enabled_right_after_its_first_line
    1 failed, 1 passed, 11 deselected in 35.09s

### Call 31

Command:
    python3 - <<'E'
    p='scripts/sdlc.py'
    s=open(p,encoding='utf-8').read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a)
        s=s.replace(a,b)
    r('''today: {a['today']}")

        states = _by_state(a)
    ''','''today: {a['today']}")
        # What the status skill reads its side file for (524): said only when it is enabled, so a host
        # without the factory is told nothing of it.
        if a.get("factory"):
            print("■ Factory: enabled")

        states = _by_state(a)
    ''')
    r('''    a["deploys"] = deploys_of(home)
        # Unconfigured,''','''    a["deploys"] = deploys_of(home)
        a["factory"] = factory_enabled(home)[0]
        # Unconfigured,''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    uv run --group dev pytest -q tests/test_status.py 2>&1 | tail -5
    cat >> tests/test_stalled.py <<'E'


    # ---------------------------------------------------------------- 524: a run with no owed record


    def _bare(**over) -> dict:
        """A reading with no owed record that `stalled_of()` calls stalled: a factory change at
        `build`, touched half an hour ago, nothing running on it, no stop or park recorded."""
        rec = _rec(owed=None, touched_ago=30 * 60, last_step=None, halted=False)
        return rec | over


    def test_stalled_of_reads_a_run_with_no_owed_record() -> None:
        """524 R3: the last step recorded, else `build`, since the time it was last touched."""
        assert sdlc.stalled_of(_bare()) == {
            "step": "build", "round": None, "since": _stamp(30), "by": None,
            "command": "/sdlc-factory:build 008",
        }  # fmt: skip
        found = sdlc.stalled_of(_bare(last_step={"step": "review", "round": 2}))
        assert (found["step"], found["round"]) == ("review", 2)


    @pytest.mark.parametrize(
        "why, over",
        [
            ("inside the minutes", {"touched_ago": sdlc.run_records.STALL_MINUTES * 60}),
            ("its lock held", {"live": True}),
            ("liveness unknown", {"live": None}),
            ("the last touch unknown", {"touched_ago": None}),
            ("a stop or a park recorded", {"halted": True}),
            ("autopilot's, its loop running", {"opened_by": "autopilot", "autopilot_held": True}),
            ("past build", {"stage": "test"}),
            ("built by hand", {"mode": "manual"}),
            ("no clock", {"now": None}),
        ],
    )
    def test_stalled_of_leaves_a_run_with_no_owed_record(why, over) -> None:
        """524 R3: what is never called stalled with no owed record; past the minutes, the first is."""
        assert sdlc.stalled_of(_bare(**over)) is None, why
        assert sdlc.stalled_of(_bare(touched_ago=sdlc.run_records.STALL_MINUTES * 60 + 1)) is not None


    def _killed_repo(tmp_path: Path, minutes: float = 30) -> Path:
        """Change 008 at `stage: build`, its run killed before its first owed record: `runs/` holds the
        step it was at, and nothing in its folder was touched for `minutes`."""
        root = _change(tmp_path, tier=1, stage="build")
        _gate_config(root, "true")
        runs = _folder(root) / "runs"
        runs.mkdir(exist_ok=True)
        (runs / "step.md").write_text("STEP: gate\nROUND: 1\n", encoding="utf-8")
        _touched(root, minutes)
        return root


    def _touched(root: Path, minutes: float) -> None:
        at = datetime.now().timestamp() - minutes * 60
        for path in _folder(root).rglob("*"):
            os.utime(path, (at, at))


    def _readings(root: Path, capsys) -> tuple[dict | None, str, dict]:
        """The change's `stalled` in `--json`, `status`'s text, and its card."""
        capsys.readouterr()
        assert sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False)) == 0
        stalled = json.loads(capsys.readouterr().out)["changes"][0]["stalled"]
        assert sdlc.cli_status(root, root, argparse.Namespace(all=False)) == 0
        text = capsys.readouterr().out
        card = {c["change"]: c for c in sdlc._load_board().state(root)["changes"]}[NAME]
        return stalled, text, card


    def test_a_run_killed_before_its_first_record_is_stalled_everywhere(tmp_path, capsys) -> None:
        """524 R3, R4: `status`, `--json` and the board all call it stalled, at the step recorded,
        with the command that takes it, and the card's words name the step."""
        stalled, text, card = _readings(_killed_repo(tmp_path), capsys)
        body = text.split("■ Stalled: 1", 1)[1].split("\n■ ", 1)[0]
        assert "stalled at gate for 30 minutes: /sdlc-factory:build 008" in body, text
        assert "■ Building: 0" in text
        assert (stalled["step"], stalled["round"]) == ("gate", 1), stalled
        assert card["column"] == "stalled" and card["stalled"]["step"] == "gate", card["stalled"]
        assert card["yours"]["words"] == "Stalled at gate for 30 minutes", card["yours"]


    @pytest.mark.parametrize("why", ["touched just now", "a lock held", "a stop", "a park"])
    def test_a_run_with_no_record_that_moves_is_stalled_nowhere(tmp_path, capsys, why) -> None:
        """524 R3, R4: touched inside the minutes, a step running on it, or a stop or park recorded:
        none of the three readings calls it stalled."""
        root = _killed_repo(tmp_path)
        runs, holder = _folder(root) / "runs", None
        if why == "a stop":
            (runs / "stopped.md").write_text("STOPPED: rerun\nNEXT: rerun it\n", encoding="utf-8")
        if why == "a park":
            (runs / "parked.md").write_text("PARKED: gate\n", encoding="utf-8")
        _touched(root, 1 if why == "touched just now" else 30)
        if why == "a lock held":
            common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
            holder = _holding(common / factory.run_records.BUSY_NAME.format(NAME, "held"))
        try:
            stalled, text, card = _readings(root, capsys)
        finally:
            if holder:
                holder.communicate("", timeout=30)
        assert stalled is None and card["stalled"] is None and "■ Stalled" not in text, (why, stalled)


    def test_reading_a_run_with_no_record_writes_nothing(tmp_path, capsys, monkeypatch) -> None:
        """524 R8: the reading creates, changes and removes no file in the checkout or the git common
        dir, and starts no `factory.py`."""
        root = _killed_repo(tmp_path)
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        started, real = [], subprocess.Popen.__init__

        def noting(self, args, *rest, **kwargs):
            started.append(args if isinstance(args, str) else " ".join(map(str, args)))
            real(self, args, *rest, **kwargs)

        _git(root, "status", "--porcelain")
        before = _tree(root, common)
        monkeypatch.setattr(subprocess.Popen, "__init__", noting)
        stalled, _, card = _readings(root, capsys)
        assert stalled and card["stalled"], "the reading under test ran"
        assert _tree(root, common) == before
        assert started and not [c for c in started if "factory.py" in c], started
    E
    uv run --group dev pytest -q tests/test_stalled.py 2>&1 | tail -18
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 4.89s
    E       AssertionError: the reading under test ran
    E       assert (None)

    tests/test_stalled.py:368: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_stalled.py::test_stalled_of_reads_a_run_with_no_owed_record
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[inside the minutes-over0]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[its lock held-over1]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[liveness unknown-over2]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[the last touch unknown-over3]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[a stop or a park recorded-over4]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[autopilot's, its loop running-over5]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[past build-over6]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[built by hand-over7]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[no clock-over8]
    FAILED tests/test_stalled.py::test_a_run_killed_before_its_first_record_is_stalled_everywhere
    FAILED tests/test_stalled.py::test_reading_a_run_with_no_record_writes_nothing
    12 failed, 31 passed in 5.18s

### Call 32

Command:
    python3 - <<'E'
    p='scripts/sdlc.py'
    s=open(p,encoding='utf-8').read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a)
        s=s.replace(a,b)
    r('''    fields `stalled_of()` reads, `owed` (`run_records.owed()`, only for a factory run at
        `build`), `live` (`busy_held()`, tried only when the record says the step is the
        supervisor's) and `autopilot_held` (autopilot's run lock, tried once a reading, when the first
        change autopilot opened is met)."""
    ''','''    fields `stalled_of()` reads, `owed` (`run_records.owed()`, only for a factory run at
        `build`), `live` (`busy_held()`, tried only when the record says the step is the
        supervisor's, or there is none) and `autopilot_held` (autopilot's run lock, tried once a
        reading, when the first change autopilot opened is met). With no owed record that reads (524),
        a run killed before its first, also `last_step`, the step its `runs/step.md` names, and
        `halted`, whether it recorded a stop or a park."""
    ''')
    r('''        out = {"owed": None, "live": None, "autopilot_held": False}
            if reading''','''        out = {"owed": None, "live": None, "autopilot_held": False,
                   "last_step": None, "halted": False}  # fmt: skip
            if reading''')
    r('''        out["owed"] = run_records.owed(folder)
            if not out["owed"] or out["owed"]["owed"] != "supervisor":
                return out
    ''','''        out["owed"] = run_records.owed(folder)
            if out["owed"] is None:
                out["halted"] = any(
                    (folder / name).exists() for name in (run_records.STOPPED, run_records.PARKED)
                )
                with suppress(OSError):
                    text = (folder / run_records.STEP).read_text(encoding="utf-8", errors="replace")
                    out["last_step"] = run_records.read_step(text)
            elif out["owed"]["owed"] != "supervisor":
                return out
    ''')
    r('''    (R10); else None. It reads nothing itself, the clock included."""
        owed = rec.get("owed")
        if rec.get("stage") != "build" or rec.get("mode") != "factory" or not owed:
            return None
        if owed.get("owed") != "supervisor" or rec.get("live") is not False:
            return None
    ''','''    (R10); else None. With no owed record (524), a run killed before its first: the step its
        `last_step` names, else `build`, since it was last touched (`touched_ago`, never unknown), and
        never one that recorded a stop or a park (`halted`). It reads nothing itself, the clock
        included."""
        owed = rec.get("owed")
        if rec.get("stage") != "build" or rec.get("mode") != "factory":
            return None
        if owed and owed.get("owed") != "supervisor" or rec.get("live") is not False:
            return None
    ''')
    r('''    fmt = "%Y-%m-%dT%H:%M:%SZ"
        try:
            idle = datetime.strptime(rec["now"], fmt) - datetime.strptime(owed["at"], fmt)
        except (KeyError, TypeError, ValueError):
    ''','''    fmt = "%Y-%m-%dT%H:%M:%SZ"
        try:
            now = datetime.strptime(rec["now"], fmt)
            if not owed:
                if rec.get("halted"):
                    return None
                step = rec.get("last_step") or {}
                at = (now - timedelta(seconds=rec["touched_ago"])).strftime(fmt)
                owed = {"next": step.get("step") or "build", "round": step.get("round"), "at": at}
            idle = now - datetime.strptime(owed["at"], fmt)
        except (KeyError, TypeError, ValueError):
    ''')
    r('''def _stalled_changes(root: Path, home: Path, a: dict) -> list[dict]:
        """Each open change in `analyze()`'s order, its `change`, `stage` and `stalled` (435 R11), read
        as the text `status` reads it: no other field of its reading."""
        stall = _stall_reading(home)
        now = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    ''','''def _stalled_changes(root: Path, home: Path, a: dict, trunk: str | None) -> list[dict]:
        """Each open change in `analyze()`'s order, its `change`, `stage` and `stalled` (435 R11), read
        as the text `status` reads it: no other field of its reading. When it was last touched is read
        only for a run with nothing on it and no owed record (524), the one case that turns on it."""
        stall = _stall_reading(home)
        clock = datetime.now(UTC)
        now = clock.strftime("%Y-%m-%dT%H:%M:%SZ")
    ''')
    r('''        reading |= stall(folder, reading)
            out.append({"change"''','''        reading |= stall(folder, reading)
            if reading["owed"] is None and reading["live"] is False:
                touched = last_touched(root, rec, trunk)
                reading["touched_ago"] = None if touched is None else clock.timestamp() - touched
            out.append({"change"''')
    r('_stalled_changes(root, home, a),','_stalled_changes(root, home, a, cfg["git"]["base"]),')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    grep -n "^from datetime\|^from contextlib" scripts/sdlc.py
    uv run --group dev pytest -q tests/test_stalled.py tests/test_factory_sweep.py tests/test_stage_lifecycle.py 2>&1 | tail -18
Exit: 0
Output:
    69:from contextlib import contextmanager, nullcontext, suppress
    70:from datetime import UTC, date, datetime
    =========================== short test summary info ============================
    FAILED tests/test_stalled.py::test_stalled_of_needs_an_owed_record - NameErro...
    FAILED tests/test_stalled.py::test_status_json_has_stalled - NameError: name ...
    FAILED tests/test_stalled.py::test_stalled_of_reads_a_run_with_no_owed_record
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[inside the minutes-over0]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[its lock held-over1]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[liveness unknown-over2]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[the last touch unknown-over3]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[a stop or a park recorded-over4]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[autopilot's, its loop running-over5]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[past build-over6]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[built by hand-over7]
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[no clock-over8]
    FAILED tests/test_stalled.py::test_a_run_killed_before_its_first_record_is_stalled_everywhere
    FAILED tests/test_stalled.py::test_a_run_with_no_record_that_moves_is_stalled_nowhere[touched just now]
    FAILED tests/test_stalled.py::test_reading_a_run_with_no_record_writes_nothing
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[build]
    16 failed, 100 passed in 52.62s

### Call 33

Command:
    python3 - <<'E'
    import re
    def ed(p,prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    ed('scripts/sdlc.py',[('from datetime import UTC, date, datetime\n','from datetime import UTC, date, datetime, timedelta\n')])
    ed('tests/test_stalled.py',[('''def test_stalled_of_needs_an_owed_record() -> None:
    ''','''def test_stalled_of_needs_an_owed_record_or_a_last_touch() -> None:
    ''')])
    E
    uv run --group dev pytest -q tests/test_stalled.py tests/test_factory_sweep.py tests/test_stage_lifecycle.py 2>&1 | tail -18; grep -n "timedelta" scripts/sdlc.py | head; grep -n "_stalled_changes\|run_step_reading" -r tests | head
Exit: 0
Output:
            """R17: each reader, asked of a change in `state`, says its cell."""

            def answer(ask: Callable):
                root = lifecycles.copy_repo(made[1], tmp_path / str(len(list(tmp_path.iterdir()))))
                _put(root, state)
                return ask(root, state, capsys)

            wrong = lifecycles.wrong_cells(READERS, state, answer)
    >       assert not wrong, "\n".join(wrong)
    E       AssertionError: board._entry in build says ('building', 'stalled'), its cell ('building', 'building')
    E       assert not ["board._entry in build says ('building', 'stalled'), its cell ('building', 'building')"]

    tests/test_stage_lifecycle.py:783: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_stalled.py::test_reading_a_run_with_no_record_writes_nothing
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[build]
    2 failed, 114 passed in 50.99s
    70:from datetime import UTC, date, datetime, timedelta
    7962:            at = (now - timedelta(seconds=rec["touched_ago"])).strftime(fmt)
    tests/test_stage_lifecycle.py:832:    "sdlc._stalled_changes": "puts it in `status --json` beside `stalled_of()`'s answer",

### Call 34

Command:
    uv run --group dev pytest -q tests/test_stalled.py -k writes_nothing 2>&1 | grep "^E" | cut -c1-600 | head; sed -n 455,540p tests/test_stage_lifecycle.py; grep -n "^AT\b\|^NOW\b" tests/test_stage_lifecycle.py
Exit: 0
Output:
        return rec | more


    def _run(root: Path) -> Path:
        """008's folder with a factory run's records: a review round's reading, a landing's under way,
        the approver's call, a drafted spec and what the run cost."""
        folder = _tree(root) / WORK
        records = {
            "decision.md": "DECISION: READY\n", "runs/step.md": "STEP: review\nROUND: 1\n",
            "runs/land-step.md": "STEP: gate\n", "runs/spec-draft.md": "Drafted.\n",
            "runs/costs.jsonl": json.dumps({"role": "approver", "started": AT, "ended": AT}) + "\n",
        }  # fmt: skip
        for name, text in records.items():
            (folder / name).parent.mkdir(exist_ok=True)
            (folder / name).write_text(text, encoding="utf-8")
        return folder


    509:NOW = 1_800_000_000.0
    510:AT = "2026-12-22T08:00:00Z"

### Call 35

Command:
    python3 - <<'E'
    def ed(p,prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    ed('tests/test_stage_lifecycle.py',[('''        "decision.md": "DECISION: READY\\n", "runs/step.md": "STEP: review\\nROUND: 1\\n",
    ''','''        "decision.md": "DECISION: READY\\n", "runs/step.md": "STEP: review\\nROUND: 1\\n",
            "runs/owed.md": f"NEXT: review\\nOWED: wait\\nBY: verdicts\\nAT: {AT}\\n",
    ''')])
    ed('scripts/sdlc.py',[('''    the tree's), untracked files one by one. Read raw: `_git` strips the leading space a status
        line starts with."""
        made = subprocess.run(
            ["git", "-C", str(tree), "status",''','''    the tree's), untracked files one by one. Read raw: `_git` strips the leading space a status
        line starts with. Read-only: with no optional lock, git never rewrites the index it read."""
        made = subprocess.run(
            ["git", "--no-optional-locks", "-C", str(tree), "status",''')])
    E
    sed -n 6740,6760p scripts/sdlc.py
    uv run --group dev pytest -q tests/test_stalled.py tests/test_stage_lifecycle.py tests/test_git_reads.py tests/test_spawn_git.py tests/test_git_harness.py 2>&1 | tail -12; grep -rn "\"status\", \"--porcelain" scripts tests/conftest.py | head
Exit: 0
Output:
    def _status_entries(tree: Path) -> list[tuple[str, str]]:
        """Each path `git status` lists in `tree` with its two status letters (`XY`: the index's, then
        the tree's), untracked files one by one. Read raw: `_git` strips the leading space a status
        line starts with. Read-only: with no optional lock, git never rewrites the index it read."""
        made = subprocess.run(
            ["git", "--no-optional-locks", "-C", str(tree), "status", "--porcelain", "-z", "--untracked-files=all"],
            capture_output=True,
            encoding="utf-8",
            env=git_env(),
        )
    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    .........                                                                [100%]
    153 passed in 45.84s
    scripts/closing.py:1403:    if sdlc._git(tree, "status", "--porcelain") not in ("", None):
    scripts/closing.py:1411:    if sdlc._git(main, "status", "--porcelain", "--untracked-files=no") not in ("", None):
    scripts/sdlc.py:3880:    return set((_git(checkout, "status", "--porcelain") or "").splitlines())
    scripts/sdlc.py:6756:        ["git", "--no-optional-locks", "-C", str(tree), "status", "--porcelain", "-z", "--untracked-files=all"],
    scripts/sdlc.py:7242:            ["git", "-C", str(tree), "status", "--porcelain", "-z"],
    scripts/sdlc.py:9212:    if _git(home, "status", "--porcelain", "--untracked-files=no") not in ("", None):

### Call 36

Command:
    uv run --group dev ruff format -q scripts tests && python3 - <<'E'
    def ed(p,prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    ed('tests/test_train_lifecycle.py',[
    ('''TRAIN, MEMBER = records''','''TRAIN, MEMBER = records'''),
    ('''# ---------------------------------------------------------------- when a train may begin (R10)
    ''','''# A train state as `status` may meet it: good, and garbled in each way a reader can meet.
    TRAIN_TEXTS = [
        json.dumps({"order": ["002-bb", "001-aa", "003-cc"], "changes": {
            "001-aa": {}, "002-bb": {"landed": "0" * 40}, "003-cc": {"ejected": "its gate is red"}}}),
        '{"order": ["002-bb", "001-aa"], "changes": {"002-bb": {}}}',
        '{"order": [], "changes": {}, "base": "main"}',
        '{"order": ["002-bb"], "changes": {}', '{"order": "002-bb", "changes": {}}',
        '{"order": ["002-bb"], "changes": []}', '{"order": ["002-bb"]}', '{"changes": {}}',
        '["002-bb"]', "null", "", "not json",
    ]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("text", TRAIN_TEXTS)
    def test_train_members_reads_as_read_train(tmp_path, monkeypatch, text) -> None:
        """524 R7: `train_members()` accepts exactly the texts `read_train()` accepts, and gives each
        change of its order the state `member_state()` gives it."""
        path = tmp_path / records.TRAIN_STATE
        path.write_text(text, encoding="utf-8", newline="\\n")
        monkeypatch.setattr(factory.train, "train_path", lambda root: path)
        theirs = factory.read_train(tmp_path)
        assert records.train_members(text) == (None if theirs is None else [
            {"change": n, "state": records.member_state(theirs, n)} for n in theirs["order"]
        ])  # fmt: skip


    @pytest.mark.portable
    def test_train_members_never_raises_on_a_garbled_entry() -> None:
        """524 R7: a text `read_train()` accepts whose order holds no name, or whose entry is no table:
        the reading passes over the first and gives the second no state, where status would stop."""
        text = '{"order": [1, {}, "002-bb", "001-aa"], "changes": {"002-bb": 1, "001-aa": {}}}'
        assert records.train_members(text) == [
            {"change": "002-bb", "state": None}, {"change": "001-aa", "state": "live"}
        ]  # fmt: skip


    # ---------------------------------------------------------------- when a train may begin (R10)
    '''),
    ('''        {None: None, "live": "live", "landed": "landed", "ejected": "ejected"}),
        "train.train_live"''','''        {None: None, "live": "live", "landed": "landed", "ejected": "ejected"}),
        "run_records.train_members": (
            lambda root, run: _state_of(records.train_members(_text(root))),
            {None: None, "live": "live", "landed": "landed", "ejected": "ejected"}),
        "sdlc.train_of": (
            lambda root, run: _state_of(sdlc.train_of(root)["changes"]),
            {None: None, "live": "live", "landed": "landed", "ejected": "ejected"}),
        "sdlc._train_lines": (
            lambda root, run: _said_of(root),
            {None: None, "live": "no step recorded", "landed": "landed", "ejected": "put back"}),
        "train.train_live"'''),
    ('''def _idles(root: Path, run) -> bool:''','''def _state_of(members: list[dict]) -> str | None:
        """008's state in a reading of the train's changes; None when the reading leaves it out."""
        return next((m["state"] for m in members if m["change"] == NAME), None)


    def _said_of(root: Path) -> str | None:
        """What `status`'s Train section says of 008, whose landing has recorded no step."""
        lines = sdlc._train_lines(sdlc.train_of(root))
        return next((ln.split(NAME)[1].strip() for ln in lines if f"  {NAME}  " in ln), None)


    def _idles(root: Path, run) -> bool:'''),
    ('''    "sdlc._train_order": (lambda root, run: bool(sdlc._train_order(root)), TREE_STATES),
    ''','''    "sdlc._train_order": (lambda root, run: bool(sdlc._train_order(root)), TREE_STATES),
        "run_records.train_members": (
            lambda root, run: records.train_members(_text(root)) is not None, TREE_STATES),
        "sdlc.train_of": (lambda root, run: (sdlc.train_of(root) or {}).get("running"), {
            None: None, "under way": False, "running": True,
        }),
        "sdlc._train_lines": (lambda root, run: _loop_said(root), {
            None: None, "under way": "no loop runs it: /sdlc-factory:land 007",
            "running": "its loop is running",
        }),
    '''),
    ('''def _deploy_named(root: Path) -> bool:''','''def _loop_said(root: Path) -> str | None:
        """The Train section's last line, which says whether a loop runs it; None with no section."""
        found = sdlc.train_of(root)
        return sdlc._train_lines(found)[-1].strip() if found else None


    def _deploy_named(root: Path) -> bool:'''),
    ('''    "sdlc.cli_status": "puts `_loop_reading()`'s answer on each change, for `needs_of()`",
    ''','''    "sdlc.cli_status": "puts `_loop_reading()`'s answer on each change, for `needs_of()`, and "
        "`train_of()`'s in what it shows",
        "sdlc.print_status": "prints `_train_lines()`",
    '''),
    ('''    "_mark_loops",
    }  # fmt: skip''','''    "_mark_loops", "train_members", "train_of", "_train_lines",
    }  # fmt: skip'''),
    ])
    E
    cat >> tests/test_status.py <<'E'


    TRAIN = [
        ("001-aa", {"landed": "0" * 40}, None, "landed"),
        ("002-bb", {"ejected": "its gate is red"}, "STEP: eject\nAFTER: gate\n", "put back"),
        ("008-reopen-drafts", {}, "STEP: gate\nTRAIN: 3 of 6\n", "at gate"),
        ("004-dd", {}, "STEP: wait\nWAITS: stack on 008-reopen-drafts\n",
         "at wait: stack on 008-reopen-drafts"),
        ("005-ee", {}, "STEP: stop\nAFTER: review\n", "stopped at review"),
        ("006-ff", {}, None, "no step recorded"),
    ]  # fmt: skip


    def _train(root: Path, rows=TRAIN) -> Path:
        """A train of `rows` under way: each change not landed on a branch of its own in a worktree,
        its landing's last step recorded there."""
        entries = {}
        for name, entry, step, _ in rows:
            entries[name] = entry
            if "landed" in entry:
                continue
            tree = root / ".claude" / "worktrees" / name
            _git(root, "worktree", "add", "-q", "-b", name, str(tree))
            folder = tree / ".sdlc" / "work" / name
            (folder / "runs").mkdir(parents=True, exist_ok=True)
            ident, _, slug = name.partition("-")
            text = INTENT.format(id=ident, slug=slug).replace("stage: build", "stage: test")
            (folder / "intent.md").write_text(text, encoding="utf-8", newline="\n")
            if step:
                (folder / "runs" / "land-step.md").write_text(step, encoding="utf-8", newline="\n")
        state = root / ".git" / sdlc.run_records.TRAIN_STATE
        order = [name for name, *_ in rows]
        state.write_text(json.dumps({"order": order, "changes": entries}), encoding="utf-8")
        return state


    def _runs_a_loop(root: Path) -> int:
        """The train's run lock, held as its loop holds it, until the descriptor is closed."""
        lock = root / ".git" / sdlc.run_records.TRAIN_RUN_LOCK
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        assert sdlc._try_lock(fd)
        return fd


    def test_status_prints_the_train_and_json_carries_it(tmp_path, capsys, monkeypatch) -> None:
        """524 R5, R6: with a train under way, `■ Train: <n>` comes after the board's states and lists
        each change in the train's order, landed, put back or at its landing step with what it waits
        on, then whether a loop runs it, with the command that takes it for the first live change;
        `--json`'s `train` holds the same."""
        root = _repo(tmp_path)
        _train(root)
        out = _status(root, capsys, monkeypatch)
        section = _section(out, "Train")
        assert section[0] == f"■ Train: {len(TRAIN)}", section
        said = [ln.split(maxsplit=2)[1:] for ln in section[1 : 1 + len(TRAIN)]]
        assert said == [[name, words] for name, _, _, words in TRAIN], section
        assert section[1 + len(TRAIN)].strip() == "no loop runs it: /sdlc-factory:land 008", section
        assert out.index("■ Landing") < out.index("■ Train") < out.index("■ Problems")
        train = json.loads(_status(root, capsys, monkeypatch, "--json"))["train"]
        assert sdlc._train_lines(train) == section[1 : 2 + len(TRAIN)], "the text says what it holds"
        assert [(c["change"], c["state"]) for c in train["changes"]] == [
            (name, "landed" if "landed" in e else "ejected" if "ejected" in e else "live")
            for name, e, *_ in TRAIN
        ]
        assert (train["running"], train["command"]) == (False, "/sdlc-factory:land 008")
        fd = _runs_a_loop(root)
        try:
            out = _status(root, capsys, monkeypatch)
            train = json.loads(_status(root, capsys, monkeypatch, "--json"))["train"]
        finally:
            os.close(fd)
        assert _section(out, "Train")[1 + len(TRAIN)].strip() == "its loop is running"
        assert (train["running"], train["command"]) == (True, None)


    def test_status_leaves_the_train_out_with_none(tmp_path, capsys, monkeypatch) -> None:
        """524 R5, R6: no state file, or one that won't read, bytes that are no text among them: no
        section, and `train` is null. One with nothing left to land names no command."""
        root = _repo(tmp_path)
        state = root / ".git" / sdlc.run_records.TRAIN_STATE
        for text in (None, b"not json", b'{"order": ["008-reopen-drafts"]}', b"\xff\xfe"):
            if text is not None:
                state.write_bytes(text)
            assert "■ Train" not in _status(root, capsys, monkeypatch), text
            assert json.loads(_status(root, capsys, monkeypatch, "--json"))["train"] is None, text
        _train(root, TRAIN[:2])
        section = _section(_status(root, capsys, monkeypatch), "Train")
        assert section[3].strip() == "no loop runs it, and nothing in it is left to land", section


    def test_reading_the_train_writes_nothing(tmp_path, capsys, monkeypatch) -> None:
        """524 R8: reading a train, its run lock absent, changes no file in the checkout, its worktrees
        or the git common dir, makes no lock, and starts no `factory.py`."""
        root = _repo(tmp_path)
        _train(root)
        _git(root, "status", "--porcelain")

        def files() -> dict:
            found = (p for p in root.rglob("*") if p.is_file())
            return {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in found}

        started, real = [], subprocess.Popen.__init__

        def noting(self, args, *rest, **kwargs):
            started.append(args if isinstance(args, str) else " ".join(map(str, args)))
            real(self, args, *rest, **kwargs)

        before = files()
        monkeypatch.setattr(subprocess.Popen, "__init__", noting)
        assert "■ Train" in _status(root, capsys, monkeypatch)
        assert json.loads(_status(root, capsys, monkeypatch, "--json"))["train"]
        after = files()
        changed = [p for p in before.keys() | after.keys() if before.get(p) != after.get(p)]
        assert not changed and not (root / ".git" / sdlc.run_records.TRAIN_RUN_LOCK).exists(), changed
        assert started and not [c for c in started if "factory.py" in c], started
    E
    uv run --group dev pytest -q tests/test_status.py -k "train" 2>&1 | tail -8;uv run --group dev pytest -q tests/test_train_lifecycle.py -k "members or reader" 2>&1 | tail -30 | cut -c1-200
Exit: 0
Output:
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[{"order": ["002-bb"], "changes": {}]
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[{"order": "002-bb", "changes": {}}]
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[{"order": ["002-bb"], "changes": []}]
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[{"order": ["002-bb"]}]
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[{"changes": {}}]
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[["002-bb"]]
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[null]
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[]
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[not json]
    FAILED tests/test_train_lifecycle.py::test_train_members_never_raises_on_a_garbled_entry
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[None]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[live]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[landed]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[ejected]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[None]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[under way]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[running]
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out
    21 failed, 2 passed, 17 deselected in 2.88s
    [This command modified 2 files you've previously read: tests/test_train_lifecycle.py, scripts/sdlc.py. Call Read before editing.]

### Call 37

Command:
    python3 - <<'E'
    def ed(p,prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    ed('scripts/run_records.py',[
    ('''# The train under way, in the git common dir, which `train.py` writes: core reads only whether
    # its `order` names a change, for a landed change's deploy's way on (463).
    ''','''# The train under way, in the git common dir, which `train.py` writes: core reads whether its
    # `order` names a change, for a landed change's deploy's way on (463), and each change's state in
    # it, for `status`'s Train section (524), and nothing else.
    '''),
    ('''def train_order(text: str) -> list | None:
    ''','''def _train_table(text: str) -> dict | None:
        """The train state's `text` parsed, exactly when `factory.py`'s `read_train()` would accept it:
        a dict with a list `order` and a dict `changes`; else None."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        ok = isinstance(data, dict) and isinstance(data.get("order"), list)
        return data if ok and isinstance(data.get("changes"), dict) else None


    def train_order(text: str) -> list | None:
    '''),
    ('''    accept it (a dict with a list `order` and a dict `changes`), else None (463 R10). Opens no
        file: the caller reads `TRAIN_STATE`."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
        ok = isinstance(data, dict) and isinstance(data.get("order"), list)
        return data["order"] if ok and isinstance(data.get("changes"), dict) else None
    ''','''    accept it (`_train_table()`), else None (463 R10). Opens no file: the caller reads
        `TRAIN_STATE`."""
        train = _train_table(text)
        return train["order"] if train is not None else None


    def train_members(text: str) -> list[dict] | None:
        """Each change of the train state's `text`, in its order: its name (`change`) and its `state`,
        as `member_state()` gives it, None for one with no entry that reads; None for a text
        `factory.py`'s `read_train()` wouldn't accept (524). An item of the order that is no name is
        passed over, so a garbled state never raises. Opens no file, as `train_order()`."""
        train = _train_table(text)
        if train is None:
            return None
        entries = {k: v for k, v in train["changes"].items() if isinstance(v, dict)}
        names = [n for n in train["order"] if isinstance(n, str)]
        return [{"change": n, "state": member_state({"changes": entries}, n)} for n in names]
    '''),
    ])
    ed('scripts/sdlc.py',[
    ('''def _train_order(home: Path) -> list | None:
        """The factory's train under way, its `order`, read from `run_records.TRAIN_STATE` in the
        git common dir as `read_train()` reads it, or None with none or one that won't read. Read
        only: core never writes the train state nor acts on it (463 R8)."""
        common = git_common_dir(home)
        try:
            text = (common / run_records.TRAIN_STATE).read_text(encoding="utf-8") if common else ""
        except OSError:
            return None
        return run_records.train_order(text)
    ''','''def _train_text(home: Path) -> str:
        """The factory's train state as written, `run_records.TRAIN_STATE` in the git common dir; ""
        with none, or one that is no text. Read only: core never writes it nor acts on it (463 R8)."""
        common = git_common_dir(home)
        try:
            return (common / run_records.TRAIN_STATE).read_text(encoding="utf-8") if common else ""
        except (OSError, UnicodeDecodeError):
            return ""


    def _train_order(home: Path) -> list | None:
        """The factory's train under way, its `order`, as `read_train()` reads it, or None with none
        or one that won't read."""
        return run_records.train_order(_train_text(home))


    def train_of(home: Path) -> dict | None:
        """The factory's train under way as `status` shows it (524), None with none or one that won't
        read: `changes`, in the train's order, each `change` and `state` (`train_members()`, one the
        state names no entry for left out) and a live one's `step`, the step it stopped `after` and
        what it `waits` on, from its own `runs/land-step.md` in its checkout, each None when nothing
        says; whether a loop is `running` it (`train_run_held()`, tried only with a train); and with
        none, the `command` that takes it on, for its first live change. It writes nothing."""
        members = run_records.train_members(_train_text(home))
        if members is None:
            return None
        trees = {branch: tree for tree, branch in _change_trees(home)}
        changes = []
        for member in members:
            name, step = member["change"], None
            if member["state"] is None:
                continue
            if member["state"] == "live" and name in trees:
                path = work_dir(trees[name]) / name / run_records.LAND_STEP
                with suppress(OSError):
                    step = run_records.read_land_step(
                        path.read_text(encoding="utf-8", errors="replace")
                    )
            said = {key: (step or {}).get(key) for key in ("step", "after", "waits")}
            changes.append({**member, **said})
        running = train_run_held(home)
        first = next((c["change"] for c in changes if c["state"] == "live"), None)
        command = f"/sdlc-factory:land {first.split('-')[0]}" if first and not running else None
        return {"changes": changes, "running": running, "command": command}


    def _train_lines(train: dict) -> list[str]:
        """`status`'s Train section under its heading, from `train_of()`'s reading: a line for each
        change, then whether a loop runs it and, with none, the command that does."""
        lines = []
        for i, c in enumerate(train["changes"], 1):
            if c["state"] != "live":
                said = {"landed": "landed", "ejected": "put back"}[c["state"]]
            elif not c["step"]:
                said = "no step recorded"
            elif c["step"] in run_records.LAND_STOPS:
                said = f"stopped at {c['after'] or 'a step'}"
            else:
                said = f"at {c['step']}" + (f": {c['waits']}" if c["waits"] else "")
            lines.append(f"    {i}. {c['change']}  {said}")
        if train["running"]:
            return [*lines, "    its loop is running"]
        if not train["command"]:
            return [*lines, "    no loop runs it, and nothing in it is left to land"]
        return [*lines, f"    no loop runs it: {train['command']}"]
    '''),
    ('''    # The steps waiting for the machine's slots (309 R15''','''    # The factory's train under way (524): left out with none, which is most of the time.
        if train := a.get("train"):
            print(f"\\n■ Train: {len(train['changes'])}")
            for line in _train_lines(train):
                print(line)

        # The steps waiting for the machine's slots (309 R15'''),
    ('''    a["factory"] = factory_enabled(home)[0]
    ''','''    a["factory"] = factory_enabled(home)[0]
        a["train"] = train_of(home)
    '''),
    ('''"deploys": deploys_of(home)}))  # fmt: skip''','''"train": train_of(home), "deploys": deploys_of(home)}))  # fmt: skip'''),
    ('''        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
    ''','''        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
            # train under way as the text shows it, or null (524).
    '''),
    ])
    E
    uv run --group dev ruff format -q scripts tests;uv run --group dev ruff check scripts tests
    uv run --group dev pytest -q tests/test_status.py tests/test_train_lifecycle.py tests/test_board.py -k "train or status" 2>&1 | tail -30 | cut -c1-300
Exit: 0
Output:
    state = 'ejected'

        @pytest.mark.parametrize("state", lifecycles.states(MEMBER))
        def test_every_reader_of_a_changes_state_says_what_its_cell_does(
            tmp_path, capsys, stood, state
        ) -> None:
            """R9: each reader, asked of a change in `state` in a train under way, says its cell."""
            answer = _asking(stood, tmp_path, capsys, state, lambda root: _stands(root, state))
            wrong = lifecycles.wrong_cells(MEMBER_READERS, state, answer)
    >       assert not wrong, wrong
    E       AssertionError: ["sdlc._train_lines in ejected says None, its cell 'put back'"]
    E       assert not ["sdlc._train_lines in ejected says None, its cell 'put back'"]

    tests/test_train_lifecycle.py:785: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[live]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[landed]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[ejected]
    3 failed, 90 passed, 677 deselected in 40.93s
    [This command modified 2 files you've previously read: scripts/sdlc.py, scripts/run_records.py. Call Read before editing.]

### Call 38

Command:
    python3 - <<'E'
    p='tests/test_train_lifecycle.py'
    s=open(p,encoding='utf-8').read()
    a='if f"  {NAME}  " in ln'
    assert s.count(a)==1; s=s.replace(a,'if f" {NAME}  " in ln')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    uv run --group dev pytest -q tests/test_status.py tests/test_train_lifecycle.py tests/test_stalled.py tests/test_modules.py tests/test_comment_health.py tests/test_windows.py tests/test_registry.py 2>&1 | tail -15 | cut -c1-300; git diff scripts/sdlc.py | grep "^[-+]" | sed -n 1,60p
Exit: 0
Output:
    +
    +
    +def train_of(home: Path) -> dict | None:
    +    """The factory's train under way as `status` shows it (524), None with none or one that won't
    +    read: `changes`, in the train's order, each `change` and `state` (`train_members()`, one the
    +    state names no entry for left out) and a live one's `step`, the step it stopped `after` and
    +    what it `waits` on, from its own `runs/land-step.md` in its checkout, each None when nothing
    +    says; whether a loop is `running` it (`train_run_held()`, tried only with a train); and with
    +    none, the `command` that takes it on, for its first live change. It writes nothing."""
    +    members = run_records.train_members(_train_text(home))
    +    if members is None:
    -    return run_records.train_order(text)
    +    trees = {branch: tree for tree, branch in _change_trees(home)}
    +    changes = []
    +    for member in members:
    +        name, step = member["change"], None
    +        if member["state"] is None:
    +            continue
    +        if member["state"] == "live" and name in trees:
    +            path = work_dir(trees[name]) / name / run_records.LAND_STEP

### Call 39

Command:
    grep -n 'if a.get("factory"):\|reading\["live"\] is False\|"landed": "landed", "ejected"\|if rec.get("halted")\|"train": train_of(home)\|running = train_run_held(home)$\|out\["owed"\] = run_records.owed(folder)' scripts/sdlc.py; grep -n 'for n in train\["order"\]' scripts/run_records.py
Exit: 0
Output:
    4457:        out["owed"] = run_records.owed(folder)
    4999:    running = train_run_held(home)
    5011:            said = {"landed": "landed", "ejected": "put back"}[c["state"]]
    8023:            if rec.get("halted"):
    14200:    if a.get("factory"):
    14479:        if reading["owed"] is None and reading["live"] is False:
    14523:                          "train": train_of(home), "deploys": deploys_of(home)}))  # fmt: skip
    773:    names = [n for n in train["order"] if isinstance(n, str)]

### Call 40

Command:
    cp scripts/sdlc.py /tmp/524-sdlc.before && cp scripts/run_records.py /tmp/524-rr.before; sed -n 4999p scripts/sdlc.py; sed -n 14198,14202p scripts/sdlc.py
Exit: 0
Output:
        running = train_run_held(home)
        # What the status skill reads its side file for (524): said only when it is enabled, so a host
        # without the factory is told nothing of it.
        if a.get("factory"):
            print("■ Factory: enabled")

### Call 41

Command:
    uv run --group dev pytest -q tests/test_status.py tests/test_stalled.py tests/test_train_lifecycle.py -k "plugin or everywhere or prints_the_train or members_reads" 2>&1 | grep "^E  \|^FAILED\|passed\|failed" | cut -c1-230
Exit: 0
Output:
    E       assert [['001-aa', '...', 'at gate']] == [['001-aa', '...ep recorded']]
    E
    E         At index 0 diff: ['001-aa', 'put back'] != ['001-aa', 'landed']
    E         Use -v to get more diff
    E       TypeError: 'NoneType' object is not subscriptable
    E       AssertionError: assert [{'change': '...': 'ejected'}] == [{'change': '...': 'ejected'}]
    E
    E         At index 0 diff: {'change': '001-aa', 'state': 'live'} != {'change': '002-bb', 'state': 'landed'}
    E         Use -v to get more diff
    E       AssertionError: assert [{'change': '...ate': 'live'}] == [{'change': '...state': None}]
    E
    E         At index 0 diff: {'change': '001-aa', 'state': None} != {'change': '002-bb', 'state': 'live'}
    E         Use -v to get more diff
    FAILED tests/test_status.py::test_status_says_the_plugin_is_enabled_right_after_its_first_line
    FAILED tests/test_status.py::test_status_without_the_plugin_never_names_it - ...
    FAILED tests/test_status.py::test_status_prints_the_train_and_json_carries_it
    FAILED tests/test_stalled.py::test_a_run_killed_before_its_first_record_is_stalled_everywhere
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[{"order": ["002-bb", "001-aa", "003-cc"], "changes": {"001-aa": {}, "002-bb": {"landed": "0000000000000000000000000000000000000000"}, "003-cc": {"ejected
    FAILED tests/test_train_lifecycle.py::test_train_members_reads_as_read_train[{"order": ["002-bb", "001-aa"], "changes": {"002-bb": {}}}]
    6 failed, 10 passed, 83 deselected in 3.09s

### Call 42

Command:
    python3 - <<'E'
    p='tests/test_stalled.py'
    s=open(p,encoding='utf-8').read()
    a='''    assert (stalled["step"], stalled["round"]) == ("gate", 1), stalled
        assert card["column"]'''
    assert s.count(a)==1
    s=s.replace(a,'''    assert stalled is not None, "`--json` disagrees with the text"
        assert (stalled["step"], stalled["round"]) == ("gate", 1), stalled
        assert card["column"]''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    uv run --group dev pytest -q tests/test_stalled.py -k "everywhere" 2>&1 | grep "^E  \|^FAILED\|passed\|failed" | cut -c1-230
Exit: 0
Output:
    E       AssertionError: `--json` disagrees with the text
    E       assert None is not None
    FAILED tests/test_stalled.py::test_a_run_killed_before_its_first_record_is_stalled_everywhere
    1 failed, 42 deselected in 0.75s

### Call 43

Command:
    cmp scripts/sdlc.py /tmp/524-sdlc.before && cmp scripts/run_records.py /tmp/524-rr.before && echo restored
Exit: 0
Output:
    restored

### Call 44

Command:
    uv run --group dev pytest -q tests/test_status.py tests/test_stalled.py -k "prints_the_train or halted or leaves_a_run or moves_is or writes_nothing or the_train" 2>&1 | grep "^E  \|^FAILED\|passed\|failed" | cut -c1-230; grep -n "no-optional-locks" -B2 -A6 /tmp/524-sdlc.before
Exit: 0
Output:
    E        +    and   {'id': '008', 'stage': 'build', 'mode': 'factory', 'now': '2020-01-01T12:00:00Z', ...} = _bare(**{'halted': True})
    E       AssertionError: ('a stop', {'step': 'gate', 'round': 1, 'since': '2026-12-22T08:33:45Z', 'by': None, ...})
    E       assert ({'step': 'gate', 'round': 1, 'since': '2026-12-22T08:33:45Z', 'by': None, ...} is None)
    E       AssertionError: ('a park', {'step': 'gate', 'round': 1, 'since': '2026-12-22T08:33:46Z', 'by': None, ...})
    E       assert ({'step': 'gate', 'round': 1, 'since': '2026-12-22T08:33:46Z', 'by': None, ...} is None)
    FAILED tests/test_status.py::test_status_prints_the_train_and_json_carries_it
    FAILED tests/test_status.py::test_reading_the_train_writes_nothing - Assertio...
    FAILED tests/test_stalled.py::test_stalled_of_leaves_a_run_with_no_owed_record[a stop or a park recorded-over4]
    FAILED tests/test_stalled.py::test_a_run_with_no_record_that_moves_is_stalled_nowhere[a stop]
    FAILED tests/test_stalled.py::test_a_run_with_no_record_that_moves_is_stalled_nowhere[a park]
    5 failed, 13 passed, 41 deselected in 4.51s
    6811-        [
    6812-            "git",
    6813:            "--no-optional-locks",
    6814-            "-C",
    6815-            str(tree),
    6816-            "status",
    6817-            "--porcelain",
    6818-            "-z",
    6819-            "--untracked-files=all",

### Call 45

Command:
    uv run --group dev pytest -q tests/test_status.py -k "prints_the_train" 2>&1 | grep "^E  \|^FAILED\|passed\|failed" | cut -c1-230
Exit: 0
Output:
    E       AssertionError: the text says what it holds
    E       assert ['    no loop...left to land'] == ['    1. 001-...ecorded', ...]
    E
    E         At index 0 diff: '    no loop runs it, and nothing in it is left to land' != '    1. 001-aa  landed'
    E         Right contains 6 more items, first extra item: '    2. 002-bb  put back'
    E         Use -v to get more diff
    FAILED tests/test_status.py::test_status_prints_the_train_and_json_carries_it
    1 failed, 15 deselected in 0.68s

### Call 46

Command:
    cmp scripts/sdlc.py /tmp/524-sdlc.before && cmp scripts/run_records.py /tmp/524-rr.before && echo restored && uv run --group dev pytest -q tests/test_status.py tests/test_stalled.py 2>&1 | tail -3; rm /tmp/524-*.before
Exit: 0
Output:
    restored
    ...........................................................              [100%]
    59 passed in 10.55s

### Call 47

Command:
    python3 - <<'E'
    p='skills/status/SKILL.md'
    s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    r('''what's stalled) and recommend the single next action with the command to run.''','''what's stalled) and give the person's next steps, numbered, each with the command to run.''')
    r('''Stage-agnostic read of `.sdlc/work/`, per the repo's change process. Answers two questions and stops: **what is
    open**, and **what should happen next**.
    ''','''Stage-agnostic read of `.sdlc/work/`, per the repo's change process. Answers two questions and stops:
    **where things stand**, and **what's next for the person**.
    ''')
    r('''— not "for context", not "to be thorough". Step 1 is the whole input. The one exception is Step 4.
    ''','''— not "for context", not "to be thorough". Step 1 is the whole input, but for Step 4 and, where Step 1
    says so, the side file `factory.md`.
    ''')
    r('''go looking for any of it elsewhere.

    ''','''go looking for any of it elsewhere.

    **Only when `status` printed `■ Factory: enabled`**, its second line, `Read` the side file
    `factory.md` (`${CLAUDE_PLUGIN_ROOT}/skills/status/factory.md`) before Step 3: it says how to weigh
    what the factory's changes need, and adds to the report below. Without that line never read it, and
    say nothing of the factory.

    ''')
    r('''it already, so it is never the recommendation. A factory run its supervisor stopped reads
    ''','''it already, so it is no step for the person, unless it is under `■ Needs you` or `■ Stalled`: what
    waits on them waits however lately it was touched. A factory run its supervisor stopped reads
    ''')
    r('''/sdlc-factory:land NNN` for one a stopped train put back), and a factory landing in flight.
    ''','''/sdlc-factory:land NNN` for one a stopped train put back), and a factory landing in flight. While a
    patch round runs on a put-back change, its line is a wait instead, `→ the factory is patching it, in
    patch round <k>: wait for it …`: say it as the wait it is, never as a landing to run.

    **`■ Train`, when it shows, comes after the board's states**: the landing train under way, each of
    its changes in order (landed, put back, or at its landing step), then whether its loop is running
    or, with none, the command that takes it on.
    ''')
    r('''If `.sdlc/work/` doesn't exist or `status` reports nothing open, say so plainly, skip Step 2, and pick
    from Step 3's precedence: unpushed work, a `priority high` line, a due release, retro, then
    `Next up`, and
    `/sdlc:intent` only when none of those apply.
    ''','''If `.sdlc/work/` doesn't exist or `status` reports nothing open, say so plainly, skip Step 2, and take
    the steps from Step 3's order of picks: unpushed work, a `priority high` line, a due release, retro,
    then `Next up`, and `/sdlc:intent` only when none of those apply.
    ''')
    r('''`sdlc.py vet --strict` is the authority on mismatches. If it exits non-zero, its problems outrank
    everything in this table — lead the report with them.
    ''','''`sdlc.py vet --strict` is the authority on mismatches. If it exits non-zero, its problems outrank
    everything in this table: they lead WHERE THINGS STAND, and fixing them is the first step.
    ''')
    r('''**Flags worth calling out**, in this order:
    ''','''**Flags worth calling out**, each in its item's own words, in this order:
    ''')
    a=s.index('## Step 3 — Report'); b=s.index('**When `status` printed `■ Setup`')
    s=s[:a]+'''## Step 3 — Report

    Compact. The status output has already been printed to the human; do not re-list every change line
    by line. Give them what the tool didn't, in one layout of three parts, in this order. Each part opens
    with its name as a bold line in capitals, with a `---` rule between parts, no `###` heading and no
    checkbox:

    ```markdown
    **FOCUS PRIORITIES**

    - S2 · finish the drafts milestone · #1

    ---

    **WHERE THINGS STAND**

    - **Building**
      - 012-sort-drafts: its tests are written, touched 12m ago
    - **Next up**
      - 3 ready to build, 9 waiting on a decision

    ---

    **NEXT FOR YOU**

    1. `/sdlc:close 010`: it is shipped, and lands once closed.
    2. `/sdlc:spec 013`: two open questions, and 014 waits on it.
    ```

    1. **FOCUS PRIORITIES**: the lines under `■ Your instructions` that carry a rank (`#1`), in rank
       order, one line each: its id, its name (with none, the first line of its words) and its rank.
       With no ranked line, leave the part out, and its rule.
    2. **WHERE THINGS STAND**: the groups are the board's columns as `status` printed them, in its order,
       each a top-level bullet with its label in bold, empty ones left out, then **Next up**, the
       register's. Each item is a nested bullet: what it is, and where it is or what it waits on, a
       blocker said first. In a long group name the items that bear on a step and count the rest.
       `vet --strict`'s problems, when it failed, lead the part.
    3. **NEXT FOR YOU**: the person's own steps, numbered 1, 2, 3, so they can say "do 2". Each leads
       with the exact command, in code: the one `status` printed for it, else Step 2's action, else the
       answer it asks for. A few words of *why* follow (unblocks others, oldest, already half-built, the
       milestone it moves, marked high).

    **The order of picks** sets the steps' order. Take every pick that applies, not only the first: one
    step for each item under picks 1 to 8, and a change only once, at its highest pick. An open change in
    flight gives no step, but under pick 3.

    1. Anything `vet --strict` flags as broken — fix the pipeline before extending it.
    2. Landing. A stopped or waiting deploy (a `⧗` line under `■ Needs you`) first, by what its line says
       to do: close refuses every other change while one is open. Then a `→ /sdlc:close NNN` line under
       `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
       put back, lands through the factory. Never a line that says to wait for a patch round.
    3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago, and a quiet
       one already at `stage: build` or later — finish what's started before opening more. Its command is
       the one its `needs you:`, `stalled at` or `→` line names, and its `⚠` lines are the why.
    4. A quiet change others are declared to depend on: nothing that reads a thing can be built, or
       pointed at it, until the thing exists.
    5. `Unpushed` — `/sdlc:publish`, from the main checkout: landed work on one machine alone is work
       that can be lost, and the issues it closes still read as open.
    6. A `Next up` line marked `priority high`, bug or idea — its own command: urgent work goes before
       a release.
    7. `Release due` — `/sdlc:release`, from the main checkout. An `Unreleased` section that says
       `not due` is a batch still filling: mention it only when the person asks.
    8. `Retro due` — `/sdlc:retro`, which also settles a milestone with nothing left in its groups.
    9. The first `Ready to build` line, else the first `Needs a decision` line — its own command, then
       at most two more from the lines after it. One may be a theme from `Themes:` when its entries
       would go well together as one change.

    With none of these, the one step is `/sdlc:intent`, which starts a change from the person's own
    words. Don't invent work to fill the report.

    '''+s[b:]
    r('''repo's setup has something to draft since the plugin it last recorded. It is not a recommendation,
    and it changes nothing in the order above.''','''repo's setup has something to draft since the plugin it last recorded. It is no step, and it changes
    nothing in the order above.''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    open('skills/status/factory.md','w',encoding='utf-8',newline='\n').write('''# Status, with the factory enabled

    > What `/sdlc:status`'s report adds when `status` printed `■ Factory: enabled`: how to judge what the
    > factory's changes need. `SKILL.md`'s Step 3 keeps the layout and the order of picks; this fills
    > them in. Every fact here comes from what `status` already printed: run nothing more, and never
    > open a change's folder.

    ## The groups

    Fold the columns `status` printed into three groups under WHERE THINGS STAND, in place of the
    board's own, an empty one left out. It is a fold of what is printed, never a second reading of where
    a change is:

    - **In progress**: Planned, Designing, Building and Landing.
    - **Ready**: Ready.
    - **Blocked**: Stalled, Needs you, and any change whose line says it waits on another. What blocks
      it comes first in its item.

    **Next up** still follows them.

    ## The ranked instructions

    Each line under FOCUS PRIORITIES also says how far along it is: a count where its parts can be
    counted (`3 of 8 landed`), a few words where they can't. Judge it by the line's own `how to check:`
    words, else by what `status` shows of the changes and seeds it names:

    - A file those words name, read it with `Read`, `Grep` or `Glob`. Never a change's folder.
    - A command they name is never run here: give it as `to check: <command>`.

    A line with no rank is a standing instruction: apply it to every step it bears on, and name it only
    when it changes one ("not landing 012 yet: S3").

    ## Landing now, or waiting

    A factory change under Ready lands with `/sdlc-factory:land NNN`, a step under pick 2, after a deploy
    and before a close. Several that are ready are one step, `/sdlc-factory:land 012 014`, unless one
    should go alone. Say land now or wait, and why, weighing:

    - **What waits on it**: a change or a seed held for it, a bug it fixes, a ranked instruction it moves.
      Each says land it now.
    - **What is in flight**: another change nearly ready may land with it in one train. One with an open
      question, a stop or a red gate may be hours away, and isn't worth waiting for.
    - **An open deploy**: nothing else closes until it is done, so that step comes first.
    - **A train under way**: a second can't begin. While its loop is running, wait for it.
    - **The machine**: a landing's gate on a full machine, or behind a long gate queue, waits its turn.

    It is a recommendation: the landing asks its own question, and the person decides there.

    ## A train with no loop

    When `■ Train` says no loop runs it, the command on that line is a step under pick 2, ahead of any
    other landing: it takes the train on from its last step. Its changes under Needs you for the same
    reason are that one step, not one each.

    ## Two changes that overlap

    Two changes overlap when one would change what the other builds on: a rule one rewrites and the other
    relies on, a name one removes and the other uses. Say which should land first, and why. A file both
    touch is not an overlap by itself: the landing's question lists those, and the train settles them.
    ''')
    E
    sed -n 60,100p skills/status/SKILL.md
    uv run --group dev pytest -q tests/test_skills.py tests/test_prompt_paths.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_surface.py 2>&1 | tail -12
Exit: 0
Output:
    lines are shown across both, ready first, each with its reason, its
    `[theme]` when it has one, and the command that starts it: `/sdlc-factory:build` with the entry's
    id when the factory is enabled, which opens and builds it behind one question, else `/sdlc:intent`
    with it; a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:`
    line to fix), and one another seed's draft holds says `held by seed <lead>'s draft`, which is no
    command to recommend: recommend the lead's line instead, which takes the whole draft. `status
    --all` lists every candidate, grouped by theme, and under a theme holding two or more open
    entries, one an idea or a bug, the command that takes them as one change (less what a draft or an
    open change already takes). Recommend the command `status` names, as printed, never one you
    choose. A seed already being built, or waiting on
    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 34%]
    ........................................................................ [ 46%]
    ........................................................................ [ 58%]
    ........................................................................ [ 69%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    ...........................................                              [100%]
    619 passed in 19.79s

### Call 48

Command:
    python3 - <<'E'
    def ed(p,prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    ed('skills/status/SKILL.md',[('**`■ Stalled`, when it shows, sits just above it**: each','**`■ Stalled`, when it shows, sits just above `■ Needs you`**: each'),
    ('''supervisor owes, with nothing running on it, and under it `stalled at''','''supervisor owes, with nothing running on it, and under it a line, `stalled at'''),
    ])
    p='plugins/factory/prompts/orienting.md'
    s=open(p,encoding='utf-8').read()
    a=s.index('### The update\n'); b=s.index('### When nothing changed')
    s=s[:a]+'''### The update

    The update is `/sdlc:status`'s report, so the person reads one layout wherever they ask: the ranked
    instructions, then where things stand, then what's next for them. Its shape is said once, in the
    `sdlc` plugin that `factory.py sdlc-path` finds (the plugin's root is the folder above the `scripts/`
    it names): Step 3 of `skills/status/SKILL.md`, and `skills/status/factory.md` beside it, for a repo
    with the factory. Read both at the session's first update, and again after a context summary.

    What is the supervisor's alone:

    - **The reads** are those above (*What to read*), and the order of picks is the one above, where
      status's report has fewer to order. The supervisor also runs a command an instruction's
      how-to-check words name, which that report only gives.
    - **Background steps and tasks** the session started are items too, among the changes: in progress
      while they run, blocked once one waits or has stalled. Each item says which ranked instruction it
      serves, if any.
    - **When the counts were read** goes on one small line under the ranked instructions, or with none
      ranked, under where things stand, with what was read elsewhere, where and when (*Counted and
      read*).
    - **A command only the person can run** (outside the session's permissions, or one a step reserved
      for them) carries `!` before it, as they'd type it.
    - **A step done since the last update** is dropped, and said in the next update's other parts if it
      matters.

    Keep it to what bears on a pick: a list the person won't read is no update. What goes in each part
    fits what is being reported: an instruction may have no milestones, and an item may be a change, a
    seed, a task or a step.

    '''+s[b:]
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    grep -n "three parts\|Next for you\|Where things stand\|Focus prior\|first part\|numbered list" plugins/factory/prompts/orienting.md plugins/factory/skills -r; sed -n 72,76p skills/status/SKILL.md; grep -rn "one thing to do next\|one next action\|single next\|recommends" README.md docs guide/process.md skills/*/SKILL.md .claude-plugin plugins/factory/.claude-plugin | cut -c1-220
Exit: 0
Output:
    plugins/factory/prompts/orienting.md:8:> needed then. `factory.py` never sends it to an agent. Its first part, reading and
    plugins/factory/prompts/orienting.md:99:  person that waits on their word) is part of pick 2, and each update's *Next for you* names it
    plugins/factory/prompts/orienting.md:214:session can read. *Next for you* is a numbered list in the reply's markdown.
    **`■ Stalled`, when it shows, sits just above `■ Needs you`**: each factory change left idle at a step its
    supervisor owes, with nothing running on it, and under it a line, `stalled at <step> for <n> minutes:
    /sdlc-factory:build NNN`, the command that takes the step. Quote it as it is.

    **`■ Needs you` is the last section**, the board's last state: each change waiting on the person,
    README.md:13:| `/sdlc:status` | any time: where every change stands, and the one thing to do next. Read-only |
    docs/FEATURES.md:97:- **`/sdlc:status`**: reports the open changes, what each needs, and the one next action. Read-only. Specified: `skills/status/SKILL.md`. Depends on: `change`.
    docs/REFERENCE.md:1007:recommends finishing an open change only once it is: one touched since has a session on it. A
    docs/REFERENCE.md:1268:counted ready; the one `status` recommends next is named at the top, its command with a copy
    docs/REFERENCE.md:1419:when ship recommends fixing it before the commit (a change of cost S in files the diff already
    docs/REFERENCE.md:1450:could be fixed than ship recommends, and fixes them all, then asks again; `commit without fixing`
    docs/REFERENCE.md:1676:`/sdlc:status` recommends what's next instead. It is a nudge: `/sdlc:release` runs whenever you
    guide/process.md:586:1. `/sdlc:status`: see what's open and what it recommends next.
    skills/status/SKILL.md:30:scaffold a folder, and never start implementing whatever it recommends. It reports and hands off.

### Call 49

Command:
    python3 - <<'E'
    def ed(p,prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    ed('skills/status/SKILL.md',[('''**`■ Stalled`, when it shows, sits just above `■ Needs you`**: each factory change left idle at a step its
    supervisor owes, with nothing running on it, and under it a line, `stalled at <step> for <n> minutes:
    /sdlc-factory:build NNN`, the command that takes the step. Quote it as it is.''','''**`■ Stalled`, when it shows, sits just above `■ Needs you`**: each factory change left idle at a
    step its supervisor owes, with nothing running on it, and under it `stalled at <step> for <n>
    minutes: /sdlc-factory:build NNN`, the command that takes the step. Quote it as it is.''')])
    ed('plugins/factory/prompts/orienting.md',[
    ('''session can read. *Next for you* is a numbered list in the reply's markdown.''','''session can read. The update is plain markdown in the reply.'''),
    ('''- **The reads** are those above (*What to read*), and the order of picks is the one above, where
      status's report has fewer to order. The supervisor also runs a command an instruction's
      how-to-check words name, which that report only gives.
    ''','''- **The reads and the order of picks** are the ones above (*What to read*, *The order of picks*),
      which hold more than status's own. The supervisor also runs a command an instruction's
      how-to-check words name, which that report only gives.
    '''),
    ])
    ed('README.md',[('where every change stands, and the one thing to do next. Read-only','where every change stands, and your next steps, numbered, each with its command. Read-only')])
    ed('docs/FEATURES.md',[
    ('reports the open changes, what each needs, and the one next action. Read-only. Specified: `skills/status/SKILL.md`.','reports the person\'s ranked instructions, where every open change stands and their next steps, numbered, each with its command; with the factory enabled, its side file `factory.md` adds when to land and what overlaps. Read-only. Specified: `skills/status/SKILL.md`.'),
    ('and the three-part update (focus, where things stand, next for you) after every turn that did work.','and the update after every turn that did work, in the layout of `/sdlc:status`\'s report.'),
    ('a factory change idle at a step only its supervisor takes, nothing running on it for more than ten minutes, naming the step','a factory change idle at a step only its supervisor takes, or whose run ended before it recorded one, nothing running on it for more than ten minutes, naming the step'),
    ])
    ed('docs/REFERENCE.md',[
    ('''`■ Stalled`, just above Needs you''','''`■ Factory: enabled`, on `status`'s second line, says the factory is enabled for this repo
    (`enabledPlugins` in Claude Code's settings files, as `config`'s `factory.enabled` reads them):
    `/sdlc:status` then reads its side file `factory.md`, and adds to its report when to land and what
    overlaps. Without it nothing is printed, and the skill reads nothing more.

    `■ Train`, after those states and printed only while a factory's landing train is under way, lists
    its changes in the train's order, each `landed`, `put back` or at its own landing step (`at gate`,
    `at wait: stack on 012-sort-drafts`, `stopped at review`; `no step recorded` before its first), then
    `its loop is running`, or `no loop runs it: /sdlc-factory:land NNN`, for the first change still to
    land. `status --json` gives the same as `train`: `changes` (`change`, `state`, `step`, `after`,
    `waits`), `running` and `command`, or null with no train, or one whose state won't read.

    `■ Stalled`, just above Needs you'''),
    ('''have passed since that record. A READY decision never handed back is stalled at `handback`. A live
    ''','''have passed since that record. A READY decision never handed back is stalled at `handback`. A run
    that ended before it left its first record is stalled too, at the step `runs/step.md` names, else at
    `build`, once nothing has touched the change for more than ten minutes, nothing holds its busy lock
    and it recorded no stop or park. A live
    '''),
    ('''step is never stalled: what can't be told (no git common dir) is left under Building.''','''step is never stalled: what can't be told (no git common dir, or no last touch) is left under
    Building.'''),
    ('''recommends finishing an open change only once it is: one touched since has a session on it. A
    ''','''gives finishing an open change as a step only once it is, or once the change needs the person or
    has stalled: any other touched since has a session on it. A
    '''),
    ])
    ed('plugins/factory/README.md',[
    ('''  read-only), for `status`'s and the board's Stalled (`stalled_of()`, `busy_held()`, 435), never
      removing one but the hand gate's own.
    ''','''  read-only), for `status`'s and the board's Stalled (`stalled_of()`, `busy_held()`, 435), never
      removing one but the hand gate's own. A missing owed record at `stage: build`, a run that ended
      before its first, reads `runs/step.md` for the step it was at (`_stall_reading()`, 524).
    '''),
    ('''  (`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
      (`deploys_of()`, 463); and the''','''  (`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
      (`deploys_of()`, 463), and for `status`'s Train section, each change's state in it
      (`run_records.train_members()`), a live one's step read from its `runs/land-step.md`
      (`train_of()`, 524); and the'''),
    ('''                                idle at a supervisor's step with nothing running on it
    ''','''                                idle at a supervisor's step with nothing running on it, as they do
                                    a run with no such record nothing has touched that long
    '''),
    ('''an update after every turn that did work, in three parts: your ranked instructions, where
    things stand, and what's next for you.''','''an update after every turn that did work, in the layout of `/sdlc:status`'s report, which
    defines it: your ranked instructions, where things stand, and what's next for you.'''),
    ])
    ed('tests/test_modules.py',[('''             "BUSY_GLOB", "runs/owed.md", ".sdlc/reports/seeds/",''','''             "BUSY_GLOB", "runs/owed.md", "runs/step.md", "runs/land-step.md", "train_of()",
                 "missing owed record", ".sdlc/reports/seeds/",''')])
    E
    grep -n "factory_enabled()" -B4 -A4 AGENTS.md; grep -n "sweep, /sdlc:status" -B3 -A5 plugins/factory/README.md; sed -n 1255,1300p docs/REFERENCE.md | head -30; grep -n "ends with a\|Building with\|sections" docs/REFERENCE.md | sed -n 1,12p; grep -rn "status --json" docs plugins/factory/README.md | cut -c1-160
Exit: 0
Output:
    `Ready to build` and `Needs a decision`, each with its count, show the seeds of that group, a nit
    587:and so does `direction.md`, the sections `/sdlc:retro` fills. The plugin's are generic. A repo's
    588:own can add the sections its domain needs and prompts in its own words; keep the placeholders
    732:`retro.md` needs its `## Scorecard` and `## Indicators` sections and `{{scorecard}}` and
    931:**What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open
    1017:Building with a `⏸ parked on
    1450:rounds at `land --close`), each with its role's `By:`, and ship keeps those sections as they are
    1866:`findings.md`, or one that no longer parses, whose review's `problems` say which sections, each
    2240:cause (`gate`, `review`, `refusal`, `stop`), with a `total` and the changes with any; `bisections`,
    2452:back. The pillar sections (`{{speed}}`, `{{quality}}`, `{{autonomy}}`, `{{cost}}`,
    docs/REFERENCE.md:945:hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    docs/REFERENCE.md:1045:land. `status --json` gives the same as `train`: `changes` (`change`, `state`, `step`, `after`,
    docs/REFERENCE.md:1063:autopilot opened is its loop's while that loop runs, and never stalled then. `status --json` gives
    docs/REFERENCE.md:1150:card (`yours` on `/state.json`, which `status --json` never carries), and the card and its drawer
    docs/REFERENCE.md:1281:open nit, that no open change builds: `status --json`'s `next_up.startable`, while the themes
    docs/REFERENCE.md:2475:`status --json` lists it under `direction.intents`, and `retro-commit` refuses a doc that drops it.
    docs/REFERENCE.md:2598:  *Your instructions* (and `status --json` as `instructions`, each with `rank`, `check` and
    plugins/factory/README.md:1487:`sdlc.py status --json`'s `direction`; or suggested from the register, a theme the open seeds
    plugins/factory/README.md:1655:`upgrade`, landing, the seed path (`config`, `status --json`, `new` and `sync`) and autopilot
    plugins/factory/README.md:1656:(`new`, `status --json`, `config`) alone it runs that `sdlc.py` (`sdlc-path`: the clone's, or

### Call 50

Command:
    python3 - <<'E'
    def ed(p,prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    ed('AGENTS.md',[('''settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    `yes, for the factory` and the hand gate. `factory.py`''','''settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    `yes, for the factory`, the hand gate and `status`'s `■ Factory: enabled` line, by which the status
    skill reads its side file `factory.md`. `factory.py`''')])
    E
    sed -n 1060,1070p docs/REFERENCE.md
    cat > .sdlc/work/524-status-gives-the-orientation/checks.md <<'E'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The report's layout

    R9, R10: the skill's prose, which no test reads, so only an edit that takes the layout out fails it.

    ```sh
    t=$(sed -n '/^## Step 3/,/^## Step 4/p' skills/status/SKILL.md | tr -s '[:space:]' ' ') && printf '%s' "$t" | grep -qE '1\. \*\*FOCUS PRIORITIES\*\*.*With no ranked line, leave the part out.*2\. \*\*WHERE THINGS STAND\*\*.*3\. \*\*NEXT FOR YOU\*\*' && printf '%s' "$t" | grep -qF 'a bold line in capitals, with a `---` rule between parts' && printf '%s' "$t" | grep -qF 'Each leads with the exact command' && printf '%s' "$t" | grep -qE "the groups are the board's columns as .status. printed them, .*empty ones left out, then \*\*Next up\*\*"
    ```

    ## The order of picks

    R11, R12: the nine places in order, each pick that applies a step, and the changes that wait on the
    person never skipped for being touched just now. Prose alone, so only an edit of it fails.

    ```sh
    t=$(sed -n '/^\*\*The order of picks\*\*/,/^## Step 4/p' skills/status/SKILL.md | tr -s '[:space:]' ' ') && printf '%s' "$t" | grep -qE '1\. Anything .vet --strict. .* 2\. Landing\. .* 3\. Every change under .* 4\. A quiet change others .* 5\. .Unpushed. .* 6\. A .Next up. line marked .priority high. .* 7\. .Release due. .* 8\. .Retro due. .* 9\. The first .Ready to build. ' && printf '%s' "$t" | grep -qF 'Take every pick that applies, not only the first' && printf '%s' "$t" | grep -qF '3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago'
    ```

    ## A patch round is a wait

    R13 (nit 2026-12-22-8): the line's words in the skill, and that it is never a pick. Prose alone.

    ```sh
    t=$(tr -s '[:space:]' ' ' < skills/status/SKILL.md) && printf '%s' "$t" | grep -qF '→ the factory is patching it, in patch round <k>: wait for it …`: say it as the wait it is' && printf '%s' "$t" | grep -qF 'Never a line that says to wait for a patch round'
    ```

    ## The side file

    R14, R15: the condition stands beside the file's name, and the file holds the four judgments. Prose
    alone, so only an edit that takes one out fails.

    ```sh
    t=$(tr -s '[:space:]' ' ' < skills/status/SKILL.md) && printf '%s' "$t" | grep -qE 'Only when .status. printed .■ Factory: enabled.\*\*.{0,60}.factory\.md.' && f=$(tr -s '[:space:]' ' ' < skills/status/factory.md) && printf '%s' "$f" | grep -qF '**In progress**: Planned, Designing, Building and Landing' && printf '%s' "$f" | grep -qF '**Ready**: Ready' && printf '%s' "$f" | grep -qF '**Blocked**: Stalled, Needs you' && printf '%s' "$f" | grep -qF 'how to check:' && printf '%s' "$f" | grep -qF 'Say land now or wait, and why' && printf '%s' "$f" | grep -qF 'Two changes overlap when one would change what the other builds on'
    ```

    ## Still one call

    R16: the skill's `Bash(...)` rules are the ones it had before this change, it runs `status` once,
    and its side file runs nothing.

    ```sh
    rules() { grep -F 'Bash(' ; } && test "$(git show "$SDLC_BASE":skills/status/SKILL.md | rules)" = "$(rules < skills/status/SKILL.md)" && test "$(grep -c '^uv run .*sdlc.py status ' skills/status/SKILL.md)" = 1 && ! grep -qE '^```|uv run|factory\.py' skills/status/factory.md && ! grep -q 'factory\.py' skills/status/SKILL.md
    ```

    ## One layout

    R17: the orientation prompt points at status's report and describes no layout of its own, and the
    hook is as it was.

    ```sh
    t=$(sed -n '/^### The update/,/^### When nothing changed/p' plugins/factory/prompts/orienting.md | tr -s '[:space:]' ' ') && printf '%s' "$t" | grep -qF "is \`/sdlc:status\`'s report" && printf '%s' "$t" | grep -qF 'skills/status/SKILL.md' && printf '%s' "$t" | grep -qF 'skills/status/factory.md' && printf '%s' "$t" | grep -qF 'sdlc-path' && ! printf '%s' "$t" | grep -qiE 'heading|capitals|`---`|bullet|status groups|numbered|checkbox' && git diff --quiet "$SDLC_BASE" -- plugins/factory/hooks/hooks.json
    ```

    ## The docs

    R18: what the docs say of the report, the factory line, the Train section and the wider Stalled
    rule. Prose no test reads.

    ```sh
    r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && printf '%s' "$r" | grep -qF '`■ Factory: enabled`, on' && printf '%s' "$r" | grep -qF '`■ Train`, after those states' && printf '%s' "$r" | grep -qF 'A run that ended before it left its first record is stalled too' && ! grep -q 'one thing to do next' README.md && ! grep -q 'one next action' docs/FEATURES.md && grep -qF '■ Factory: enabled' AGENTS.md
    ```
    E
    uv run --quiet --script scripts/sdlc.py accept 524
Exit: 1
Output:
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs",
          "command": "r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && printf '%s' \"$r\" | grep -qF '`■ Factory: enabled`, on' && printf '%s' \"$r\" | grep -qF '`■ Train`, after those states' && printf '%s' \"$r\" | grep -qF 'A run that ended
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "base": "856d69613b2e3ac3ed57abdfc263fec011df260c",
      "problems": [],
      "warnings": []
    }

### Call 51

Command:
    python3 - <<'E'
    def ed(p,prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    ed('.sdlc/work/524-status-gives-the-orientation/checks.md',[('marked .priority high. .* 7','marked .priority high.* 7')])
    ed('docs/REFERENCE.md',[('''Building. A change
    autopilot opened is its loop's while that loop runs, and never stalled then. `status --json` gives
    every open change, under `changes`, its `change`, `stage` and `stalled`: an object (`step`,
    `round`, `since`, `by`, `command`) or null.''','''Building. A change
    autopilot opened is its loop's while that loop runs, and never stalled then. `status --json` gives
    every open change, under `changes`, its `change`, `stage` and `stalled`: an object (`step`,
    `round`, `since`, `by`, null for a run with no record, `command`) or null.''')])
    E
    uv run --quiet --script scripts/sdlc.py accept 524 | grep '"passed"\|"left"'
    uv run --quiet --script scripts/sdlc.py status | sed -n 1,60p | cut -c1-170; uv run --quiet --script scripts/sdlc.py drift | head -20
Exit: 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "2.1.0",
        "plugin": "2.1.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/524-status-gives-the-orientation/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/524-status-gives-the-orientation/guide/review.md"
        },

### Call 52

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . ; git status --short; git grep -n "one thing to do\|next action\|runners-up\|Runners-up\|recommendation" -- README.md docs guide skills plugins/factory AGENTS.md | cut -c1-180; git grep -n "how a train\|status's sections\|under Building, with\|three parts" -- docs plugins README.md AGENTS.md | cut -c1-160; git grep -n "only reads whether\|reads only whether" -- scripts plugins docs
Exit: 0
Output:
    plugins/factory/agents/reviewer-ui.md:85:`[default] ...` with the options and your recommendation. Read `decisions.md` first: an answered
    plugins/factory/agents/reviewer-ux.md:83:...` or `[default] ...` with the options and your recommendation. Read `decisions.md` first: an
    plugins/factory/scripts/factory.py:4516:    recommendation. A blocking line with none, or whose first is `upgrade to Tier 2` (216 R18),
    plugins/factory/scripts/factory.py:5835:    (`run_state.loop_state()`), or an earlier restart; none, no recommendation."""
    plugins/factory/skills/build/SKILL.md:376:reasons, when `fable.recommended`; second, with no recommendation, otherwise. It carries
    plugins/factory/skills/build/SKILL.md:539:     recommendation first and marked as such, and who raised it in which round. Record each answer
    plugins/factory/skills/decide/SKILL.md:120:For a blocking item, the first option is the agent's recommendation, marked as such in its
    plugins/factory/skills/decide/SKILL.md:151:blocking line, the recommendation); and their own words, as they gave them, for anything typed.
    skills/bug/SKILL.md:258:Give the commit, the entry's id and severity, and the next action: the command `status`
    skills/dashboard/SKILL.md:38:recommendation, which is `/sdlc:status`'s job.
    skills/idea/SKILL.md:191:Give the commit, the entry's id, and the next action: the command `status` names for it when the human
    skills/intent/SKILL.md:359:the next action, then stop.
    skills/intent/SKILL.md:364:worktree, so the next action happens here. Only if `EnterWorktree` didn't move it, the next action
    skills/ship/SKILL.md:356:recommendation.** With every clause in and two findings proposed `fix`, it reads:
    skills/status/SKILL.md:140:## Step 2 — Map each open change to its next action
    skills/status/SKILL.md:144:| Stage | Tier 1 next action | Tier 2 next action |
    skills/status/SKILL.md:172:  for, so it strengthens the recommendation. On a Tier 1 they're informational; Tier 1 ships with
    skills/triage/SKILL.md:229:next action: the command `status` names for an entry the human wants built now, which starts
    docs/REFERENCE.md:1384:strip, one row under its header, shows three parts. Machine is one heading line, `Machine cpu
    plugins/factory/MACHINE.md:99:drawn by `scripts/board.html`) is one row under the page's header, in three parts. The first,

### Call 53

Command:
    grep -rn "Nits taken in" scripts plugins/factory/scripts plugins/factory/skills plugins/factory/prompts skills docs | cut -c1-240 | head -12
    export PYTHONDONTWRITEBYTECODE=1; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 524 2>&1 | tail -60 | cut -c1-600
Exit: 0
Output:
            blocks, block = [], []
            for line in (*section, ""):
                if line.strip():
                    block.append(line)
                elif block:
                    blocks.append(block)
                    block = []
            longest = max(blocks, key=len)
    >       assert len(longest) <= MAP_BLOCK_LINES, (
                f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
                " where its pointer leads"
            )
    E       AssertionError: '**The factory: `plugins/factory/`.** `sdlc-factory`, optiona' runs to 31 lines, past 30: move its detail where its pointer leads
    E       assert 31 <= 30
    E        +  where 31 = len(['**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README', "and `factory....hich the status", 'skill reads its side file `factory.md`. `factory.py` never imports `sdlc.

    tests/test_feature_map.py:389: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 7943 passed, 108 skipped in 552.21s (0:09:12)

### Call 54

Command:
    python3 - <<'E'
    p='AGENTS.md'
    s=open(p,encoding='utf-8').read()
    a='''(`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    `yes, for the factory`, the hand gate and `status`'s `■ Factory: enabled` line, by which the status
    skill reads its side file `factory.md`. `factory.py`'''
    assert s.count(a)==1
    s=s.replace(a,'''(`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's `yes, for the
    factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    git diff AGENTS.md; grep -rn "yes, for the factory" tests | head -3
    python3 - <<'E'
    p='.sdlc/work/524-status-gives-the-orientation/plan.md'
    s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,a; s=s.replace(a,b)
    r('''  - `print_status()`:''','''  - `_status_entries()`: `git status` runs with no optional lock, so a reading never rewrites the
        index (found by R8's test).
      - `print_status()`:''')
    r('''  `tests/test_modules.py` (the README's names).''','''  `tests/test_modules.py` (the README's names), and `tests/test_stage_lifecycle.py`, whose factory
      fixture gains an owed record: without one, on the board's fixed clock, it is now stalled.''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
Exit: 0
Output:
    diff --git a/AGENTS.md b/AGENTS.md
    index 6ace3314..d76abb2d 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -370,8 +370,8 @@ CONTRIBUTING.md, *The skills' cases*.
     **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
     and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
     (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    -settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    -`yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, nor `sdlc` runs
    +settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's `yes, for the
    +factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py` never imports `sdlc.py`, nor `sdlc` runs
     `factory.py`: each reads the other's files with copies of its parsing, pinned by tests, and the
     factory README's *What sdlc reads and writes of the factory's* lists all `sdlc` touches. A run's
     records are the exception, read in `scripts/run_records.py` alone, which both scripts load, the
    tests/test_metrics.py:1442:    assert metrics._reply("yes, for the factory") == "approve"
    tests/test_skills.py:581:        " yes, for the factory / change the tier / edit a section)`"
    tests/test_skills.py:603:    assert "Unless the answer was `yes, for the factory`" in enter

### Call 55

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_status.py tests/test_stalled.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_modules.py tests/test_skills.py tests/test_supervisor.py tests/test_prompts.py tests/test_prompt_paths.py tests/test_factory_docs.py tests/test_defaults.py tests/test_nothing_local.py
Exit: 1
Output:
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 98%]
    ..................                                                       [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [374] == []
    E
    E         Left contains one more item: 374
    E         Use -v to get more diff

    tests/test_feature_map.py:366: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 1241 passed in 209.56s (0:03:29)

### Call 56

Command:
    uv run --quiet --script scripts/sdlc.py accept 524
Exit: 75
Output:
    524-status-gives-the-orientation: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 57

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 58

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    451 files already formatted

### Call 59

Command:
    ! git grep -n -e "one thing to do next" -e "one next action" -- README.md docs plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 60

Command:
    git status --short; git rev-parse --short HEAD; ls .sdlc/work/524-status-gives-the-orientation
Exit: 0
Output:
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_stage_lifecycle.py
     M tests/test_stalled.py
     M tests/test_status.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/524-status-gives-the-orientation/
    ?? skills/status/factory.md
    856d6961
    checks.md
    intent.md
    plan.md
    runs
    spec.md

### Call 61

Command:
    python3 - <<'E'
    import textwrap
    p='AGENTS.md'
    s=open(p,encoding='utf-8').read()
    a=s.index('**The factory: `plugins/factory/`.**'); b=s.index('\n\n',a)
    block=textwrap.fill(' '.join(s[a:b].split()),100,break_long_words=False,break_on_hyphens=False)
    print(len(block.splitlines()))
    assert ' '.join(block.split())==' '.join(s[a:b].split())
    # keep every line above the edit as it was
    s=s[:a]+block+s[b:]
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    git diff --stat AGENTS.md; grep -n "■ Factory: enabled" AGENTS.md
Exit: 0
Output:
    30
     AGENTS.md | 54 +++++++++++++++++++++++++++---------------------------
     1 file changed, 27 insertions(+), 27 deletions(-)
    374:factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`

### Call 62

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 47%]
    ........................................................................ [ 56%]
    ........................................................................ [ 66%]
    ........................................................................ [ 75%]
    ........................................................................ [ 85%]
    ........................................................................ [ 94%]
    ........................................                                 [100%]
    760 passed in 43.12s

### Call 63

Command:
    uv run --quiet --script scripts/sdlc.py accept 524
Exit: 0
Output:
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs",
          "command": "r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && printf '%s' \"$r\" | grep -qF '`■ Factory: enabled`, on' && printf '%s' \"$r\" | grep -qF '`■ Train`, after those states' && printf '%s' \"$r\" | grep -qF 'A run that ended
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "856d69613b2e3ac3ed57abdfc263fec011df260c",
      "problems": [],
      "warnings": []
    }

### Call 64

Command:
    grep -n "missing owed record" plugins/factory/README.md
Exit: 75
Output:
    524-status-gives-the-orientation: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 65

Command:
    uv run --group dev pytest -q tests/test_modules.py -k test_the_readme_names_cores_reads_of_the_factory 2>&1 | grep "^E  \|failed\|passed"
Exit: 0
Output:
    E       AssertionError: the README's section doesn't name ['missing owed record']
    E       assert not ['missing owed record']
    1 failed, 179 deselected in 0.45s

### Call 66

Command:
    uv run --group dev pytest -q tests/test_status.py tests/test_stalled.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_modules.py tests/test_supervisor.py tests/test_prompts.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........................................................................ [ 44%]
    ........................................................................ [ 59%]
    ........................................................................ [ 73%]
    ........................................................................ [ 88%]
    .......................................................                  [100%]
    487 passed in 97.29s (0:01:37)

### Call 67

Command:
    git status --short; git rev-parse --short HEAD
Exit: 0
Output:
     M AGENTS.md
     M README.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_stage_lifecycle.py
     M tests/test_stalled.py
     M tests/test_status.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/524-status-gives-the-orientation/
    ?? skills/status/factory.md
    856d6961

