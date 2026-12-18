# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2999437c-53a1-4cef-86b5-d122f87263f0
Task: build

### Call 1

Command:
    ls .sdlc/work/443-sweep-prompt-assertions-and-two-nits && cat .sdlc/work/443-sweep-prompt-assertions-and-two-nits/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Which of the 18 assertions are actually exposed (the word could be in a slug) and which are
      safe already (punctuation, long phrases)? The builder decides per assertion, and says which in
      its report.

    ## Approach

    Grep `tests/` for `not in prompt` (and close variants reading the same prompt), and rewrite each
    exposed one to assert a full line or a phrase a slug can't hold, as 441 did, or to check the
    prompt with its script path removed; add one test that builds a change whose slug holds the
    guarded words and runs the swept checks. Check every quoted string in `MACHINE.md` against the
    factory scripts' current output strings and correct each that differs. Move `mode`'s derivation
    into one helper that both `_stalled_changes()` and the non-JSON path call, and add a test for a
    `runs/` folder that isn't a factory run.

    Nits taken in: 2026-12-17-7, 2026-12-18-10.
    ?? .sdlc/work/443-sweep-prompt-assertions-and-two-nits/
    70a5cf23 Close 442-split-the-factorys-questions-by-role-and-reason
    42295451 Split the factory's questions by role and reason
    83c769bd Close 439-fetch-hosts-before-the-retro-scan

### Call 2

Command:
    grep -rn "not in prompt\|not in p\b\|not in text" tests/ | grep -n "prompt" ; grep -rn "def check_line" plugins scripts
Exit: 0
Output:
    20:tests/test_factory_decisions.py:747:    assert "D1, D2" in prompt and "D3" not in prompt, prompt
    22:tests/test_factory_decisions.py:1312:    assert "## Notes" not in prompt and "Nothing else." not in prompt
    23:tests/test_factory_decisions.py:1326:    assert code == 0 and "decision-1.md" in prompt and "Reconsider" not in prompt
    24:tests/test_factory_decisions.py:2346:    assert NAMED_NIT not in prompt.split("These open nits", 1)[1]
    25:tests/test_factory_decisions.py:2347:    assert ELSEWHERE_NIT not in prompt
    26:tests/test_factory_decisions.py:2361:    assert "These open nits" not in prompt and OFFERED_NIT not in prompt
    75:tests/test_evals.py:120:    assert "AskUserQuestion" not in prompt["allowed_tools"], case
    76:tests/test_evals.py:144:    assert "AskUserQuestion" not in prompt["allowed_tools"]
    87:tests/test_land.py:4151:        assert moved not in prompt and "may have moved" in prompt, prompt
    92:tests/test_factory_loop.py:795:    assert "two things" not in prompt and "name it" not in prompt
    93:tests/test_factory_loop.py:899:    assert "a long line" not in prompt and "one caller" not in prompt
    96:tests/test_factory_loop.py:1249:    assert "src/b.py:2: later" not in prompt, "an M nit is filed, never handed on"
    97:tests/test_factory_loop.py:1259:    assert "Nits handed" not in prompt, "security raised none"
    98:tests/test_factory_loop.py:1282:    assert "tests/t.py:3" not in prompt, "another role's nit"
    99:tests/test_factory_loop.py:1285:    assert "src/b.py:2" not in prompt
    100:tests/test_factory_loop.py:1287:    assert "Nits you raised" not in prompt, "security raised none"
    101:tests/test_factory_loop.py:1492:    assert NEXT_STEP in prompt and "kept again" not in prompt
    102:tests/test_factory_loop.py:1498:    assert NEXT_STEP not in prompt and "can't be tested" not in prompt
    114:tests/test_factory_seed.py:1788:    assert N_FILE not in prompt.split("These open nits", 1)[1], "the group's own nit"
    plugins/factory/scripts/factory.py:9370:def check_line(folder: Path) -> str:

### Call 3

