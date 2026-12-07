# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6a2225f2-8c53-4790-b8f0-1b47fe560641
Task: build

### Call 1

Command:
    ls -R .sdlc/work/308-ready-wait-cleared && cat .sdlc/work/308-ready-wait-cleared/decision-1.md && git status --short && git log --oneline -3
Exit: 0
Output:
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/
    82a2237c Close 304-docs-followups
    51413e80 Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts
    7e2a4625 Close 298-landing-hardening

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared/.sdlc/work/308-ready-wait-cleared && cat decisions.md build/round-3.restart.md && cat notes.md
Exit: 0
Output:
      - OPTION: the read-only list alone — no extra cost; a check off the list waits for the landing, as today
      - OPTION: the read-only list plus the approver's judgement — safer against a harmless-looking command; one more paid session per change, and a new step for autopilot
      - WHY: the spec's design default; `accept` itself stays never pre-approved
    - [x] D2 (builder round 1, default): Count every question naming the change while it waits as `asked`, including `decide` questions at `stage: test`, not only the landing's yes. Going ahead with that unless told otherwise. → decided: the as
      - OPTION: every question naming the change — uses the answer events close already reads; can't tell which skill asked
      - OPTION: the landing's yes alone — a cleaner figure; needs metrics to read which skill asked, a change to how transcripts are parsed that should be pinned with a real transcript
      - WHY: both are the person's answer, and the events don't say which skill asked
    - [x] D3 (builder round 1, default): Keep land-check's "acceptance checks to run: n" risk signal as it is when those checks already passed, so a batch with checks still never approves itself. Going ahead with that unless told otherwise. → d
      - OPTION: keep the signal — the person still sees and approves every change with checks; its wording overstates what is left to run
      - OPTION: drop it when the checks passed — such a batch could approve itself; agent-written checks would land with no person's yes
      - WHY: the spec leaves the signals unchanged, and loosening auto-landing is the person's call
    RESTART: decision-1.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    - [ ] pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEP

### Call 3

Command:
    cat spec.md plan.md
Exit: 0
Output:
    - R5: `test_ready_causes_share_only_changes_with_the_split` (`tests/test_retro.py`).
    - R6: `test_a_pass_recorded_at_build_is_current_at_test` (`tests/test_land.py`).
    - R7: `test_precheck_runs_read_only_checks_and_marks_no_landing`,
      `test_precheck_holds_a_check_off_the_list`, `test_precheck_refuses_outside_stage_build`.
    - R8: `test_verdicts_names_precheck_before_handback` (`tests/test_factory_loop.py`), and the
      existing STEPS/README pin.
    - R9: `test_build_question_names_the_precheck`; `tests/test_skills.py`'s rule checks.
    - R10: `test_autopilot_takes_precheck`, `test_land_batch_skips_a_current_pass`.
    - R11: `test_land_question_says_checks_passed`.
    - R12: `test_a_failed_held_or_stale_precheck_lands_as_today`.
    - R13: `tests/test_feature_map.py`, `tests/test_factory_docs.py`.

    ## Rollback

    `git revert` covers the code and docs. Not covered: rows already appended to
    `sdlc-factory-trains.jsonl` in a host's git common dir (inert once reverted; remove with
    `rm "$(git rev-parse --git-common-dir)/sdlc-factory-trains.jsonl"`), `runs/ready-waits.jsonl` and
    held/passed attempts in changes' `build/land-accept.md` (read as today's accept records; a held
    attempt reads as no verdict), and `wait_*` fields on `Close` commits already made, which history
    keeps and readers without this change ignore.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && grep -rn "acceptance checks to run\|checks to run" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/[0-9]*-[a-z-]*/reviews" | head -40
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 5

Command:
    git grep -n "checks to run" -- '*.py' '*.md' ':!.sdlc/work' ; grep -rn "checks to run" .sdlc/work/308-ready-wait-cleared/reviews | head
