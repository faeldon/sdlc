# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c9801e7a-6bac-40d3-b8ef-bdf53382be57
Task: build

### Call 1

Command:
    ls .sdlc/work/276-stop-on-agent-ledger-edit && cat .sdlc/work/276-stop-on-agent-ledger-edit/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Approach

    - Around each `factory.py agent` session (`plugins/factory/scripts/factory.py`), hash both files
      before and after, and record a stop on a change, as the evidence check records its own.
    - Each script write to either file updates the recorded hash.
    - Tests in `tests/test_factory*.py`.

    ## Constraints

    - Agents that judge have no Write; this guards the builder and the resolver, which do.
    - `verdicts` decides from the run's own records.

    ## Open questions

    - Is the supervisor's own `Edit` of `decisions.md` (recording an answer) seen as the run's, or
      should every answer go through a script command first?
    ?? .sdlc/work/276-stop-on-agent-ledger-edit/
    20cf969 A round after a person's answer reviews what the answer changed
    c09bec0 Close 254-stopped-run-assumed-decisions
    1355b84 A stopped factory change shipped by hand shows its assumed decisions

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py && ls tests | grep -i factory && ls -R .sdlc/work/276-stop-on-agent-ledger-edit/runs && grep -n "^def \|^@command\|^def cmd_" plugins/factory/scripts/factory.py | head -400
Exit: 0
Output:
    8245:@command(
    8251:def cli_slice(root: Path, args) -> int:
    8264:def _load_landing():
    8280:def _load_run_state():
    8296:def _load_autopilot():
    8312:@command(
    8330:def cli_autopilot(root: Path, args) -> int:
    8336:@command(
    8341:def cli_land_check(root: Path, args) -> int:
    8345:@command(
    8352:def cli_land(root: Path, args) -> int:
    8360:@command(
    8370:def cli_resolve(root: Path, args) -> int:
    8374:@command(
    8385:def cli_train(root: Path, args) -> int:
    8391:@command(
    8397:def cli_land_verdicts(root: Path, args) -> int:
    8401:@command(
    8411:def cli_land_fix(root: Path, args) -> int:
    8415:def main() -> int:

### Call 3

Command:
    sed -n 6663,6870p plugins/factory/scripts/factory.py
Exit: 0
Output:
        "run one agent session for a step, and file its reply",
        arg("id", nargs="?", help="the change; none for autopilot's wave and intent"),
        arg("--task", choices=[*TASKS, *AUTOPILOT_TASKS], required=True),
        arg("--seed", help="the seed an intent is drafted for, for --task intent"),
        arg("--role", choices=[*REVIEWERS, "builder", "approver", "arbiter", "resolver"]),
        arg("--decision", help="the decided ledger id, for --task decided"),
        arg("--revise", help="the person's revision in decisions.md (R1), for spec"),
        arg("--recheck", action="store_true", help="send a spec draft back once"),
    )
    def cli_agent(root: Path, args) -> int:
        if args.task in AUTOPILOT_TASKS:
            if args.id:
                raise UsageError(f"--task {args.task} is autopilot's, about no change: drop the id")
            return cmd_autopilot_agent(root, args.task, args.seed)
        if not args.id:
            raise UsageError(f"--task {args.task} needs the change's id")
        return cmd_agent(root, args.id, args.task, args.role, args.decision, args.revise, args.recheck)


    def policy_doc(root: Path) -> str:

### Call 4

Command:
    sed -n 3617,3715p plugins/factory/scripts/factory.py && grep -n "def \|parked\|PARKED\|MENDED" plugins/factory/scripts/run_state.py | head -80
Exit: 0
Output:
    40:def _untouched(root: Path, change: str, changed: list[str]) -> bool:
    48:def settled(rounds: list[dict], before: int) -> list[str]:
    64:def decision_preamble(folder: Path) -> bool:
    70:def uncarried_text(ident: str, why: str) -> str:
    75:def uncarried(
    109:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    124:def loop_state(
    183:    out["parked"] = park
    252:            else "parked" if set(problems) <= parks
    278:        out["next"], out["round"] = "parked", built
    313:def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    334:def park_problem(park: dict) -> str:
    337:        f"parked past its deadline {park['deadline']}: {park['resource']} is still held by "
    342:def _park_state(
    350:    path = folder / factory.PARKED
    353:    rel = factory.PARKED.as_posix()
    367:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    394:def cheap_nits(r: dict) -> list[tuple[str, str]]:
    405:def read_gate(folder: Path, n: int) -> dict | None:
    411:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:

### Call 5

Command:
    sed -n 1,40p plugins/factory/scripts/run_state.py && sed -n 124,370p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        if not path.is_file():
            return None, None, False
        rel = factory.PARKED.as_posix()
        try:
            park = factory.read_park(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            park = None
        if park is None or not factory.vouched(root, folder, path):
            return None, f"{rel} isn't a park record the script wrote: remove it, then rerun", False
        if park["round"] != built or not waiting:
            return None, None, True
        park = factory.capped_park(park, cfg)
        park["expired"] = now >= factory._stamp_time(park["deadline"])
        return park, park_problem(park) if park["expired"] else None, False


    def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
        """Why the last round ends the run's rework with rounds still left, from round files alone:
        `stuck`, each `role: change` its arbiter kept that it kept in the round before too, when that
        round is in this run (at or after `first`, so a restart or an upgrade starts fresh); and

### Call 6

Command:
    sed -n 1257,1290p plugins/factory/scripts/factory.py; grep -n "^PARKED\|^MENDED\|^STOPPED\|^EVIDENCE_ROLES\|^RUNS_THE_CHANGE" plugins/factory/scripts/factory.py; sed -n 4090,4160p plugins/factory/scripts/factory.py; grep -n "problem" plugins/factory/skills/build/SKILL.md | head -20; grep -n "loop_state\|PARKED\|STOPPED" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
            except ValueError:
                continue
        return False


    # The ledger's other row: what a change's intent said it closes (`closes:`, as text) when a run
    # started on it, `{"change", "closes"}`. With no `record` or `sha256` it never vouches for a
    # record. Appended by `record_closes()` before any agent runs and never rewritten, so a build
    # that edits its own intent can add an issue to what the change closes, never drop one (219).
    # The factory's alone: core never reads it.


    def _closes_line(change: str, value: str) -> str:
    37:reaches a decision, runs out of rounds, or hits a problem.
    227:run is stopped, its problems and the way on, for the board and `/sdlc:status`; `build/round-<N>.files` by
    316:`run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
    317:the next step for that change. A `problem` is a stop, reported for that change alone.
    494:   - **`stop`**: report its `problems` for the change, and leave it. It stays at `stage: build`,
    520:     The reading that stopped wrote `runs/stopped.md`: its problems word for word, and the way on
    3355:    # Kept apart as they're added, by the role that mends each, as `loop_state()` keeps them: a

### Call 7

Command:
    grep -n "^tools\|^disallowed\|^name" plugins/factory/agents/*.md; grep -n "^TASK_ROLE\|^RESUMES\|^TASKS\|^LAND_TASKS" -A6 plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    5583-    "train-resolve": "resolver", "land-fix": "builder", "land-arbitrate": "arbiter",
    5584-    "land-checks": "approver",
    5585-}  # fmt: skip
    5586-# Each task's purpose, but those `purpose_of()` reads from the round (`ROUND_PURPOSE`).
    --
    5598:LAND_TASKS = (
    5599-    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    5600-    "land-checks",
    5601-)  # fmt: skip
    5602-# The step `verdicts` must name for a task to run, so no step is taken out of turn.
    5603-TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    5604-             "rework": "rework", "approve": "approve"}  # fmt: skip
    --
    5607:RESUMES = ("fix", "rework", "decided", "mend", "resolve", "land-fix")
    5608-# The mends `agent` has filed, `<role> <round>` a line: the record that holds each to once a round.
    5609-MENDED = Path("runs") / "mended"
    5610-# The names a record from before the verifier became the arbiter holds, each read as the name it
    5611-# has now: a role (`costs.jsonl`'s `role`, `runs/<role>.sessions`, `runs/mended`), a build step
    5612-# (`STEP:`) or a landing step. It reads history, so it stays for good, and only readers apply it;
    5613-# never to `verified.md`, a reviewer's role or `[models]`. `sdlc`'s `factory_records.py` keeps a

### Call 8

Command:
    sed -n 300,330p plugins/factory/skills/build/SKILL.md; grep -n "decisions [0-9N<]\|factory.py decisions\|factory.py\"* decisions" plugins/factory/skills/*/SKILL.md plugins/factory/scripts/autopilot.py | head -20
Exit: 0
Output:
    It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    which reads the park as it stands. Every `factory.py agent` call below runs with
    `run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
    the next step for that change. A `problem` is a stop, reported for that change alone.

    1. **Build.**

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task build
       ```

       The builder's session is resumed for every later step it takes (a rework, a decision's
       answer, a mend), with its context. **Where every builder report goes** decides what gets
       reviewed, and `factory.py` keeps the rule: `build/round-<R+1>.md`, where `<R>` is the highest
       review round so far, whether the report came from a rework or from the person's answer to a
       decision; only a report from before any review of its round is added to the end of the existing
       file.
    plugins/factory/skills/build/SKILL.md:14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions *)'
    plugins/factory/skills/build/SKILL.md:56:line instead of guessing, and `factory.py decisions` gathers every one into the change's ledger,
    plugins/factory/skills/build/SKILL.md:342:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions <NNN> && \

### Call 9

Command:
    sed -n 330,420p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D1>
         ```

         Never answer a decision yourself, and never tick one the person didn't answer.

         **An answer that upgrades the change.** When the person chooses, or types, that a Tier 1
         change should become Tier 2 (an agent offers it as `upgrade to Tier 2`), write their answer
         starting with exactly those words, `→ decided: upgrade to Tier 2: <their words, if any>`, and
         run no `decided` for it, nor for any other line answered in the same dialog: the next
         `verdicts` names `upgrade`, and the builder resumed after the spec is told every decided line.
         Only the person's answer upgrades a change, never an agent's question or your reading of it.

         **An answer that moves a requirement.** When the person chooses, or types, that a Tier 2
         requirement the factory can't check goes to Verification (a builder offers it as `move R<n>
         to Verification`), write their answer starting with exactly those words, `→ decided: move
         R<n> to Verification: <their words, if any>`, and run no `decided` yet: the next `verdicts`
         names `move`. Only the person's answer moves a requirement, never an agent's question or your
         reading of it, and you never edit `spec.md` yourself.

### Call 10

Command:
    grep -n "^def \|problems = \|problems +=\|problems.append" plugins/factory/scripts/landing.py | sed -n 1,200p | grep -n "land_state\|verdicts\|problems" | head -30
Exit: 0
Output:
    108:2682:    put_back, problems = [], []
    109:2687:            problems.append(f"{name}'s worktree is gone")
    110:2692:            problems.append(f"couldn't put {name} back: {why}")
    111:2697:                problems.append(f"{name}: {problem}")
    126:3316:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    128:3354:    reviews, problems = {}, []
    129:3366:            problems.append(problem)
    130:3377:            problems += found
    131:3383:    problems += wrong
    132:3394:            problems.append(
    133:3402:        problems.append(
    134:3410:        problems.append(

### Call 11

Command:
    sed -n 3316,3437p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if problems and set(problems) <= every:
            out["next"], out["mend"] = "mend", [role for role, found in mendable.items() if found]
        elif problems:
            out["next"] = "stop"
        elif gate and gate["current"] is None:
            out["next"] = "gate"
        elif accept is None:
            out["next"] = "accept"
        elif missing:
            out["next"] = "review"
        elif asks and verified is None:
            out["next"] = "arbitrate"
        elif verified and verified["kept"]:
            out["next"], out["problems"] = (
                "stop",
                [f"the landing review kept {len(verified['kept'])} change(s): ship it by hand"],
            )
        else:
            out["next"] = "pass"
        return out

### Call 12

Command:
    grep -n "_claude\b\|def fake\|monkeypatch.setattr(factory, \"_claude\"" tests/test_factory_agent.py | head -20; grep -n "^def " tests/factory_helpers.py | head -60; grep -rn "parked.md\|runs/mended" plugins/factory/README.md docs/*.md | head
Exit: 0
Output:
    170:def _report(root: Path, n: int, text: str) -> None:
    180:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    195:def _on_main(root: Path, factory_toml: str) -> None:
    208:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    220:def _gate(root, capsys) -> tuple[int, dict]:
    224:def _fixed(root: Path, n: int = 1) -> None:
    233:def _step(root: Path) -> Path:
    237:def _fields(root: Path) -> dict:
    251:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    261:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    271:def _commit_on_main(root: Path, name: str, text: str) -> None:
    277:def _files(folder: Path) -> dict[str, bytes]:
    300:def _tier1_run(
    315:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    372:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
    plugins/factory/README.md:218:  minutes). The gate then records no attempt and **parks** the change in `runs/parked.md`: what is
    plugins/factory/README.md:474:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    docs/RETRO-SCORECARD.md:280:- **Where:** `runs/stopped.md`, looks in `decisions.md`, `runs/mended`.
    docs/REFERENCE.md:702:(`runs/parked.md`, the factory's `[park]`, above) stays under Building with a `⏸ parked on
    docs/REFERENCE.md:1461:`decisions.md` and `runs/mended`), never from a trailer, so it counts every factory change in the

### Call 13

Command:
    sed -n 640,760p tests/test_factory_agent.py; sed -n 455,500p plugins/factory/README.md; sed -n 1,90p tests/factory_helpers.py
Exit: 0
Output:
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        _git(root, "checkout", "-q", "-b", branch)
        folder = root / ".sdlc" / "work" / NAME
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
        for artifact in ("spec.md", "plan.md"):
            (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
        return root


    def _run(capsys, fn, *args) -> tuple[int, dict]:
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)


    def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
        folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
        folder.mkdir(parents=True, exist_ok=True)
        body = "".join(f"- CHANGE: {c}\n" for c in changes)

### Call 14

Command:
    cat templates/plan.md; grep -n "test_write_spec\|def test.*move\b\|cmd_move\|cmd_write_spec" tests/test_factory*.py | head
Exit: 0
Output:
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    tests/test_factory_agent.py:890:def test_write_spec_copies_the_draft_byte_for_byte(tmp_path, capsys) -> None:
    tests/test_factory_agent.py:895:    code, out = _run(capsys, factory.cmd_write_spec, root, "008")
    tests/test_factory_agent.py:901:    code, out = _run(capsys, factory.cmd_write_spec, root, "008")
    tests/test_factory_agent.py:915:def test_write_spec_refuses_and_writes_nothing(tmp_path, capsys, case, why) -> None:
    tests/test_factory_agent.py:924:    code, out = _run(capsys, factory.cmd_write_spec, root, "008")
    tests/test_factory_loop.py:1606:    return _run(capsys, factory.cmd_move, root, "008")
    tests/test_factory_loop.py:1725:def test_decided_waits_for_the_move(tmp_path, capsys, claude) -> None:

### Call 15

Command:
    sed -n 1560,1780p tests/test_factory_loop.py; sed -n 880,905p tests/test_factory_agent.py; sed -n 1,40p tests/test_factory_agent.py
Exit: 0
Output:
        FACTORY_PY,
        FULL,
        NAME,
        _answered_round,
        _build_report,
        _change,
        _files,
        _from_main,
        _git,
        _on_main,
        _report,
        _review,
        _round,
        _run,
        _verdicts,
        factory,
        sdlc,
    )

    # ---------------------------------------------------------------- the supervisor

### Call 16

Command:
    grep -n "cmd_land_verdicts" tests/*.py | head -5; grep -n "_drafted\b" tests/test_factory_agent.py | head -3; grep -n "def claude\b" -A25 tests/conftest.py | head -40
Exit: 0
Output:
    tests/test_land.py:286:    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    tests/test_land.py:290:    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    tests/test_land.py:296:    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    879:def _drafted(tmp_path: Path, tier: int = 2, stage: str = "plan") -> Path:
    892:    root = _drafted(tmp_path)
    916:    root = _drafted(tmp_path, tier=1 if case == "tier-1" else 2,
    293:def claude(tmp_path: Path, monkeypatch):
    294-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    295-    bin_dir = tmp_path / "claude-bin"
    296-    bin_dir.mkdir()
    297-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    298-    (bin_dir / "claude").chmod(0o755)
    299-    log = tmp_path / "claude.jsonl"
    300-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    301-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    302-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    303-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    304-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    305-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    306-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | tail -30
Exit: 0
Output:
            folder = _folder(root)
            _round(root, 1)
            (folder / "decision.md").write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
            land = folder / "reviews" / "land-1"
            land.mkdir(parents=True)
            _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
            assert out["next"] != "stop", out
    >       factory.record_edits(root, folder, "builder", "land-fix", "s-1", {"decisions.md": None})
            ^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'record_edits'. Did you mean: 'record_cost'?

    tests/test_factory_edits.py:148: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_edits.py::test_a_builder_session_that_edits_the_ledger_stops_the_run
    FAILED tests/test_factory_edits.py::test_a_builder_session_that_writes_the_spec_stops_the_run
    FAILED tests/test_factory_edits.py::test_a_reviewer_is_not_watched - Attribut...
    FAILED tests/test_factory_edits.py::test_the_script_s_own_writes_never_trip_the_next_session
    FAILED tests/test_factory_edits.py::test_a_session_cannot_clear_the_stop - At...
    FAILED tests/test_factory_edits.py::test_a_landing_stops_on_an_agent_s_edit
    6 failed in 8.44s

### Call 18

Command:
    python3 - <<'EOF'
    p='tests/test_factory_edits.py'
    s=open(p).read()
    old2=s[s.index('@pytest.mark.portable\ndef test_a_builder_session_that_writes_the_spec'):s.index('@pytest.mark.portable\ndef test_a_reviewer_is_not_watched')]
    new2='''@pytest.mark.portable
    def test_a_builder_session_that_writes_the_spec_stops_the_run(tmp_path, capsys, monkeypatch):
        """spec.md, written where none was (a Tier 1 change), is an edit too: its record says it was
        missing, and keeps no copy of what wasn't there."""
        root = _change(tmp_path, tier=1)
        folder = _folder(root)
        (folder / "spec.md").unlink()
        edit = lambda: (folder / "spec.md").write_text("# a spec\\n", encoding="utf-8")  # noqa: E731
        _session(monkeypatch, edit)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 1 and "spec.md" in out["problem"], out
        text = (folder / factory.EDITED).read_text(encoding="utf-8")
        assert "EDITED: spec.md" in text and "WAS: missing" in text, text
        assert not (folder / "runs" / "spec.md.before").exists(), "nothing was there to keep"


    '''
    s=s.replace(old2,new2)
    old5=s[s.index('@pytest.mark.portable\ndef test_a_session_cannot_clear_the_stop'):s.index('@pytest.mark.portable\ndef test_a_landing_stops')]
    new5='''@pytest.mark.portable
    def test_a_session_cannot_clear_the_stop(tmp_path, capsys, monkeypatch):
        """The record is watched with the files: a later session that removes it writes it again,
        its earlier entries kept, and one the script didn't write is a stop of its own."""
        root = _change(tmp_path)
        folder = _folder(root)
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        edit = lambda: (folder / "decisions.md").write_text("gone\\n", encoding="utf-8")  # noqa: E731
        _session(monkeypatch, edit)
        assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 1
        record = folder / factory.EDITED
        before = factory.watched_texts(folder)
        record.unlink()
        problem = factory.session_edits(root, folder, "builder", "fix", "s-2", before)
        assert problem and factory.EDITED.as_posix() in problem, problem
        assert factory.vouched(root, folder, record)
        text = record.read_text(encoding="utf-8")
        assert "EDITED: decisions.md" in text and f"EDITED: {factory.EDITED.as_posix()}" in text
        assert (folder / "runs" / "decisions.md.before").read_text(encoding="utf-8") == LEDGER
        record.write_text("EDITED: nothing\\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert out["next"] == "stop"
        assert any("isn't a record the script wrote" in p for p in out["problems"]), out


    '''
    s=s.replace(old5,new5)
    s=s.replace('factory.record_edits(root, folder, "builder", "land-fix", "s-1", {"decisions.md": None})',
     'before = factory.watched_texts(folder)\n    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")\n    assert factory.session_edits(root, folder, "builder", "land-fix", "s-1", before)')
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    grep -n "^import hashlib\|^import" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    98:import argparse
    99:import fnmatch
    100:import getpass
    101:import hashlib
    102:import importlib.util
    103:import json
    104:import os
    105:import re
    106:import shlex
    107:import shutil

### Call 20

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    started = _utc_now()
        # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
        code, replies, problem, figures, *streamed = _claude(argv, root)
        calls = streamed[0] if streamed else None
    '''
    new='''    # What the person and the script alone write, as the session finds it, for an agent that
        # can edit: read again the moment it ends, before the script writes anything (276).
        watched = watched_texts(folder) if role in EDITS_ROLES else None
        started = _utc_now()
        # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
        code, replies, problem, figures, *streamed = _claude(argv, root)
        edited = session_edits(root, folder, role, task, session, watched) if watched else None
        calls = streamed[0] if streamed else None
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    if problem:
            if task == "mend":
                _unrecord_mend(folder, step_before)
            return emit({**out, "problem": problem}, 1)
        target.parent.mkdir(parents=True, exist_ok=True)'''
    new='''    if problem:
            if task == "mend":
                _unrecord_mend(folder, step_before)
            return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)
        target.parent.mkdir(parents=True, exist_ok=True)'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in'''
    new='''    # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/scripts/run_state.py'
    s=open(p).read()
    old='''    if moved:
            problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")'''
    new='''    # An agent's edit of the person's ledger or the spec: the person's to restore, never mended.
        problems += factory.edit_problems(root, folder)
        if moved:
            problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    # The rebased change is gated by the script before any reviewer reads it, as each build was.'''
    new='''    # An agent's edit of the person's ledger or the spec, in a build or a landing session (276).
        problems += factory.edit_problems(root, folder)
        # The rebased change is gated by the script before any reviewer reads it, as each build was.'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | tail -30
Exit: 0
Output:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = PosixPath('<tmp>/pytest-of-<user>/pytest-1596/test_a_session_cannot_clear_th0/repo/.sdlc/work/008-reopen-drafts/runs/edited.md')
    missing_ok = False

        def unlink(self, missing_ok=False):
            """
            Remove this file or link.
            If the path is a directory, use rmdir() instead.
            """
            try:
    >           os.unlink(self)
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1596/test_a_session_cannot_clear_th0/repo/.sdlc/work/008-reopen-drafts/runs/edited.md'

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1342: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_factory_edits.py::test_a_builder_session_that_edits_the_ledger_stops_the_run
    FAILED tests/test_factory_edits.py::test_the_script_s_own_writes_never_trip_the_next_session
    FAILED tests/test_factory_edits.py::test_a_session_cannot_clear_the_stop - Fi...
    3 failed, 3 passed in 6.05s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "ledger_stops or own_writes" 2>&1 | grep -E "^E |assert" | head -20
Exit: 0
Output:
    >       assert code == 1 and "decisions.md" in out["problem"], out
    E       KeyError: 'problem'
            assert code == 0, out
    >       assert code == 0 and "problem" not in out and len(calls) == 1, out
    E       AssertionError: {'refusals': ["verdicts says 'decide', not 'build'"]}
    E       assert (1 == 0)

### Call 22

Command:
    python3 - <<'EOF'
    p='tests/test_factory_edits.py'
    s=open(p).read()
    s=s.replace('LEDGER = "# Decisions\\n\\n- [ ] D1 (builder round 1, blocking): Keep drafts? Recommend 30 days.\\n"',
     'LEDGER = "# Decisions\\n\\n- [ ] D1 (builder round 1, default): Page at 50? Going ahead with 50.\\n"')
    s=s.replace('ticked = LEDGER.replace("- [ ] D1", "- [x] D1") + " → decided: 30 days\\n"',
     'ticked = LEDGER.replace("- [ ] D1", "- [x] D1").rstrip("\\n") + " → decided: 50\\n"')
    s=s.replace('(folder / "decisions.md").write_text(LEDGER + " → decided: 30 days\\n", encoding="utf-8")',
     '(folder / "decisions.md").write_text(LEDGER, encoding="utf-8")')
    open(p,'w').write(s)
    EOF
    grep -n "LEDGER\|ticked" tests/test_factory_edits.py | head; uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    15:LEDGER = "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going ahead with 50.\n"
    42:    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    43:    ticked = LEDGER.replace("- [ ] D1", "- [x] D1").rstrip("\n") + " → decided: 50\n"
    44:    edit = lambda: (folder / "decisions.md").write_text(ticked, encoding="utf-8")  # noqa: E731
    53:    assert (folder / "runs" / "decisions.md.before").read_text(encoding="utf-8") == LEDGER
    84:    edit = lambda: (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")  # noqa: E731
    103:    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    116:    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    128:    assert (folder / "runs" / "decisions.md.before").read_text(encoding="utf-8") == LEDGER
    147:    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    6 passed in 7.37s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "move_never_trips" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 138 deselected in 4.27s

### Call 24

Command:
    grep -rn "runs/parked.md\|PARKED\b" --include=*.py --include=*.md . 2>/dev/null | grep -v "^./.sdlc/work\|^./.claude" | grep -v "tests/test_factory_park" | head -30
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 25

Command:
    git grep -n "runs/parked.md\|factory.PARKED\|\bPARKED\b" -- ':!tests/test_factory_park.py' | head -30
Exit: 0
Output:
    .sdlc/work/257-answer-round-reviews-delta/build/round-1.evidence.md:2021:    the vouched `runs/parked.md` and the vouched answered records (`build/round-<N>.answered.md`),
    .sdlc/work/257-answer-round-reviews-delta/build/round-1.evidence.md:2035:    12 | the vouched `runs/parked.md` and the vouched answered records (`build/round-<N>.answered.md`),
    .sdlc/work/inbox.md:413:Left undone by 229-park-hardening, carried forward when it landed: `factory_records.read_park()` (and `factory.py`'s) take `RESOURCE:` and `HOLDER:` as written, so a hand-edited `runs/parked.md` with an ESC in it sti
    AGENTS.md:360:`runs/parked.md`, and the clock only for a park (`now`, which its caller may give): a host's check
    docs/REFERENCE.md:702:(`runs/parked.md`, the factory's `[park]`, above) stays under Building with a `⏸ parked on
    plugins/factory/README.md:218:  minutes). The gate then records no attempt and **parks** the change in `runs/parked.md`: what is
    plugins/factory/README.md:474:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    plugins/factory/scripts/factory.py:3624:    - `parked`: the host answered `round`'s gate busy (`runs/parked.md`, `parked`): wait until its
    plugins/factory/scripts/factory.py:3688:            (folder / PARKED).unlink(missing_ok=True)
    plugins/factory/scripts/factory.py:4086:    "runs/parked.md",
    plugins/factory/scripts/factory.py:4850:# A change parked on a host resource (222): `runs/parked.md`, written only by `gate` (vouched
    plugins/factory/scripts/factory.py:4855:PARKED = Path("runs") / "parked.md"
    plugins/factory/scripts/factory.py:4856:PARKED_RE = re.compile(r"^PARKED: (gate)\s*$")
    plugins/factory/scripts/factory.py:4961:    """`runs/parked.md`'s text: its key lines in order, then a `- NOTE:` line each."""
    plugins/factory/scripts/factory.py:4963:        f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",
    plugins/factory/scripts/factory.py:4973:    """`runs/parked.md`'s fields, or None when it doesn't open with `PARKED:` or lacks any key
    plugins/factory/scripts/factory.py:5008:    path = folder / PARKED
    plugins/factory/scripts/factory.py:5084:    `runs/parked.md`, vouched before it is written, keeping the deadline of a park already on
    plugins/factory/scripts/factory.py:5090:    path = folder / PARKED
    plugins/factory/scripts/factory.py:5099:        why = f"couldn't vouch for {PARKED.as_posix()}, so wrote nothing: {e}"

### Call 26

Command:
    sed -n 4070,4095p plugins/factory/scripts/factory.py; sed -n 355,364p AGENTS.md
Exit: 0
Output:
        "runs/parked.md",
    )


    def _record_digest(text: str) -> str:
        """A record's hash: sha256 of its text with `\\r\\n` read as `\\n`, so a CRLF checkout of
        the same record reads alike."""
        return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


    (`code_changed()`, against digests `--begin` keeps in its state), and takes a seed with an `Issue:`
    line only when `--seeds` names it, opened with its `closes:`. Its budgets, its limits
    and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
    `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
    `verdicts` decides from the rounds alone and reads no state file but `runs/mended` and the vouched
    `runs/parked.md`, and the clock only for a park (`now`, which its caller may give): a host's check
    exiting the base branch's `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops; `STEPS` and the factory README's
    table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
    the commands their claims rest on, which `evidence_problems()` alone judges against the record

### Call 27

Command:
    git grep -n "RECORD_GLOBS" | head
Exit: 0
Output:
    .sdlc/work/257-answer-round-reviews-delta/build/round-1.evidence.md:228:    ls tests/ | grep -i factory; wc -l tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_modul
    .sdlc/work/257-answer-round-reviews-delta/build/round-1.evidence.md:684:    grep -rn "RECORD_GLOBS\|answered" scripts/*.py | head; sed -n 110,135p plugins/factory/scripts/landing.py; grep -n "\.files\|build/round" plugins/factory/scripts/la
    .sdlc/work/257-answer-round-reviews-delta/build/round-1.evidence.md:688:        """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
    .sdlc/work/257-answer-round-reviews-delta/build/round-1.evidence.md:690:        found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
    .sdlc/work/257-answer-round-reviews-delta/build/round-1.evidence.md:984:        assert "build/round-*.answered.md" in factory.RECORD_GLOBS
    .sdlc/work/257-answer-round-reviews-delta/build/round-1.md:6:1. **The record.** When `agent --task decided` creates a round's report, it now writes `build/round-<N>.answered.md`: the answer's id plus a hash of the report. The record is vouc
    .sdlc/work/257-answer-round-reviews-delta/plan.md:27:  - `PROMPT_PARTS["review"]["answered"]`, `RECORD_GLOBS` + `build/round-*.answered.md`,
    .sdlc/work/257-answer-round-reviews-delta/plan.md:46:   `cmd_agent`'s `decided`, `RECORD_GLOBS`. Tests R1, R2, R12.
    .sdlc/work/257-answer-round-reviews-delta/reviews/land-1/code.md:9:  - `build/round-*.answered.md` is in `RECORD_GLOBS`, so the ledger covers it.
    .sdlc/work/257-answer-round-reviews-delta/reviews/land-1/test.md:6:- **R12:** `test_an_answer_record_is_a_vouched_record` asserts that `build/round-*.answered.md` is in `RECORD_GLOBS`. It also asserts that `forged_records` is empty for a re

### Call 28

Command:
    git grep -n "RECORD_GLOBS\|def forged_records" -- plugins scripts tests | head; 
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4078:RECORD_GLOBS = (
    plugins/factory/scripts/landing.py:122:def forged_records(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:123:    """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
    plugins/factory/scripts/landing.py:125:    found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
    tests/test_evidence_record.py:345:    assert "build/*.evidence.md" in factory.RECORD_GLOBS
    tests/test_evidence_record.py:784:    assert "build/round-*.answered.md" in factory.RECORD_GLOBS

### Call 29

Command:
    python3 - <<'EOF'
    import re
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
    F='plugins/factory/scripts/factory.py'
    rep(F,'''    "runs/parked.md",
    )''','''    "runs/parked.md",
        "runs/edited.md",
    )''')
    rep(F,'''    evidence record (`write_evidence_record()`), with the records ledger's line. A failed session
        files no reply, only its figures when it reported any, and is reported, never retried."""''',
    '''    evidence record (`write_evidence_record()`), with the records ledger's line. A failed session
        files no reply, only its figures when it reported any, and is reported, never retried. A
        session of a role that edits (`EDITS_ROLES`) that changed a `WATCHED` file is a `problem`
        naming it, its reply filed, with the vouched `runs/edited.md` (`session_edits()`)."""''')
    rep(F,'''    - `stop`: a problem, or `HEAD` moved: an agent committed, which none may.
    ''','''    - `stop`: a problem, or `HEAD` moved: an agent committed, which none may. An agent's edit of
          `decisions.md` or `spec.md` in its own session (the vouched `runs/edited.md`,
          `edit_problems()`) is one, never mended: the person restores the file.
    ''')
    R='plugins/factory/scripts/run_state.py'
    rep(R,'''it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    the vouched `runs/parked.md` and the vouched answered records (`build/round-<N>.answered.md`),''',
    '''it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of `decisions.md` or
    `spec.md`, a stop) and the vouched answered records (`build/round-<N>.answered.md`),''')
    A='AGENTS.md'
    rep(A,'''`verdicts` decides from the rounds alone and reads no state file but `runs/mended` and the vouched
    `runs/parked.md`, and the clock only for a park''','''`verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md` and the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the clock only for a park''')
    M='plugins/factory/README.md'
    rep(M,'''  reviews/round-<N>/<role>.md   each opens VERDICT''','''  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
                                    session, and WAS: its hash before: a builder or resolver session
                                    changed a file that is yours or the script's alone, and the run
                                    stops until you restore it (runs/<name>.before holds it as it
                                    was) and remove the record; vouched as a gate record is
      reviews/round-<N>/<role>.md   each opens VERDICT''')
    EOF
    sed -n 5,14p plugins/factory/scripts/run_state.py
Exit: 0
Output:
    what earlier rounds settled (`settled()`), the untouched changes (`_untouched()`), the cheap nits a
    rework is handed (`cheap_nits()`), whether the approver's reply disagrees with itself
    (`decision_preamble()`), the open defaults a READY may not carry to the landing (`uncarried()`),
    an ESCALATE with no reason the script reads (`unreasoned()`), and the gate as it stands
    (`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`). What a round
    changed (`reworked()`) and a round only answers wrote (`answer_round()`) are `factory.py`'s, since
    it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of `decisions.md` or
    `spec.md`, a stop) and the vouched answered records (`build/round-<N>.answered.md`),
    and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing,

### Call 30

Command:
    sed -n 118,135p plugins/factory/scripts/landing.py; uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | grep -E "^E |passed|failed"
Exit: 0
Output:
        _train_fail(root, folder, plain or why)
        return factory.emit({**out, "state": "refused", "refusals": [why]}, 1)


    def forged_records(root: Path, folder: Path) -> list[str]:
        """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
        (`factory.vouched()`), as paths from the folder, sorted: what `land` refuses (199)."""
        found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
        return sorted(
            p.relative_to(folder).as_posix() for p in found if not factory.vouched(root, folder, p)
        )


    def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
        """The gate on landing round `n`'s rebased change, as `_gate_state` reads a build's: None when
        the base branch names no check. `settled` reads a round already reviewed: its last attempt's
        verdict stands whatever `HEAD` is now, which the landing's own record and later rebases move.
        In a train, the tip's PASS covers every change stacked under it (`train_names()`)."""
    6 passed in 7.75s

### Call 31

Command:
    git diff --stat; uv run --group dev ruff check plugins/factory/scripts tests/test_factory_edits.py tests/test_factory_loop.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_factory_edits.py tests/test_factory_loop.py
Exit: 1
Output:
     AGENTS.md                            |   5 +-
     plugins/factory/README.md            |   5 ++
     plugins/factory/scripts/factory.py   | 101 +++++++++++++++++++++++++++++++++--
     plugins/factory/scripts/landing.py   |   2 +
     plugins/factory/scripts/run_state.py |   5 +-
     tests/test_factory_loop.py           |  16 ++++++
     6 files changed, 128 insertions(+), 6 deletions(-)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/factory.py:4156:101
         |
    4156 | # The roles whose agents can edit the change's worktree, and so its folder: the ones `agent` watches.
         |                                                                                                     ^
    4157 | EDITS_ROLES = ("builder", "resolver")
    4158 | # The record of an agent's edit to a file that is the person's or the script's alone (276).
         |

    Found 1 error.

### Call 32

Command:
    sed -i '' 's/^# The roles whose agents can edit the change.s worktree, and so its folder: the ones `agent` watches\.$/# The roles whose agents can edit the change'"'"'s worktree, its folder included: those `agent` watches./' plugins/factory/scripts/factory.py && sed -n 4156p plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts tests/test_factory_edits.py tests/test_factory_loop.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_factory_edits.py tests/test_factory_loop.py
Exit: 0
Output:
    # The roles whose agents can edit the change's worktree, its folder included: those `agent` watches.
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    6 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 276
Exit: 1
Output:
        @pytest.mark.portable
        def test_no_test_takes_a_fixture_it_never_uses() -> None:
            found = [
                f"{path.name}: {each}"
                for path in sorted(TESTS.glob("test_*.py"))
                for each in unused_fixtures(path.read_text(encoding="utf-8"))
            ]
    >       assert found == [], "drop the argument:\n" + "\n".join(found)
    E       AssertionError: drop the argument:
    E         test_factory_edits.py: test_a_landing_stops_on_an_agent_s_edit: monkeypatch
    E       assert ['test_factor... monkeypatch'] == []
    E
    E         Left contains one more item: 'test_factory_edits.py: test_a_landing_stops_on_an_agent_s_edit: monkeypatch'
    E         Use -v to get more diff

    tests/test_suite_shape.py:55: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    2 failed, 4532 passed, 30 skipped in 305.86s (0:05:05)

### Call 34

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
    rep('AGENTS.md','''`verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md` and the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the clock only for a park''',
    '''`verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md` and the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the clock only for a
    park''')
    rep('tests/test_factory_edits.py','def test_a_landing_stops_on_an_agent_s_edit(tmp_path, capsys, monkeypatch):',
     'def test_a_landing_stops_on_an_agent_s_edit(tmp_path, capsys):')
    EOF
    sed -n 358,366p AGENTS.md; awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md
Exit: 0
Output:
    `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
    `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md` and the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the clock only for a
    park (`now`, which its caller may give): a host's check
    exiting the base branch's `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops; `STEPS` and the factory README's
    table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
    the commands their claims rest on, which `evidence_problems()` alone judges against the record
    AGENTS.md: 12

### Call 35

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_factory_edits.py tests/test_factory_loop.py::test_move_never_trips_the_builder_s_next_session
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........                                                                [100%]
    9 passed in 51.31s

### Call 36

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    389 files already formatted

### Call 37

Command:
    python3 - <<'EOF'
    p='.sdlc/work/276-stop-on-agent-ledger-edit/plan.md'
    s=open(p).read()
    s=s.replace('''- `tests/test_factory_agent.py`: the tests below.
    - `plugins/factory/README.md`: the record in *What it leaves in the change's folder*.''','''- `plugins/factory/scripts/factory.py`'s `RECORD_GLOBS` holds `runs/edited.md`, so `land` refuses
      a forged one (`forged_records()`).
    - `tests/test_factory_edits.py` (new) and `tests/test_factory_loop.py`: the tests below.
    - `plugins/factory/README.md`: the record in *What it leaves in the change's folder*; `AGENTS.md`'s
      sentence on what `verdicts` reads; `run_state.py`'s docstring likewise.''')
    old=s[s.index('## Tests'):s.index('## Rollback')]
    s=s.replace(old,'''## Tests

    - `test_a_builder_session_that_edits_the_ledger_stops_the_run`: Outcome 1 (decisions.md): the
      problem, the vouched record, the `.before` copy, `verdicts`' `rerun` stop.
    - `test_a_builder_session_that_writes_the_spec_stops_the_run`: Outcome 1 (spec.md, created).
    - `test_a_reviewer_is_not_watched`: the Constraint: only the roles that edit are watched.
    - `test_the_script_s_own_writes_never_trip_the_next_session` (`write-spec`, an answer) and
      `test_move_never_trips_the_builder_s_next_session` (`move`, in `test_factory_loop.py`): Outcome 2.
    - `test_a_session_cannot_clear_the_stop`: removing the record is an edit; a forged one is a stop
      and is in `RECORD_GLOBS`.
    - `test_a_landing_stops_on_an_agent_s_edit`: `land-verdicts`.

    ''')
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 38

Command:
    sed -i '' 's/  `record_edits()` writes the vouched record/  `session_edits()` compares them and writes the vouched record/' .sdlc/work/276-stop-on-agent-ledger-edit/plan.md && sed -n 14,21p .sdlc/work/276-stop-on-agent-ledger-edit/plan.md && git status --short
Exit: 0
Output:
    - `plugins/factory/scripts/factory.py`: `WATCHED` (`decisions.md`, `spec.md`, and the stop record
      itself) and `EDITED` (`runs/edited.md`); `watched_texts()` reads them before and after a session;
      `session_edits()` compares them and writes the vouched record (`_vouch()`, as a park is) and a `runs/<file>.before`
      copy of each file as it was; `edit_problems()` reads the record back as problems. `cmd_agent()`
      takes the texts just before `_claude()` and again right after it, before any script write
      (`_file_draft()`, the reply, `record_answer()`), for the roles that edit (`EDITS_ROLES`: builder,
      resolver), and emits a `problem` naming the file on a change.
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M tests/test_factory_loop.py
    ?? .sdlc/work/276-stop-on-agent-ledger-edit/
    ?? tests/test_factory_edits.py
    [This command modified 1 file you've previously read: .sdlc/work/276-stop-on-agent-ledger-edit/plan.md. Call Read before editing.]

### Call 39

Command:
    python3 - <<'EOF'
    p='.sdlc/work/276-stop-on-agent-ledger-edit/plan.md'
    s=open(p).read()
    s=s.replace('''  `session_edits()` compares them and writes the vouched record (`_vouch()`, as a park is) and a `runs/<file>.before`
      copy of each file as it was;''','''  `session_edits()` compares them and writes the vouched record (`_vouch()`, as a park is) and a
      `runs/<file>.before` copy of each file as it was;''')
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