Command:
    grep -rn "not in prompt\|not in text\|not in p\b\|not in told\|not in asked\|not in sent\|not in brief" tests/ | wc -l; grep -rn " not in \(prompt\|text\|p\|told\|asked\|brief\|body\)\b" tests/ | grep -v "^tests/test_evals" | wc -l; sed -n 9360,9395p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def direction_text(state: dict) -> str:
        """What a builder prompt adds for the person's directions its session hasn't been sent
        (`state["directions"]`, 273 R2) and each decided line it raised again (`state["again"]`,
        R6): the `common.direction` part, then a `decided.again` part each; empty with neither."""
        told = []
        if directions := state.get("directions") or []:
            words = "".join(f"\n{d['id']}: {d['words']}" for d in directions) + "\n"
            ids = ", ".join(d["id"] for d in directions)
            told.append(prompt_part("common", "direction", ids=ids, words=words))
        for again in state.get("again") or []:
            told.append(prompt_part("decided", "again", decided=again["id"], answer=again["answer"]))
        return " ".join(told)


    def followed(root: Path, folder: Path, state: dict, upto: int | None = None) -> str:
        """The person's directions the builder's session was sent by round `upto` (every round when
        None), as `R<k>: <words>` joined by `; `, for a reviewer, the arbiter or the approver (273
        R8): what a vouched directed record names, from the session's first round, a restart's or

### Call 4

Command:
    sed -n 770,800p tests/test_factory_loop.py; ls tests | head -80; grep -n "FACTORY_SCRIPT\b\|FACTORY_ROOT =" plugins/factory/scripts/factory.py | head; grep -rn "def run_agent\|def _prompt\|def prompt_of\|def sent_prompt" tests/*.py | head
Exit: 0
Output:
    test_registry.py
    test_release_units.py
    test_release.py
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_sdlc.py
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_skills.py
    test_spawn_git.py
    8942:    words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
    8954:    words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
    9374:    script = shlex.quote(FACTORY_SCRIPT.as_posix())
    10590:FACTORY_ROOT = Path(__file__).resolve().parents[1]
    10595:FACTORY_SCRIPT = Path(__file__).resolve()
    tests/test_factory_agent.py:1711:def _prompts(monkeypatch, reply: str = "Built it.\n") -> list[str]:

### Call 5

Command:
    grep -rnE "not in (prompt|text|p|told|asked|brief|body|sent|prompts?\[|message|task)\b" tests/ | grep -v "^tests/test_evals" 
Exit: 0
Output:
    tests/test_skills.py:1987:        assert "run-cases" not in text and "plugin eval" not in text, path.name
    tests/test_skills.py:2575:        if "Nits taken in:" not in p.read_text(encoding="utf-8")
    tests/test_skills.py:2832:        assert "/sdlc:ship" not in text[:first], name
    tests/test_skills.py:2862:        assert "/sdlc:ship" not in text[:land], name
    tests/test_skills.py:2871:    assert "/sdlc:intent <id>" not in text, name
    tests/test_factory_gate.py:1188:        assert "check 008" not in told, (task, told)
    tests/test_land.py:411:    assert "Nothing reads it back" not in message, "the Problem's first sentence only"
    tests/test_land.py:413:    assert "Sdlc-Findings" not in message, "a missing line reads as unanswered, never as clean"
    tests/test_land.py:415:    assert "Carried forward" not in message and "Dropped" not in message, "empty, left out"
    tests/test_land.py:416:    assert "How to recover" not in message
    tests/test_land.py:436:    assert "Sdlc-Findings" not in message
    tests/test_land.py:726:    assert "Sdlc-Findings" not in body and "Sdlc-Landed: by=person" in body
    tests/test_land.py:2284:    assert str(tree) not in text and "<path-to-clone>" in text, "no path of this machine's"
    tests/test_land.py:2529:    assert "run as shown, and again as stacked" not in asked
    tests/test_land.py:3627:    assert "second line" not in body, "a bug is in neither Carried forward nor Dropped"
    tests/test_land.py:4151:        assert moved not in prompt and "may have moved" in prompt, prompt
    tests/test_land.py:5895:    assert root.as_posix() not in text and f"{home}/" not in text, text
    tests/test_land.py:6439:        assert "yes, with a change" not in text and "/sdlc-factory:land" not in text, (why, text)
    tests/test_feature_map.py:140:    assert [s for s in _skills() if s not in text] == []
    tests/test_feature_map.py:141:    assert [s for s in sdlc.STAGES if f"stage: {s}" not in text] == []

### Call 6

Command:
    sed -n 1760,1845p tests/test_factory_agent.py; grep -n "^NAMED_NIT\|^ELSEWHERE_NIT\|^OFFERED_NIT" tests/test_factory_decisions.py; grep -n "^N_FILE" tests/test_factory_seed.py; grep -n "^NEXT_STEP" tests/test_factory_loop.py; sed -n 4135,4152p tests/test_land.py
Exit: 0
Output:
    1675:N_FILE = "2026-12-10-2"
    1466:NEXT_STEP = (
    def test_a_landing_review_reads_the_change_from_its_rounds_own_base(tmp_path, capsys) -> None:
        """121: a commit that reaches the base branch after the landing rebased the change is never
        in the diff its reviewers and arbiter are told to read, so it never reads as the change's."""
        root, tree = _landing(tmp_path, capsys)
        folder = _folder(tree)
        rebased_onto = _git(root, "rev-parse", "main")
        (root / "later.txt").write_text("filed after the rebase\n", encoding="utf-8")
        _git(root, "add", "later.txt")
        _git(root, "commit", "-q", "-m", "main moves again, under the landing")
        moved = _git(root, "rev-parse", "main")
        (folder / "reviews" / "land-1" / "code.md").write_text(
            "VERDICT: CHANGES\n- CHANGE: later.txt:1: put it back\n", encoding="utf-8"
        )
        for task, role in (("land-review", "code"), ("land-arbitrate", "arbiter")):
            prompt = factory._land_task(tree, folder, task, role)[0]
            assert f"git diff {rebased_onto}...HEAD" in prompt, prompt
            assert moved not in prompt and "may have moved" in prompt, prompt
        named = _git(tree, "diff", "--name-only", f"{rebased_onto}...HEAD").splitlines()

### Call 7