Exit: 0
Output:
    docs/REFERENCE.md:854:found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    plugins/factory/scripts/landing.py:847:        add("checks", f"acceptance checks to run: {n}")
    tests/test_land.py:514:    for said in ("acceptance checks to run: 1", "undone notes to dispose of: 1",
    .sdlc/work/308-ready-wait-cleared/reviews/round-1/behaviour.md:22:**Already in the ledger:** `land-check` still signals "acceptance checks to run: 1" for a passed check. That is open default D3, so I haven't raised it.
    .sdlc/work/308-ready-wait-cleared/reviews/round-1/security.md:10:- **Information disclosure.** `read_only_command()` passes `cat .env` inside the checkout, as its docstring says. If a builder wrote such a check, the last `GATE_TAIL` lines o
    .sdlc/work/308-ready-wait-cleared/reviews/round-2/behaviour.md:24:**Already in the ledger:** open default D3 covers `land-check` still signalling checks to run after they passed, so I haven't raised it.
    .sdlc/work/308-ready-wait-cleared/reviews/round-2/security.md:21:- **Information disclosure.** Unchanged since round 1, and still Medium. A read-only check such as `cat .env` would have the last `GATE_TAIL` lines of its output recorded in `

### Call 6

Command:
    sed -n 790,900p plugins/factory/scripts/landing.py && sed -n 845,860p docs/REFERENCE.md && sed -n 490,540p tests/test_land.py
Exit: 0
Output:
    @needs_uv
    def test_land_check_shows_each_changes_checks_cases_notes_decisions_and_recovery(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """103 R2: each change carries what the yes approves, and a change with none of it, empty
        parts."""
        root = _repo(tmp_path)
        _config(root, '[review]\nirreversible = ["deploy/"]\n')
        plain = _ready(root, "plain", "plain's one")
        full = _ready(root, "full", "full's one")
        folder = _folder(full)
        (full / "deploy").mkdir()
        (full / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        (folder / "notes.md").write_text(
            "# Notes\n\n- [ ] Page the list\n- [x] done already\n- [ ] Rename the flag\n",
            encoding="utf-8",
        )
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going with 50.\n"

### Call 7

Command:
    git diff plugins/factory/scripts/landing.py | head -250 && grep -n "def test_land_question_says_checks_passed" -A60 tests/test_land.py
Exit: 0
Output:
    2151-    pre, _ = factory.landing._preflight(folder, tree)
    2152-    parts = factory.landing.land_parts(folder, pre, tree)
    2153-    assert parts["checks"] and not any(c["passed"] for c in parts["checks"])
    2154-    assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
    2155-    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    2156-    assert "its acceptance checks run as shown, and again as stacked" in asked
    2157-    assert "accept" in factory.landing._land_readiness(tree, folder, "person")["before"]
    2158-
    2159-
    2160-def _ledger_rows(tree: Path) -> list[dict]:
    2161-    common = Path(_git(tree, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    2162-    path = common / factory.RECORDS_LEDGER
    2163-    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    2164-    return [json.loads(line) for line in lines]
    2165-
    2166-
    2167-@needs_uv
    2168-def test_accept_vouches_for_its_record_and_refuses_one_it_didnt_write(tmp_path, capsys) -> None:
    2169-    """199 R1, R7: `factory.py accept` puts each version of `build/land-accept.md` in the ledger
    2170-    before it writes it; a record it didn't write is refused, unchanged, its checks never run."""

### Call 8

Command:
    git grep -n -i "approves itself\|signal" -- docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md AGENTS.md | grep -i -n "check" ; git grep -n '"checks"' -- plugins/factory/scripts tests | head -30
Exit: 0
Output:
    plugins/factory/scripts/landing.py:847:        add("checks", f"acceptance checks to run: {n}")
    plugins/factory/scripts/landing.py:902:    checked = [c for c in batch if c["checks"]]
    plugins/factory/scripts/landing.py:903:    if checked and all(k.get("passed") for c in checked for k in c["checks"]):
    plugins/factory/scripts/landing.py:1243:    part = pre.get("checks") or {}
    plugins/factory/scripts/landing.py:1246:    return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None
    plugins/factory/scripts/landing.py:1289:    approved = mine.get("checks") or []
    plugins/factory/scripts/landing.py:1314:        return {**out, "step": "checks", "why": f"{CHANGED}: the approver judges what changed"}
    plugins/factory/scripts/landing.py:1384:    row = {"cause": "checks", "since": since, "until": factory._utc_now()}
    plugins/factory/scripts/landing.py:1624:        if (pre.get("checks") or {}).get("checks") and _accept_state(root, folder) != "PASS":
    plugins/factory/scripts/landing.py:2596:                                 "checks": _checks_now(folder, tree)[0] if sha else []}  # fmt: skip
    plugins/factory/scripts/landing.py:3112:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    plugins/factory/scripts/landing.py:3129:    "checks": (("agent", "{change}", "--task", "land-checks"),),
    plugins/factory/scripts/landing.py:3278:        said, now = reading.get("checks") or {}, _clearance_now(main, reading)
    tests/test_acceptance.py:89:    _git(repo, "commit", "-q", "-m", "checks")
    tests/test_acceptance.py:113:    assert found["checks"] == []
    tests/test_acceptance.py:121:    assert _read(repo) == {"path": "checks.md", "exists": False, "checks": [], "problems": []}
    tests/test_acceptance.py:133:    assert found["checks"] == [
    tests/test_acceptance.py:173:    assert kinds == ["checks"]
    tests/test_acceptance.py:183:    assert out["change"] == NAME and out["checks"][0]["command"] == "touch made.txt"
    tests/test_acceptance.py:201:    by = {c["name"]: c for c in out["checks"]}

### Call 9

Command:
    git grep -n -i "risk signal\|approves itself\|clear\b\|\"clear\"" -- docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md | head -30
Exit: 0
Output:
    docs/REFERENCE.md:1794:landed owes `land` in place of `ship` and `close`: one approval per batch, which approves itself on
    docs/REFERENCE.md:1795:a batch with no risk signal (`[land] auto` in `.sdlc/factory.toml`, read from the base branch,
    plugins/factory/README.md:79:  one approval that approves itself only when no change in it carries a risk signal, the
    plugins/factory/README.md:692:auto = true                                # a batch with no risk signal lands without asking
    plugins/factory/README.md:892:waited out (`park --wait`) or cleared past its deadline (`park --clear`); a Tier 1 change upgraded
    plugins/factory/README.md:938:The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    plugins/factory/skills/land/SKILL.md:54:`config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal
    plugins/factory/skills/land/SKILL.md:83:decisions, `How to recover:` lines and agents' nits to file); and `clear`, true when no change in the batch has a
    plugins/factory/skills/land/SKILL.md:119:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    plugins/factory/skills/land/SKILL.md:138:Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    plugins/factory/skills/land/SKILL.md:162:`none`; when a change or its impact is unclear, or what they typed isn't one of the four, ask for
    plugins/factory/skills/land/SKILL.md:300:the yes, and the read-only list or the approver didn't clear it: the reason says which), a

### Call 10

Command:
    sed -n 60,135p plugins/factory/skills/land/SKILL.md; sed -n 1785,1805p docs/REFERENCE.md; sed -n 700,730p plugins/factory/scripts/landing.py; git grep -n "risk signal\|land-check" -- plugins/factory/README.md | head
Exit: 0
Output:
    )  # fmt: skip


    # A hold autopilot wrote in the change's `runs/autopilot.md` (`autopilot.hold()`, 265): `- <stamp>
    # held: <why>`. A held change is handed back at `stage: test` for the person, so its landing asks.
    AUTOPILOT_HELD_RE = re.compile(r"^- \S+ held: (.+?)\s*$", re.M)


    def autopilot_holds(folder: Path) -> list[str]:
        """Why autopilot held change `folder`, each hold its record holds, oldest first."""
    plugins/factory/README.md:79:  one approval that approves itself only when no change in it carries a risk signal, the
    plugins/factory/README.md:346:  reports since its restart or upgrade, each once), and the approver is told of them. `land-check`
    plugins/factory/README.md:692:auto = true                                # a batch with no risk signal lands without asking
    plugins/factory/README.md:695:behind = 20                                # commits behind the base branch before land-check
    plugins/factory/README.md:783:lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    plugins/factory/README.md:833:outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    plugins/factory/README.md:843:(`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.
    plugins/factory/README.md:909:signals and its question (`land-check`), the train and its next step (`train`, with `--begin`, its
    plugins/factory/README.md:916:cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    plugins/factory/README.md:947:The landing's own code (`land`, `land-check`, `train`, `resolve` and `land-verdicts`, the one place

### Call 11

Command:
    grep -n "def land_signals" -A30 plugins/factory/scripts/landing.py | head -50; grep -n "def _at_build\|def _staged\|^CHECKS" -A12 tests/test_land.py | head -60
Exit: 0
Output:
    1927-    """The change moved to `stage`, as `factory.py stage` leaves its intent."""
    1928-    intent = folder / "intent.md"
    1929-    text = intent.read_text(encoding="utf-8")
    1930-    now = next(ln for ln in text.splitlines() if ln.startswith("stage: "))
    1931-    intent.write_text(text.replace(now, f"stage: {stage}", 1), encoding="utf-8")
    1932-
    1933-
    1934:def _at_build(root: Path, slug: str, checks: str | None = CHECKS) -> tuple[Path, Path]:
    1935-    """A change whose decision is in, still at `stage: build`, with `checks` as its `checks.md`."""
    1936-    tree = _ready(root, slug, f"{slug}'s one")
    1937-    folder = _folder(tree)
    1938-    _staged(folder, "build")
    1939-    if checks is not None:
    1940-        (folder / "checks.md").write_text(checks, encoding="utf-8")
    1941-    return tree, folder
    1942-
    1943-
    1944-@needs_uv
    1945-def test_a_pass_recorded_at_build_is_current_at_test(tmp_path, capsys) -> None:
    1946-    """308 R6: the build's digest is the same at `stage: build` and `stage: test`, so an attempt

### Call 12

Command:
    grep -n '\["clear"\] is True' -B12 tests/test_land.py | head -40
Exit: 0
Output:
    2933-def test_nits_to_file_keep_the_gate_the_persons(tmp_path, capsys) -> None:
    2934-    """129 R9: a nit to file is a signal, saying how many fell past the cap: the batch isn't clear,
    2935-    and `land --by auto` refuses it before writing anything."""
    2936-    root = _repo(tmp_path)
    2937-    tree = _ready(root, "noted", "noted's one")
    2938-    folder = _folder(tree)
    2939:    assert _run(capsys, factory.landing.cmd_land_check, root, [])[1]["clear"] is True
    --
    4859-
    4860-def test_a_red_base_is_a_signal(tmp_path, capsys, monkeypatch) -> None:
    4861-    """R9: CI red on the base's tip is a signal on the change, so the batch isn't `clear` and the
    4862-    gate is the person's."""
    4863-    root = _repo(tmp_path)
    4864-    tree = _ready(root, "plain", "plain's one")
    4865-    folder = tree / ".sdlc" / "work" / tree.name
    4866-    cfg = factory.load_config(tree)[0]
    4867-    pre, _ = factory.landing._preflight(folder, tree)
    4868-    signals, _ = factory.landing.land_signals(folder, tree, "READY", cfg, pre | {"ci": _ci("red")})
    4869-    assert "CI on main is red at abcdef1: https://ci/1" in signals, signals
    4870-    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])

### Call 13

Command:
    uv run --group dev pytest -q tests/test_land.py -k test_checks_passed_on_the_build_as_it_stands_are_no_signal 2>&1 | tail -15
Exit: 0
Output:
            _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
            entry = batch["batch"][0]
            said = " | ".join(entry["signals"])
            if how == "passed":
    >           assert "acceptance checks to run" not in said and batch["clear"] is True, batch
    E           AssertionError: {'batch': [{'change': '001-passed', 'worktree': '<tmp>/pytest-of-ja...rees/001-passed', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limi
    E           assert ('acceptance checks to run' not in 'acceptance ...ks to run: 1'
    E
    E             'acceptance checks to run' is contained here:
    E               acceptance checks to run: 1)

    tests/test_land.py:2150: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal[passed]
    1 failed, 1 passed, 159 deselected in 8.34s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_land.py -k "test_checks_passed_on_the_build_as_it_stands_are_no_signal or test_a_change_with_acceptance_checks_or_undone_items or test_a_failed_held_or_stale_precheck or test_land_question_says_checks_passed" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 153 deselected in 44.49s

### Call 15

Command:
    git grep -n "checks to run\|\"checks\"" -- tests/test_autopilot.py plugins/factory/scripts/autopilot.py | head; sed -n 117,126p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    tests/test_autopilot.py:283:        "checks": {"checks": [{"name": "c"}]},
    tests/test_autopilot.py:797:            return 0, {"checks": {"checks": []}}, ""
    tests/test_autopilot.py:1493:    "checks": (ENABLED, "isn't read-only"),
    tests/test_autopilot.py:1558:    if cause == "checks":
    `wrong` answers one.

    **With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    decide alone: a sensitive or irreversible path, `impact: major` or none proposed, an ESCALATE, a
    decision still open or assumed, an issue someone filed (`closes:`), a branch at least `[land]
    behind` commits behind the base branch (`behind`, with the paths both changed: `leave one out`
    rebuilds it on today's base), a resolved conflict no
    reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), a fix
    made while landing, acceptance checks, a person's step (`person`, which autopilot never lands),

### Call 16

Command:
    sed -n 270,300p tests/test_autopilot.py
Exit: 0
Output:
            "closes": {"closes": "12"},
            "undone": {"items": [{"text": "x"}]},
            "checks": {"checks": [{"name": "c"}]},
            "cases": {"scope": ["skills/x"]},
            "ci": {"state": "red", "branch": "main", "sha": "abcdef1234567890", "url": "https://ci/1"},
        }
        kinds: list[str] = []
        signals, _ = L.land_signals(
            folder,
            root,
            "ESCALATE",
            {"land": {"auto": False}},
            pre,
            unreviewed=None,
            kinds=kinds,
            behind=(25, ["src/a.py"]),
        )
        assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
        assert set(kinds) <= set(L.SIGNAL_KINDS)
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"

### Call 17

Command:
    grep -n "def test" tests/test_autopilot.py | awk -F: '$1<270' | tail -1
Exit: 0
Output:
    256:def test_every_signal_has_a_kind(tmp_path, capsys, monkeypatch) -> None:

### Call 18

Command:
    git grep -n -i "precheck" -- docs/REFERENCE.md plugins/factory/README.md | head -20
Exit: 0
Output:
    docs/REFERENCE.md:796:(its build's `precheck` or its landing), how its last run went (`acceptance: 2, passed`); a held
    docs/REFERENCE.md:797:`precheck`, which ran nothing, has no verdict, so the card shows the count alone.
    docs/REFERENCE.md:949:`precheck` runs a change's acceptance checks under the build's yes, only when every command is on the
    docs/REFERENCE.md:1601:attempt the build's `precheck` ran or held, marked `By: precheck`, asked no one and isn't counted);
    docs/REFERENCE.md:1929:checks, run by the build's `precheck` before it was handed back, from its `runs/ready-waits.jsonl`),
    plugins/factory/README.md:151:  build's `precheck`), and any cases still unnoted, behind their own prompts, then
    plugins/factory/README.md:423:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read
    plugins/factory/README.md:891:`precheck`, `handback`, `done` or `stop`, each a row of *The loop's states*); a busy host's park,
    plugins/factory/README.md:917:checks cleared before a change leaves its build (`precheck`, run only when every command is on the

### Call 19

Command:
    sed -n 945,956p docs/REFERENCE.md; sed -n 146,156p plugins/factory/README.md; sed -n 75,82p plugins/factory/README.md
Exit: 0
Output:
    ship writes before it asks, since it holds no decision and the next run rewrites it. Each finding
      train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
      times, but past a move that touches only the register it rebases each change as it closes, with
      no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
      way, and the board shows each change's place in it. After
      your yes the skill runs the acceptance checks not already passed on the build as it stands (the
      build's `precheck`), and any cases still unnoted, behind their own prompts, then
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
      step itself and starts the landing's agents, ejects a change the gate found at fault as your
      yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
      one your yes covered, runs the base branch's `[commands] build` once at the tip when a change
      calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
      read by the script, never judged by an agent, so a change can't lighten its own review.
    - **The approvals.** The supervisor starts nothing before its one WAIT (the spec and the run, or
      `/sdlc-factory:spec`'s for a spec alone), and the run leaves everything uncommitted.
      `/sdlc-factory:land` runs ship's and close's own code for one ready change or a batch, behind
      one approval that approves itself only when no change in it carries a risk signal, the
      factory's rounds standing in for ship's review. A change it refuses is shipped by hand:
      `/sdlc:ship` reviews it as it would any change, with its own gate and acceptance checks, its
      WAIT and its one commit, and `/sdlc:close` lands it.

### Call 20

Command:
    sed -n 912,922p plugins/factory/README.md
Exit: 0
Output:
    `land-verdicts`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
    its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    each recording its step before the commit; the loop runs `accept` itself only as stacked and
    cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    read-only list, else held, an attempt recorded either way and never a landing step, so the
    landing's question shows them passed and runs them only again as stacked); for the eval and the
    review, which bugs escaped and through which diff
    (`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's
    scores (`score`). It never imports `sdlc.py`: installed from the marketplace, each plugin is cached

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); t = p.read_text()
    old = "landing's question shows them passed and runs them only again as stacked); for the eval and the\n"
    new = "landing's question shows them passed, carries no risk signal for them, and runs them only again as\nstacked); for the eval and the\n"
    assert t.count(old) == 1; p.write_text(t.replace(old, new))
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    old = "read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`). A failing\n"
    new = ("read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`). Checks\n"
           "that passed there, on the build as it stands, are no risk signal at the landing, so they alone\n"
           "never keep a batch from approving itself; the train still runs them again as stacked. A failing\n")
    assert t.count(old) == 1; p.write_text(t.replace(old, new))
    EOF
    git diff --stat docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
     docs/REFERENCE.md         | 31 +++++++++++++++++++++++++------
     plugins/factory/README.md | 27 +++++++++++++++++----------
     2 files changed, 42 insertions(+), 16 deletions(-)

### Call 22

Command:
    grep -n "question shows them passed" AGENTS.md
Exit: 0
Output:
    406:the landing's question shows them passed; `accept` stays never pre-approved. Only the current

### Call 23

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (102 > 100)
       --> plugins/factory/scripts/landing.py:752:101
        |
    750 |     notes, its checks, its skills' cases and its issues, and what the run left in its folder,
    751 |     a resolved conflict no reviewer has seen among it (`resolution_signals()`), its acceptance
    752 |     checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3), each hold
        |                                                                                                     ^^
    753 |     autopilot recorded on it (`autopilot_holds()`), and a red CI on
    754 |     the base branch's tip (preflight's `ci`). The exclusions
        |

    Found 1 error.

### Call 24

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 25

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_modules.py
Exit: 1
Output:
            if list(folder.glob("build/land-*.ask.md")):
                add("fixed", LANDING_FIXED)
            if unreviewed is None:
                add("unreviewed", UNREVIEWED_UNKNOWN)
            elif unreviewed:
                add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
            if not cfg["land"]["auto"]:
                add("auto_off", "land.auto is off on the base branch")
            if n := len((pre.get("undone") or {}).get("items") or []):
                add("undone", f"undone notes to dispose of: {n}")
            # Checks that passed on the build as it stands are no signal (308 D3): the train still runs
            # them again as stacked.
    >       if n := sum(not c["passed"] for c in parts["checks"]):
                                                 ^^^^^^^^^^^^^^^
    E       KeyError: 'checks'

    plugins/factory/scripts/landing.py:849: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - KeyError: 'che...
    1 failed, 811 passed in 340.95s (0:05:40)