Command:
    grep -n "def slugify\|def _slug\|def slug" -A8 scripts/sdlc.py | head -30; grep -n "check_line(" plugins/factory/scripts/*.py
Exit: 0
Output:
    1349:def slugify(text: str) -> str:
    1350-    """kebab-case ASCII slug. Mirrors the host-repo convention `NNN-slug`."""
    1351-    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    1352-    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    1353-    return re.sub(r"-{2,}", "-", text)
    1354-
    1355-
    1356-# The change folder, relative to a checkout's root. `.sdlc/work`, beside the rest of what the
    1357-# plugin keeps, so adopting it adds no top-level folder.
    plugins/factory/scripts/factory.py:9370:def check_line(folder: Path) -> str:
    plugins/factory/scripts/factory.py:9447:    the answers to what it raised again (`direction_text()`), then `check_line()`; the landing's
    plugins/factory/scripts/factory.py:9462:    return f"{prompt}\n\n{check_line(folder)}", target, append
    plugins/factory/scripts/factory.py:9872:            f"{prompt}\n\n{check_line(folder)}",
    plugins/factory/scripts/factory.py:9920:            head + main + "\n" + "\n".join(listed) + f"\n\n{check_line(folder)}",
    plugins/factory/scripts/factory.py:9948:            head + prompt_part("land-fix", "main", ask=ask) + f"\n\n{check_line(folder)}",
    plugins/factory/scripts/factory.py:10593:# This script, as the builder and the resolver are told to run its `check` (`check_line()`), and

### Call 8

Command:
    head -60 tests/factory_helpers.py; grep -n "^import\|^from\|^factory\b\|^factory =" tests/test_factory_decisions.py tests/test_factory_seed.py | head -20; sed -n 2290,2365p tests/test_factory_decisions.py
Exit: 0
Output:
        ) in prompt, prompt  # fmt: skip
        assert NAMED_NIT not in prompt.split("These open nits", 1)[1]
        assert ELSEWHERE_NIT not in prompt
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
        assert code == 0 and "These open nits" not in claude()[-1]["argv"][1], out


    @needs_uv
    def test_an_autopilot_spec_prompt_offers_no_nits(tmp_path, capsys, claude, monkeypatch) -> None:
        """371 R10: under autopilot the spec-writer is offered no nit: autopilot takes none unasked."""
        root = _offering(tmp_path)
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 0, out
        prompt = claude()[-1]["argv"][1]
        assert "never break or relax one yourself" in prompt, "autopilot's own part is there"
        assert "These open nits" not in prompt and OFFERED_NIT not in prompt


    # ---------------------------------------------------------------- the person's words mid-run (378)

### Call 9

Command:
    sed -n 8930,8960p plugins/factory/scripts/factory.py; grep -n "FACTORY_SCRIPT\|FACTORY_ROOT" plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/factory.py:89[45]" | head -30
Exit: 0
Output:
        """The wrapper a per-command session's `PreToolUse` hook names (374 R7): a `sh` script that
        hands the hook's stdin to this very file's `command-timeout`, its cap the session's raised
        `BASH_MAX_TIMEOUT_MS`. Pure but for finding `uv` on PATH."""
        words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
                 "command-timeout", "--max", str(cap)]  # fmt: skip
        return f"#!/bin/sh\nexec {shlex.join(words)}\n"


    def hook_settings(hook: Path) -> str:
        """The `--settings` a per-command session is started with (374 R7): one `PreToolUse` hook,
    plugins/factory/scripts/autopilot.py:604:    own = Path(factory.FACTORY_ROOT)
    plugins/factory/scripts/autopilot.py:672:        [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_env(main),
    plugins/factory/scripts/factory.py:9374:    script = shlex.quote(FACTORY_SCRIPT.as_posix())
    plugins/factory/scripts/factory.py:10590:FACTORY_ROOT = Path(__file__).resolve().parents[1]
    plugins/factory/scripts/factory.py:10592:PROMPTS_DIR = FACTORY_ROOT / "prompts"
    plugins/factory/scripts/factory.py:10595:FACTORY_SCRIPT = Path(__file__).resolve()
    plugins/factory/scripts/factory.py:10676:def sdlc_path(factory: Path = FACTORY_ROOT) -> tuple[Path | None, str | None]:
    plugins/factory/scripts/landing.py:27:`factory.FACTORY_SCRIPT`, never this file.
    plugins/factory/scripts/landing.py:4241:        [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_run_env(main),
    plugins/factory/scripts/landing.py:4264:                [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd,

### Call 10

Command:
    sed -n 20,55p tests/test_evidence_record.py; sed -n 1170,1190p tests/test_factory_gate.py; sed -n 1675,1680p tests/test_factory_seed.py; sed -n 1770,1790p tests/test_factory_seed.py
Exit: 0
Output:
        assert code == 0 and out["offered_nits"] == [], out


    @needs_uv
    def test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """371 R11: the seed's first spec draft is told the open nits on the draft intent's paths,
        the group's own left out; a revision is not."""
        root, folder = _offer_seeded(tmp_path, capsys, 2)
        session = Session()
        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_seed_spec, root, O_IDEA, None, False)
        assert code == 0, out
        prompt = session.calls[-1]["argv"][2]
        assert "These open nits sit on paths this change names: " in prompt, prompt
        assert f'{N_HOLDING} "The source folder has a stray file" (S low, drafts; src/)' in prompt
        assert N_FILE not in prompt.split("These open nits", 1)[1], "the group's own nit"
        code, out = _run(capsys, factory.cmd_seed_spec, root, O_IDEA, None, True)
        assert "These open nits" not in session.calls[-1]["argv"][2]

### Call 11

Command:
    grep -n "_stalled_changes\|def stalled_of\|\"mode\"\|'mode'\|mode =" scripts/sdlc.py | head -40
Exit: 0
Output:
    2964:    mode = ids_mode(home, cfg)
    2966:    if mode == "github":
    3003:    if mode == "local":
    4344:        if reading.get("stage") != "build" or reading.get("mode") != "factory":
    6996:    if mode == "continue":
    7023:    if mode == "abort":
    7100:    mode = "continue" if args.cont else "abort" if args.abort else "start"
    7513:def stalled_of(rec: dict) -> dict | None:
    7522:    if rec.get("stage") != "build" or rec.get("mode") != "factory" or not owed:
    7621:    if stage == "test" and entry["mode"] == "factory":
    7624:    if stage == "plan" and entry["mode"] == "factory" and entry.get("specifying"):
    7641:    if entry["mode"] != "manual" or stage not in moving:
    13569:            {"stage": rec["stage"], "problems": rec.get("errors") or [], "mode": "manual"} | rec
    13861:def _stalled_changes(root: Path, home: Path, a: dict) -> list[dict]:
    13869:        mode = "factory" if (folder / "runs").is_dir() else "manual"
    13870:        reading = rec | {"mode": mode, "change": f"{rec['id']}-{rec['slug']}", "now": now}
    13911:                          "changes": _stalled_changes(root, home, a)}))  # fmt: skip
    13965:            "mode": "factory" if (folder / "runs").is_dir() else "manual",
    14000:        rec["column"] = column(reading | {"needs": rec["needs"], "mode": None})

### Call 12

Command:
    sed -n 7505,7535p scripts/sdlc.py; sed -n 13855,14010p scripts/sdlc.py; sed -n 4330,4355p scripts/sdlc.py
Exit: 0
Output:
        """`(folder, reading) -> dict` for one reading of `status` or the board (435 R9, R10): the
        fields `stalled_of()` reads, `owed` (`factory_records.owed()`, only for a factory run at
        `build`), `live` (`busy_held()`, tried only when the record says the step is the
        supervisor's) and `autopilot_held` (autopilot's run lock, tried once a reading, when the first
        change autopilot opened is met)."""
        held: list[bool] = []

        def fields(folder: Path, reading: dict) -> dict:
            out = {"owed": None, "live": None, "autopilot_held": False}
            if reading.get("stage") != "build" or reading.get("mode") != "factory":
                return out
            out["owed"] = factory_records.owed(folder)
            if not out["owed"] or out["owed"]["owed"] != "supervisor":
                return out
            out["live"] = busy_held(home, reading["change"])
            if reading.get("opened_by") == "autopilot":
                if not held:
                    held.append(autopilot_run_held(home))
                out["autopilot_held"] = held[0]
            return out

### Call 13

Command:
    grep -n "\"mode\"\|runs\").is_dir\|stalled_of\|_stall_reading" scripts/board.py scripts/factory_records.py scripts/sdlc.py | head -30; grep -n "2026-12-18-10" -A12 .sdlc/work/inbox.md
Exit: 0
Output:
    scripts/sdlc.py:13870:        reading = rec | {"mode": mode, "change": f"{rec['id']}-{rec['slug']}", "now": now}
    scripts/sdlc.py:13873:                    "stalled": stalled_of(reading)})  # fmt: skip
    scripts/sdlc.py:13906:        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
    scripts/sdlc.py:13934:    stall = _stall_reading(home)
    scripts/sdlc.py:13955:        hand = not (folder / "runs").is_dir() or rec["stage"] == "test"
    scripts/sdlc.py:13959:        seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}
    scripts/sdlc.py:13965:            "mode": "factory" if (folder / "runs").is_dir() else "manual",
    37:## [2026-12-18-10] [nit] `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from the reading.
    38-
    39-Raised by the code review of 435-flag-a-factory-change-idle-at-a-supervisor-step, round 1: scripts/sdlc.py:13043: `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from
    40-
    41-Theme: refactor
    42-Paths: scripts/sdlc.py
    43-Cost: S
    44-Value: med
    45-Raised by: 435-flag-a-factory-change-idle-at-a-supervisor-step (correctness)
    46-
    47-## [2026-12-18-12] [idea] Sweep `not in prompt` test assertions for worktree-name fragility. Any later change whose slug contains the asserted word would fail the gate, so it is kept as a seed and not a nit.
    48-
    49-Left undone by 441-a-home-cd-citation-matches-a-call-that-moves-later, carried forward when it landed: Tests that assert a short word is absent from a builder prompt can fail on the worktree's own name, because the prompt carries the scr

### Call 14

Command:
    wc -l plugins/factory/MACHINE.md && grep -n '`[^`]*`\|"' plugins/factory/MACHINE.md | grep -in "waiting\|strip\|machine\|slots\|memory\|queue\|Machine:" | head -60
Exit: 0
Output:
    31:109:  first reading it says `no memory reading yet`.
    32:111:Under that line comes `gate queue: N` and one entry per waiting step, in the order freed slots
    33:116:**`sdlc.py status`** prints the same two things: a `Gate queue` section while anything waits,
    34:117:and a `Machine` line while any step holds slots:
    38:125:- `slots full`: the slots it needs aren't free, because other steps have booked them or a step
    39:127:- `memory pressure`: its slots are free, but the machine reports memory pressure.
    40:128:- `cores busy`: its slots are free, but it was admitted by measured fit and its cores don't fit
    42:132:**The `waiting for …` messages** a step prints, once each, on stderr:
    43:134:- `NNN-slug: waiting for 7 gate slots (9 of 10 in use)`: slots.
    44:137:- `NNN-slug: waiting for memory (the machine reports memory pressure)`: memory.
    45:138:- `NNN-slug: waiting for cores (9.5 of 10 in use, this step needs 2.0)`: cores. Here
    46:139:  `in use` means busy as the admission path computes it, including owed cores, not booked slots.
    48:144:`COMMAND_WAIT`, it exits 75 with one line naming the machine's slots, like `NNN-slug: the
    49:149:**Free slots, and nothing starts.** The strip says `1 of 10 slots in use`, and six agent commands
    52:169:them go, prints `waiting for memory (the machine reports memory pressure)` once, and its ticket
    53:170:says `memory pressure`. Steps behind it that find a slot of their own read memory too, and wait
    56:175:attempt and parks the change on `gate slot` (or on `memory`), to be retried. A landing's gate
    58:183:- **`[machine] slots`** on the base branch is the pool's size, and the one bound. Raising it lets
    62:193:  - each change's `runs/machine-use.jsonl`: per step, the cores it used against the share it was
    63:195:  - `runs/machine-waits.jsonl`: per wait, its seconds on slots or cores and on memory;

### Call 15

Command:
    sed -n 95,180p plugins/factory/MACHINE.md
Exit: 0
Output:
    `uptime` or a process monitor, not with the slot count.

    **A gate admitted by fit beside agents.** A round's gate whose history says it uses about 4 cores
    books the slots 4 cores need, not its full fixed weight. It takes no gate turn, because its cores
    already bound it. Agent commands can keep running beside it. The gate waits only until its 4
    cores fit beside the load and the agents' declared cores, and two such gates whose cores fit
    together run at once.

    **A memory veto.** A gate's slots are free, but the machine reports memory pressure. It lets
    them go, prints `waiting for memory (the machine reports memory pressure)` once, and its ticket
    says `memory pressure`. Steps behind it that find a slot of their own read memory too, and wait
    on memory rather than on a slot. All of them start once the reading clears. The time is counted
    in the gate record's `Waited:`, not in its `Seconds:`.

    **A wait past `SLOT_WAIT`.** A build round's gate that can't start within `SLOT_WAIT` records no
    attempt and parks the change on `gate slot` (or on `memory`), to be retried. A landing's gate
    stops the train instead. A `check` exits 1. An agent session reports a problem naming the
    machine's slots. README, *One machine budget*, has the full list. A wait that long usually means
    the pool is sized too small for what you run at once, or work outside the factory is holding
    the CPU.

### Call 16

Command:
    grep -n "slots in use\|waiting for \|by measured fit\|by fixed weight\|memory reading\|gate queue\|in line for\|stayed short\|waiting for the machine\|no pressure\|CAUSE_WORDS =\|Machine:" scripts/sdlc.py scripts/board.html scripts/factory_records.py plugins/factory/scripts/*.py | grep -v "^\s*#" | head -50
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1187:            "plugin's; gate_jobs still bounds the gates admitted by fixed weight at once"
    plugins/factory/scripts/factory.py:1209:    one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more than
    plugins/factory/scripts/factory.py:3591:    and say which blocking ones are still waiting for the person. The ledger is the one place a
    plugins/factory/scripts/factory.py:4348:    - `decide`: a blocking decision in `decisions.md` is waiting for the person (`pending`).
    plugins/factory/scripts/factory.py:5717:    may wait for. A fit gate ahead waiting for cores (`turn` False, `cause` `cpu`) also keeps a
    plugins/factory/scripts/factory.py:5818:# is (R4); only `machine_slots()` removes a dead one (`_clear_dead_holds()`). Each memory reading
    plugins/factory/scripts/factory.py:6258:    in any way, is no pressure (237 R7). The raw reading is left in `_READING` (359 R5)."""
    plugins/factory/scripts/factory.py:6288:        f"{change}: place {place + 1} in line for {what} ({ticket['effective']}; "
    plugins/factory/scripts/factory.py:6331:    each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
    plugins/factory/scripts/factory.py:6338:    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
    plugins/factory/scripts/factory.py:6343:    else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once, and
    plugins/factory/scripts/factory.py:6345:    the pool it never waits on cores (R7) but behind a step ahead of it in line waiting for them,
    plugins/factory/scripts/factory.py:6434:                    print(f"{change}: waiting for memory (the machine reports memory pressure)",
    plugins/factory/scripts/factory.py:6463:                # A step waiting for cores ahead in line is owed them first: its declared cores
    plugins/factory/scripts/factory.py:6468:                    # no step ahead waiting for cores: the first of those has none ahead of it,
    plugins/factory/scripts/factory.py:6483:                        print(f"{change}: waiting for cores ({busy:.1f} of {usable_cores()} in "
    plugins/factory/scripts/factory.py:6498:                    print(f"{change}: waiting for {what} ({_use_text(kind, free, slots, jobs)})",
    plugins/factory/scripts/factory.py:6563:    step ahead in line waiting for cores (`_waiting_cores()`)."""
    plugins/factory/scripts/factory.py:6641:# Admission by measured fit (366): what a step's `(step, level)` has used, from the history every
    plugins/factory/scripts/factory.py:7252:    """Mark change `ident` urgent in the gate queue (309 R7), or take the mark away with `clear`:

### Call 17

Command:
    sed -n 6270,6300p plugins/factory/scripts/factory.py; sed -n 6425,6505p plugins/factory/scripts/factory.py; grep -n "def _use_text" -A22 plugins/factory/scripts/factory.py; grep -n "stayed short\|didn't run" plugins/factory/scripts/factory.py; sed -n 13660,13685p scripts/sdlc.py; sed -n 750,780p scripts/board.html
Exit: 0
Output:
      const by = m.by_admission;
      const admitted = by && m.used ? `; slots by measured fit ${by.fit}, by fixed weight ${by.weight}` : "";
      return h("span", {}, `${m.used} of ${m.slots} slots in use${kinds ? ` (${kinds})` : ""}${admitted} · ${memory}`);
    }

    // The gate queue's strip (309, 355), from `st.gate_queue` and `st.machine` alone: the pool in use
    // (359), while any of it is or any step waits, then each step waiting for the machine's slots in
    // the order freed slots go to it, its kind and weight, its level, the open changes waiting on it,
    // its wait and why. Every node by h().
    function gateQueue(q, m) {
      const waiting = Boolean(q && q.length);
      const line = m && (m.used || waiting) ? machineLine(m) : null;
      if (!waiting && !line) return null;
      return h("div", { class: "queue-strip" }, line,
        waiting ? h("strong", {}, `gate queue: ${q.length}`) : null,
        ...(q || []).map((g, i) => h("span", {},
          `${i + 1}. ${g.change} · ${g.kind} (${plural(g.weight, "slot")}) · ${g.level} · ${plural(g.dependents, "change")} waiting on it · waited ${dur(g.waited)} · ${CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown}`)));
    }

    // The person's open instructions about the queue (434 R9), from `st.instructions` alone: each

### Call 18

Command:
    sed -n 4664,4692p scripts/sdlc.py; grep -n "ROOM_LINE" plugins/factory/scripts/*.py; grep -n "ROOM_LINE.format" -B6 plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
                    ticket = queue[place]
                    if (place, ticket["effective"]) != told:
                        told = (place, ticket["effective"])
                        print(f"{change}: place {place + 1} in line for {what} "
                              f"({ticket['effective']}; {ticket['dependents']} open changes wait on "
                              f"it; waited {int(time.monotonic() - start)}s)", file=sys.stderr,
                              flush=True)  # fmt: skip
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)
            token = <redacted>
    plugins/factory/scripts/factory.py:8734:ROOM_LINE = "{change}: {what} stayed short for {waited}s, so the command didn't run"
    plugins/factory/scripts/factory.py:8738:    + re.escape(ROOM_LINE)
    plugins/factory/scripts/factory.py:9200:        print(ROOM_LINE.format(change=change, what=what, waited=f"{e.waited:g}"),
    9194-                )  # fmt: skip
    9195-            except OSError as e:
    9196-                print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
    9197-                return 127
    9198-    except SlotWaitExpired as e:
    9199-        what = ROOM_WHAT[1] if isinstance(e, MemoryWaitExpired) else ROOM_WHAT[0]
    9200:        print(ROOM_LINE.format(change=change, what=what, waited=f"{e.waited:g}"),

### Call 19

Command:
    grep -rn "slots by measured fit\|MACHINE.md\|ROOM_WHAT =" tests/ plugins/factory/scripts/factory.py | head; grep -n "def _slots_text" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_gate_queue.py:954:    assert "by_admission" in line and "slots by measured fit" in line and "by fixed weight" in line
    tests/test_gate_queue.py:970:                    "slots by measured fit 2, by fixed weight 1"), line  # fmt: skip
    plugins/factory/scripts/factory.py:8735:ROOM_WHAT = ("the machine's slots", "memory")
    6267:def _slots_text(kind: str, need: int) -> str:
    6268-    """What a step of `kind` waits for, in words: `a gate slot`, `7 gate slots`, `an agent slot`."""
    6269-    if need == 1:
    6270-        return f"{'an' if kind[0] in 'aeiou' else 'a'} {kind} slot"
    6271-    return f"{need} {kind} slots"
    6272-
    6273-

### Call 20

Command:
    sed -n 935,975p tests/test_gate_queue.py; grep -rn "Machine: " tests/*.py | head -5
Exit: 0
Output:
        fds = _live_holds(root, HELD)
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
        slots = sdlc.machine_use(root)["slots"]
        assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
                        "slots by measured fit 2, by fixed weight 1"), line  # fmt: skip


    def test_status_prints_no_machine_line_with_nothing_held(tmp_path, capsys, monkeypatch) -> None:
        """366 R13: with no live hold, `status` prints no machine line; a dead hold is no hold."""
        root = _change(tmp_path)
    tests/test_archive.py:3096:    text = re.sub(r"(Sdlc-Machine: )[^\"\n]*", r"\1<machine>", text)
    tests/test_archive.py:3420:    assert line == ["Sdlc-Machine: cores=8 arch=arm64"] and rest == whole
    tests/test_gate_queue.py:969:    assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
    tests/test_metrics.py:2790:        "Close 001-reopen-drafts\n\nSdlc-Machine: cores=8 mem_gb=16 arch=arm64 class=01234567"
    tests/test_metrics.py:2800:    assert full == f"Sdlc-Machine: cores=8 mem_gb=16 arch=arm64 class={cls}"

### Call 21

Command:
    grep -rln "_stalled_changes\|\"changes\"\]\|stalled_of" tests/ ; grep -rn "def test.*stall" tests/ | head -20
Exit: 0
Output:
    tests/test_retro_hosts.py:276:def test_a_host_repo_never_reads_hosts(tmp_path: Path, installs) -> None:
    tests/test_retro_hosts.py:287:def test_no_host_list_is_unmeasured(tmp_path: Path, monkeypatch, installs) -> None:
    tests/test_retro_hosts.py:563:def test_discovery_counts_unlisted_installs(tmp_path: Path, monkeypatch) -> None:
    tests/test_retro_hosts.py:722:def test_hosts_command_outside_the_plugin_reads_nothing(tmp_path: Path, capsys, installs):
    tests/test_setup_lifecycle.py:613:def test_uninstall_leaves_the_pre_setup_tree(bare: Path, plugin: Path) -> None:
    tests/test_setup_lifecycle.py:631:def test_uninstall_lists_the_context_lines_naming_the_plugin(bare: Path, plugin, capsys) -> None:
    tests/test_setup_lifecycle.py:660:def test_uninstall_takes_setup_s_attribution_and_leaves_one_it_didn_t_write(
    tests/test_setup_lifecycle.py:687:def test_uninstall_removes_a_settings_file_setup_created_once_empty(repo, plugin) -> None:
    tests/test_setup_lifecycle.py:704:def test_uninstall_removes_the_ask_rule_setup_wrote(repo, plugin) -> None:
    tests/test_setup_lifecycle.py:719:def test_uninstall_keeps_a_preexisting_ignore_line(repo: Path, plugin: Path) -> None:
    tests/test_setup_lifecycle.py:726:def test_uninstall_without_a_manifest_leaves_the_ignore_line(repo: Path, plugin: Path) -> None:
    tests/test_setup_lifecycle.py:736:def test_uninstall_leaves_what_git_doesnt_hold(repo: Path, plugin: Path) -> None:
    tests/test_setup_lifecycle.py:745:def test_uninstall_never_removes_the_change_folder_under_sdlc(repo: Path, plugin: Path) -> None:
    tests/test_setup_lifecycle.py:782:def test_uninstall_refuses_open_change(repo: Path, plugin: Path, capsys) -> None:
    tests/test_setup_lifecycle.py:789:def test_uninstall_refuses_worktree(repo: Path, plugin: Path, capsys) -> None:
    tests/test_setup_lifecycle.py:796:def test_uninstall_refuses_unclosed_shipped(repo: Path, plugin: Path, capsys) -> None:
    tests/test_setup_lifecycle.py:803:def test_uninstall_refuses_uncommitted(repo: Path, plugin: Path, capsys) -> None:
    tests/test_setup_lifecycle.py:967:def test_uninstall_keeps_other_settings_text_as_written(repo: Path, plugin: Path) -> None:
    tests/test_setup_lifecycle.py:974:def test_uninstall_removes_the_settings_file_setup_created(repo: Path, plugin: Path) -> None:
    tests/test_machine.py:3407:def test_on_linux_cpu_pressure_says_stalled(tmp_path, monkeypatch, avg10, stalled) -> None:

### Call 22

Command:
    grep -n "^def \|^from\|^import\|^[A-Z_]* =" tests/test_stalled.py | head -60
Exit: 0
Output:
    19:from test_factory_sweep import HOLD_LOCK, SCRIPTS, _age, _args, _folder
    22:NOW = "2020-01-01T12:00:00Z"
    25:def _stamp(minutes_ago: float, now: str = NOW) -> str:
    30:def _rec(**over) -> dict:
    45:def test_stalled_of_names_the_step_and_its_command() -> None:
    53:def test_stalled_of_only_at_build(stage) -> None:
    57:def test_stalled_of_only_a_factory_run() -> None:
    61:def test_stalled_of_needs_an_owed_record() -> None:
    66:def test_stalled_of_only_the_supervisors_step(owed) -> None:
    71:def test_stalled_of_never_a_live_or_unknown_step(live) -> None:
    75:def test_stalled_of_only_past_the_minutes() -> None:
    87:def test_autopilot_changes_are_not_stalled_while_its_loop_runs(tmp_path) -> None:
    105:def _holding(lock: Path) -> subprocess.Popen:
    117:def test_column_puts_a_stalled_change_in_stalled() -> None:
    127:def _stalled_repo(tmp_path: Path, capsys) -> Path:
    138:def test_status_prints_a_stalled_section(tmp_path, capsys) -> None:
    150:def test_status_json_has_stalled(tmp_path, capsys) -> None:
    161:def test_board_state_carries_stalled(tmp_path, capsys) -> None:
    174:def _tree(*dirs: Path) -> dict[str, tuple[bytes, int]]:
    184:def test_status_reading_writes_nothing(tmp_path, capsys) -> None:

### Call 23

Command:
    sed -n 120,175p tests/test_stalled.py; sed -n 455,475p scripts/board.py
Exit: 0
Output:
            "artifacts": rec["artifacts"],
            "unfilled": read("its artifacts", lambda: [
                n for n in rec["artifacts"] if sdlc.is_unfilled(folder / n)
            ], []),
            "open_questions": rec["open_questions"],
            "undone": [i["text"] for i in read("notes.md", lambda: sdlc.open_items(folder), [])],
            "findings": counts,
            "checks": len(read("checks.md", lambda: sdlc.acceptance(folder), {"checks": []})["checks"]),
            "behind": read("the base branch", lambda: sdlc.behind_trunk(home, name, trunk), None),
            "touched_ago": None if touched is None else round(now - touched),
            "issue": f"{issues}{int(rec['id'])}" if issues else None,
            "files": read("the folder", lambda: _files(folder), []),
            "mode": "factory" if (folder / "runs").is_dir() else "manual",
            "rebasing": rebasing,
            # Opened with no person's yes (216): the page marks autopilot's.
            "opened_by": rec.get("opened_by"),
        }  # fmt: skip
        if entry["mode"] == "manual" or rec["stage"] == "test":
            # The record a gate run by hand left (`sdlc.py gate`); a factory run's gate is its own
            # while it builds, and at `test` the hand gate clears the approver's `gate` reasons.

### Call 24

Command:
    sed -n 1150,1170p tests/test_factory_gate.py; sed -n 1,40p tests/test_prompts.py; grep -n "^def \|^from\|^import" tests/factory_helpers.py | head -50
Exit: 0
Output:
    202:def _main_moves(root: Path, *names: str) -> None:
    215:def _verdicts(root, capsys, head=None) -> dict:
    222:def _record(root, capsys, head: str) -> tuple[int, dict]:
    226:def _head(root: Path) -> str:
    236:def _touch(root: Path, path: str) -> None:
    241:def _report(root: Path, n: int, text: str) -> None:
    251:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    266:def _on_main(root: Path, factory_toml: str) -> None:
    279:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    291:def _gate(root, capsys) -> tuple[int, dict]:
    295:def _fixed(root: Path, n: int = 1) -> None:
    305:def _step(root: Path) -> Path:
    309:def _fields(root: Path) -> dict:
    323:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    333:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    343:def _commit_on_main(root: Path, name: str, text: str) -> None:
    349:def _files(folder: Path) -> dict[str, bytes]:
    372:def _tier1_run(
    387:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    444:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 25

Command:
    uv run --group dev pytest -q tests/test_prompt_paths.py 2>&1 | tail -5
Exit: 0
Output:
    E   ImportError: cannot import name 'slug_holding' from 'factory_helpers' (<path-to-clone>/.claude/worktrees/443-sweep-prompt-assertions-and-two-nits/tests/factory_helpers.py)
    =========================== short test summary info ============================
    ERROR tests/test_prompt_paths.py
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.83s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_prompt_paths.py 2>&1 | tail -15
Exit: 0
Output:
                f"{path.name}:{line}: {word!r} not in {right}"
                for path in sorted(TESTS.glob("test_*.py"))
                for line, word, right in _guards(path)
                if "unpathed(" not in right
            ]
    >       assert exposed == []
    E       assert ["test_factor...seen['args']"] == []
    E
    E         Left contains 6 more items, first extra item: "test_factory_decisions.py:2346: '2026-12-10-1' not in prompt.split('These open nits', 1)[1]"
    E         Use -v to get more diff

    tests/test_prompt_paths.py:82: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompt_paths.py::test_no_prompt_assertion_guards_a_word_a_slug_can_hold
    1 failed, 2 passed in 1.27s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_prompt_paths.py::test_no_prompt_assertion_guards_a_word_a_slug_can_hold -vv 2>&1 | grep "^E  .*not in" 
Exit: 0
Output:
    E         Left contains 6 more items, first extra item: "test_factory_decisions.py:2346: '2026-12-10-1' not in prompt.split('These open nits', 1)[1]"
    E         +     "test_factory_decisions.py:2346: '2026-12-10-1' not in prompt.split('These "...

### Call 28

Command:
    uv run --group dev python -c "
    import sys; sys.path.insert(0,'tests')
    from pathlib import Path
    import test_prompt_paths as t
    for p in sorted(Path('tests').glob('test_*.py')):
        for g in t._guards(p): print(p.name, g)
    "
Exit: 0
Output:
    test_factory_decisions.py (2346, '2026-12-10-1', "prompt.split('These open nits', 1)[1]")
    test_factory_decisions.py (2347, '2026-12-10-3', 'prompt')
    test_factory_decisions.py (2361, '2026-12-10-2', 'prompt')
    test_factory_seed.py (1788, '2026-12-10-2', "prompt.split('These open nits', 1)[1]")
    test_machine.py (1687, 'sdlc-factory-gate-hold-', "seen.read_text(encoding='utf-8')")
    test_push.py (372, '--force', "seen['args']")

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    s = s.replace("    sdlc,\n)\n", "    sdlc,\n    slug_holding,\n    unpathed,\n)\n", 1)
    old1 = '''def test_the_spec_prompt_offers_the_nits_on_the_intents_paths(tmp_path, capsys, claude) -> None:
        """371 R10: a first spec draft is told the open nits on the intent's paths, leaving out those
        the intent names; a recheck is not."""
        root = _offering(tmp_path)
    '''
    new1 = '''def test_the_spec_prompt_offers_the_nits_on_the_intents_paths(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """371 R10: a first spec draft is told the open nits on the intent's paths, leaving out those
        the intent names; a recheck is not. Its slug holding the ids changes nothing (443)."""
        root = _offering(tmp_path)
        slug_holding(monkeypatch, NAMED_NIT, ELSEWHERE_NIT)
    '''
    assert old1 in s; s = s.replace(old1, new1)
    old = '''    assert NAMED_NIT not in prompt.split("These open nits", 1)[1]
        assert ELSEWHERE_NIT not in prompt
    '''
    new = '''    assert NAMED_NIT not in unpathed(prompt).split("These open nits", 1)[1]
        assert ELSEWHERE_NIT not in unpathed(prompt)
    '''
    assert old in s; s = s.replace(old, new)
    old2 = '''    """371 R10: under autopilot the spec-writer is offered no nit: autopilot takes none unasked."""
        root = _offering(tmp_path)
    '''
    new2 = '''    """371 R10: under autopilot the spec-writer is offered no nit: autopilot takes none unasked.
        Its slug holding the id changes nothing (443)."""
        root = _offering(tmp_path)
        slug_holding(monkeypatch, OFFERED_NIT)
    '''
    assert old2 in s; s = s.replace(old2, new2)
    old3 = '    assert "These open nits" not in prompt and OFFERED_NIT not in prompt\n'
    new3 = '    assert "These open nits" not in prompt and OFFERED_NIT not in unpathed(prompt)\n'
    assert old3 in s; s = s.replace(old3, new3)
    p.write_text(s)

    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    s = s.replace("from factory_helpers import FACTORY_PY, ROOT, _git, _run, factory, needs_uv, sdlc\n",
     "from factory_helpers import (\n    FACTORY_PY,\n    ROOT,\n    _git,\n    _run,\n    factory,\n    needs_uv,\n    sdlc,\n    slug_holding,\n    unpathed,\n)\n", 1)
    old = '''    the group's own left out; a revision is not."""
        root, folder = _offer_seeded(tmp_path, capsys, 2)
    '''
    new = '''    the group's own left out; a revision is not. Its slug holding the id changes nothing (443)."""
        root, folder = _offer_seeded(tmp_path, capsys, 2)
        slug_holding(monkeypatch, N_FILE)
    '''
    assert old in s; s = s.replace(old, new)
    old = '    assert N_FILE not in prompt.split("These open nits", 1)[1], "the group\'s own nit"\n'
    new = '    assert N_FILE not in unpathed(prompt).split("These open nits", 1)[1], "the group\'s own nit"\n'
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^from factory_helpers\|^import\|^from" tests/test_land.py | head; sed -n 4130,4135p tests/test_land.py
Exit: 0
Output:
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
        monkeypatch.setattr(factory, "_claude", fake)
        return calls


    @needs_uv
    def test_a_landing_review_reads_the_change_from_its_rounds_own_base(tmp_path, capsys) -> None:

### Call 30

Command:
    sed -n 20,60p tests/test_land.py | grep -n "factory\|import"
Exit: 0
Output:
    1:import sys
    2:from pathlib import Path
    4:import in_process
    5:import intents
    6:import pytest
    7:from factory_helpers import _recorded, git_calls, said_calls
    8:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    9:from train_driver import drive_train
    15:    spec = importlib.util.spec_from_file_location(name, path)
    16:    mod = importlib.util.module_from_spec(spec)
    21:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    25:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    32:        in_process.in_process(monkeypatch, factory, sdlc)

### Call 31

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompt_paths.py tests/test_factory_decisions.py::test_the_spec_prompt_offers_the_nits_on_the_intents_paths tests/test_factory_decisions.py::test_an_autopilot_spec_prompt_offers_no_nits tests/test_factory_seed.py::test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths 2>&1 | tail -3
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 4.93s

### Call 32

Command:
    sed -n 1,40p tests/test_gate_queue.py | grep -n "import\|^ROOT\|^[A-Z]"; grep -n "def _live_holds\|def _status" -A14 tests/test_gate_queue.py; sed -n 925,938p tests/test_gate_queue.py
Exit: 0
Output:
    927-        assert factory._try_lock(fd)
    928-    return fds
    929-
    930-
    931-HELD = {
    932-    "1-a": {"change": "008-x", "kind": "gate", "step": "gate", "weight": 2, "slots": [0, 1],
    933-            "since": 1.0, "admitted": "fit", "cores": 2.0},
            fd = os.open(where / factory.HOLD_LOCK.format(token), os.O_RDWR | os.O_CREAT)
            fds.append(fd)
            assert factory._try_lock(fd)
        return fds


    HELD = {
        "1-a": {"change": "008-x", "kind": "gate", "step": "gate", "weight": 2, "slots": [0, 1],
                "since": 1.0, "admitted": "fit", "cores": 2.0},
        # An older writer's hold, with neither field: by weight.
        "1-b": {"change": "010-y", "kind": "agent", "step": "agent", "weight": 1, "slots": [3],
                "since": 1.0},
    }  # fmt: skip

### Call 33

Command:
    uv run --group dev python -c "
    import sys; sys.path.insert(0,'tests')
    from factory_helpers import factory
    for j in range(1,10): print(j, factory.slot_range('agent',10,j))
    "
Exit: 0
Output:
    1 range(6, 10)
    2 range(2, 10)
    3 range(1, 10)
    4 range(0, 10)
    5 range(0, 10)
    6 range(0, 10)
    7 range(0, 10)
    8 range(0, 10)
    9 range(0, 10)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Output:
    E       AssertionError: ■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0
    E       assert '\n■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0\n' in "# How the factory shares the machine\n\nThis page explains how parallel changes share one machine, for someone new to...to a pool
    1 failed in 0.37s

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/MACHINE.md")
    s = p.read_text()
    reps = [
    ("1 of 10 slots in use (agent 1); by measured fit 1, by fixed weight 0 · memory: no pressure at …",
     "1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0 · memory: no pressure at …"),
    ("- `by measured fit … by fixed weight …` gives the same slots by how each step was admitted.",
     "- `slots by measured fit … by fixed weight …` gives the same slots by how each step was\n  admitted."),
    ("■ Machine: 1 of 10 slots in use (agent 1); by measured fit 1, by fixed weight 0",
     "■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0"),
    ("""- `NNN-slug: waiting for cores (9.5 of 10 in use, this step needs 2.0)`: cores. Here
      `in use` means busy as the admission path computes it, including owed cores, not booked slots.
    """,
    """- `NNN-slug: waiting for cores (9.5 of 10 in use, this step needs 2.0)`: cores. Here
      `in use` means busy as the admission path computes it, including owed cores, not booked slots.
      On Linux, while CPU pressure says the CPU is stalled, it ends `; CPU is stalled)`.
    - `NNN-slug: no CPU reading now, so this step waits on its fixed weight: 7 gate slots`: a step
      admitted by measured fit that finds no CPU reading waits on its fixed weight from then on.
    """),
    ("""  its place, printed again whenever the place or the level changes.
    """,
    """  its place, printed again whenever the place or the level changes.

    A gate run by hand (`sdlc.py gate`) prints the slots and memory lines with how long it will wait
    added, like `NNN-slug: waiting for 7 gate slots (9 of 10 in use), up to 30 minutes`.
    """),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "def _wait_text" -A10 scripts/sdlc.py; grep -n "^SLOT_WAIT\|^HAND_WAIT\|wait = " scripts/sdlc.py | head
Exit: 0
Output:
    4258:def _wait_text(seconds: float) -> str:
    4259-    return f"{seconds / 60:g} minutes" if seconds >= 60 else f"{seconds:g} seconds"
    4260-
    4261-
    4262-def _slot_unlock(fd: int) -> None:
    4263-    """`factory.py`'s `_unlock()`: let go of a slot or ticket lock on `fd`, which stays open, so a
    4264-    gate waiting its turn can let a slot go and try it again on the same descriptor (309)."""
    4265-    if os.name == "nt":
    4266-        closing._unlock(fd)
    4267-        return
    4268-    import fcntl
    3974:SLOT_WAIT = GATE_TIMEOUT

### Call 36

Command:
    grep -n "^GATE_TIMEOUT" scripts/sdlc.py; grep -n "wait=\|wait: float" scripts/sdlc.py | sed -n 1,10p; grep -n "no CPU reading now" plugins/factory/scripts/factory.py
Exit: 0
Output:
    3889:GATE_TIMEOUT = 30 * 60
    4614:    home: Path, machine: dict, change: str, wait: float
    6459:                    print(f"{change}: no CPU reading now, so this step waits on its fixed "

### Call 37

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    E       assert '": waiting for memory (the machine reports memory pressure)"' in '#!/usr/bin/env python3\n# /// script\n# requires-python = ">=3.11"\n# dependencies = []\n# ///\n"""factory — the mech...       _record_owed(root, ident, " ".j
    1 failed in 0.39s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    1 passed in 0.35s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_stalled.py::test_status_json_and_the_board_read_mode_as_status_does 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    E       AttributeError: module 'sdlc_for_factory' has no attribute 'run_mode'
    1 failed in 0.49s

### Call 40

Command:
    uv run --group dev ruff format scripts/sdlc.py scripts/board.py tests/test_stalled.py tests/test_gate_queue.py tests/test_prompt_paths.py tests/factory_helpers.py tests/test_factory_decisions.py tests/test_factory_seed.py && git diff --stat
Exit: 0
Output:
    2 files reformatted, 6 files left unchanged
     plugins/factory/MACHINE.md      | 13 ++++++++++---
     scripts/board.py                |  2 +-
     scripts/sdlc.py                 | 16 +++++++++++++---
     tests/factory_helpers.py        | 17 +++++++++++++++++
     tests/test_factory_decisions.py | 19 +++++++++++++------
     tests/test_factory_seed.py      | 17 ++++++++++++++---
     tests/test_gate_queue.py        | 40 ++++++++++++++++++++++++++++++++++++++++
     tests/test_stalled.py           | 26 ++++++++++++++++++++++++++
     8 files changed, 134 insertions(+), 16 deletions(-)
    [This command modified 2 files you've previously read: scripts/sdlc.py, tests/test_gate_queue.py. Call Read before editing.]

### Call 41

Command:
    uv run --group dev pytest -q tests/test_prompt_paths.py tests/test_factory_decisions.py::test_the_spec_prompt_offers_the_nits_on_the_intents_paths tests/test_factory_decisions.py::test_an_autopilot_spec_prompt_offers_no_nits tests/test_factory_seed.py::test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_stalled.py
Exit: 1
Output:
            assert readings() == (False, False, False)
            for path in (Path(sdlc.__file__), Path(sdlc.__file__).parent / "board.py"):
                text = path.read_text(encoding="utf-8")
    >           assert '"factory" if (folder / "runs").is_dir()' not in text, path.name
    E           AssertionError: sdlc.py
    E           assert '"factory" i...s").is_dir()' not in '#!/usr/bin/...it(main())\n'
    E
    E             '"factory" if (folder / "runs").is_dir()' is contained here:
    E                  return "factory" if (folder / "runs").is_dir() else "manual"
    E
    E
    E               def stalled_of(rec: dict) -> dict | None:
    E                   """A factory change left idle at a step only its supervisor takes (435 R9), from fields...
    E
    E             ...Full output truncated (6563 lines hidden), use '-vv' to show

    tests/test_stalled.py:194: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_stalled.py::test_status_json_and_the_board_read_mode_as_status_does
    1 failed, 25 passed in 7.66s

### Call 42

Command:
    grep -n 'is_dir()' tests/test_stalled.py | tail -3
Exit: 0
Output:
    194:        assert '"factory" if (folder / "runs").is_dir()' not in text, path.name

### Call 43

Command:
    uv run --group dev pytest -q tests/test_prompt_paths.py tests/test_factory_decisions.py::test_the_spec_prompt_offers_the_nits_on_the_intents_paths tests/test_factory_decisions.py::test_an_autopilot_spec_prompt_offers_no_nits tests/test_factory_seed.py::test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_stalled.py
Exit: 0
Output:
    ..........................                                               [100%]
    26 passed in 7.42s

### Call 44

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    409 files already formatted

### Call 45

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 443
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/443-sweep-prompt-assertions-and-two-nits/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it r

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