### Call 26

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_every_signal_has_a_kind && uv run --group dev ruff check tests/test_autopilot.py && uv run --group dev ruff format --check tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 6.82s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 27

Command:
    git grep -n '"land_parts"' -- tests
Exit: 0
Output:
    tests/test_autopilot.py:265:    monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)

### Call 28

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 21%]
    ........................................................................ [ 43%]
    ........................................................................ [ 64%]
    ........................................................................ [ 86%]
    ..................
    Command did not complete within its 600s timeout and was moved to the background (ID: bjeo5smaf). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/6a2225f2-

### Call 29

Command:
    for i in $(seq 110); do grep -qE "passed|failed|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/6a2225f2-8c53-4790-b8f0-1b47fe560641/tasks/bjeo5smaf.output && break; sleep 5; done; tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/6a2225f2-8c53-4790-b8f0-1b47fe560641/tasks/bjeo5smaf.output
Exit: 0
Output:
    ........................................................................ [ 86%]
    ...........................s.................                            [100%]
    332 passed, 1 skipped in 901.49s (0:15:01)

    [exited with code 0]

### Call 30

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_modules.py tests/test_autopilot.py::test_every_signal_has_a_kind
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 44%]
    ........................................................................ [ 55%]
    ........................................................................ [ 66%]
    ........................................................................ [ 77%]
    ........................................................................ [ 88%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    651 passed in 15.10s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_land.py -k "test_checks_passed_on_the_build_as_it_stands_are_no_signal or test_a_change_with_acceptance_checks_or_undone_items or test_a_failed_held_or_stale_precheck or test_land_question_says_checks_passed or test_nits_to_file_keep_the_gate_the_persons or test_a_red_base_is_a_signal"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed, 151 deselected in 28.48s

### Call 32

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

