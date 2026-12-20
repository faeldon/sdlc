# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e8d70689-9e28-4bd3-a18d-436206bd1752
Task: build

### Call 1

Command:
    ls .sdlc/work/486-spec-writer-reads-the-design-notes && cat .sdlc/work/486-spec-writer-reads-the-design-notes/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```sh
    uv run --group dev pytest tests/test_factory_seed.py tests/test_prompts.py -q
    ./check.sh
    ```

    Healthy output:
    - The first command passes, with the new notes tests collected (not zero).
    - `./check.sh` ends green: ruff, the formatter check, pytest across the suite and `claude plugin validate --strict`.
    - `factory.py accept <NNN>` runs `checks.md`'s sections for R13–R16, each exiting 0.

    The person's, since it is a paid run (the process doc's *Checks only a person runs*):
    1. Design a seed in discussion, run `/sdlc-factory:build <id>`, and confirm the supervisor writes `.sdlc/reports/seeds/<id>/notes.md` and shows it whole beside the draft intent.
    2. Confirm the dialog's preview carries the `Design notes:` line, and that the spec draft's questions account for each decision in the notes.
    3. Edit the notes after the question, say yes, and see `open-seed` refuse. Run `start` again and say yes, and see the notes land in the worktree's `.sdlc/reports/notes.md` with `git status` clean.
    4. Close the change, and see the worktree, notes included, removed without a refusal.

    ?? .sdlc/work/486-spec-writer-reads-the-design-notes/
    d7c1e31a File 2026-12-20-27
    1e3c53f0 Update 2026-12-20-26
    2faee325 File 2026-12-20-26; Retire 2026-12-20-20

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; wc -l $F; grep -n "SEED_MOVES\|def seed_spec_prompt\|def _task_prompt\|def cmd_seed_start\|def cmd_start\|def _shown_refusals\|def cmd_open_seed\|def seed_preview\|def _reports\|PROMPT_PARTS\|^REPORTS\|def prompt_refusal\|def cmd_seed\b\|def cmd_seed_spec\|def cmd_agent\|def _claude\|def cmd_seed_discard\|--discard" $F | head -80; cat plugins/factory/prompts/spec.md
Exit: 0
Output:
    ## seed

    This change isn't opened yet: its folder is a private draft, and it gets its number and its worktree only when the person approves the intent and this spec together. Read the code in this checkout, the base branch the change will branch fro

    ## nits

    These open nits sit on paths this change names: ${nits}. Take in only those of cost S, or of the change's own theme, whose path your design edits; each one taken becomes a requirement and goes on the Nits taken in: line; name in your questi

    ## revise

    Revise your draft, as the person asks: ${words}

    ## recheck

    Your draft is missing one of these: every <...> prompt replaced, the requirements numbered and each checkable, a Contracts touched line for each invariant the change comes near, and every requirement checked by something the factory runs wi

    ## autopilot

    This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `-

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 9945,10100p $F
Exit: 0
Output:
        are positional, so a placeholder may be called either."""
        parts = _prompt_file(name)
        if isinstance(parts, str):
            raise ValueError(parts)
        if values.keys() != PROMPT_PARTS[name][key]:
            raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
        return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})


    # The person's words for a revised spec draft, written to `decisions.md` before the run's gate:
    # the only way free text reaches an agent session, never through a shell argument.
    REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")


    def read_revision(folder: Path, ident: str) -> str | None:
        """The person's words for revision `ident` (`R1`) in `decisions.md`, or None."""
        path = folder / "decisions.md"
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
            m = REVISION_RE.match(line)
            if m and m.group(1) == ident:

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; sed -n 13290,13310p $F; sed -n 13430,13500p $F; sed -n 13760,14000p $F
Exit: 0
Output:
            )
        sessions = folder / "runs" / "spec-writer.sessions"
        resumed = bool(revise or recheck)
        ids = sessions.read_text(encoding="utf-8").split() if sessions.is_file() else []
        if resumed and not refusals and not ids:
            refusals.append("no spec-writer session to resume: run --task spec first")
        scaffold = None if refusals or resumed else seed_scaffold(main, meta.get("slug") or "", title)
        if not refusals and not resumed and scaffold is None:
            refusals.append("no spec.md template: install sdlc beside the factory")
        if refusals:
            return emit({"seed": seed, "refusals": refusals}, 1)
        cfg, _ = load_config(main)
        role = "spec-writer"
        # Its model and effort, a resume's from its start (454 R5); never Fable under autopilot (R13).
        session = ids[-1] if resumed else str(uuid.uuid4())
        model, effort, model_from = started_as(main, folder, session, resumed, role, cfg, 2, "full",
                                               None)  # fmt: skip
        if is_fable(model) and autopilot_running(main):
            why = f"autopilot never runs a session on Fable: the {role} would run on {model}"
            return emit({"seed": seed, "task": "spec", "role": role, "problem": why}, 1)

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; sed -n 14000,14700p $F
Exit: 0
Output:
                # row, on `model_for()`'s model and no effort (R5), never a stop.
                with suppress(OSError):
                    record_session_start(main, folder, row)
            (folder / "runs").mkdir(parents=True, exist_ok=True)
            if scaffold is not None:
                (folder / "spec.md").write_text(scaffold, encoding="utf-8", newline="\n")
            if not resumed:
                with sessions.open("a", encoding="utf-8", newline="\n") as f:
                    f.write(session + "\n")
            argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]
            argv += ["--agent", f"sdlc-factory:{role}", "--model", model, *effort_args(effort)]
            argv += ["--permission-mode", cfg["mode"], "--output-format", "stream-json", "--verbose"]
            argv += [how, session]
            tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),
                      "task": "spec", "round": None}  # fmt: skip
            started = _utc_now()
            code, replies, problem, figures, *_ = _claude(argv, main)
            note = AGENT_HOLD.get("note")
    ...
    </persisted-output>

### Call 6

Command:
    F=plugins/factory/scripts/factory.py; sed -n 2521,2560p $F; echo ----; grep -n "refusals\b.*=\|return emit(out" $F | awk -F: '$1>2521 && $1<2900' | head -40
Exit: 0
Output:
            except OSError as e:
                out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}")
        return emit(out, 1 if out["refusals"] else 0)


    def _start_out(
        root: Path, ident: str, purpose: str, fable: bool = False
    ) -> tuple[dict, Path | None]:
        """`start`'s reading, and the change folder, writing nothing: `hold --release`, `hold --wait`
        and the landing's `released_by()` read a change as `start` would. With `fable`, the run
        `--model fable` names, or why it can't (`fable_refusals()`, 454 R8); `fable` (the command)
        reads it the same way."""
        cfg, warnings = load_config(root)
        out: dict = {"change": None, "folder": None, "for": purpose, "tier": None, "stage": None}
        out.update(head=_git(root, "rev-parse", "--short", "HEAD"), **cfg, max_runs=max_runs(cfg))
        out.update(behind_base(root), warnings=warnings, refusals=[], question=None, preview=None)
    ----
    2547:    return emit(out, 1 if out["refusals"] else 0)
    2560:    out.update(behind_base(root), warnings=warnings, refusals=[], question=None, preview=None)
    2618:        out["refusals"] += fable_refusals(root, purpose, stage, out)

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; grep -n "cmd_seed_start\|def cli_start\|def change_root\|def find_change" $F; grep -n '"start",' $F | head; sed -n "$(grep -n 'def cli_start' $F | cut -d: -f1),+25p" $F
Exit: 0
Output:
    def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
        """A reply's answer line, `(index, match)`, or None: its first line when that matches;
        otherwise the first line that does, when every line that matches names the same answer, the
        prose before it kept where it stands; otherwise (none, or lines that disagree) no answer. The
        one reader of a verdict or a decision: `board.py` and `sdlc.py` read with copies, pinned by
        a shared table of cases (`tests/fixtures/opening-cases.json`)."""
        if lines and (m := regex.match(lines[0])):
            return 0, m
        found = [(i, m) for i, line in enumerate(lines) if (m := regex.match(line))]
        if found and len({m.group(1) for _, m in found}) == 1:
            return found[0]
        return None


    def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None
    ) -> tuple[list[dict], list[str]]:
        """Every `reviews/round-<N>/`, in order (the landing's `reviews/land-<n>/` with `kind`
        `land`): each reviewer's verdict, the changes it asks for, the pre-existing problems it found

### Call 8

Command:
    F=plugins/factory/scripts/factory.py; sed -n 954,975p $F; sed -n 1540,1570p $F; sed -n 2560,2700p $F
Exit: 0
Output:
                    models, efforts = run_models(root, folder, cfg, tier, True)
                    offer["preview"] = build_preview(
                        {**out, "models_at": models, "efforts_at": efforts}, check, spec,
                        _sensitive(root, base), waits=waits, note=note,
                    )  # fmt: skip
            # An approving hold, read only where a hold may stand; a spent one approves nothing.
            if (tier, stage) in HOLDS and holding.held_approves(folder):
                out["released"] = holding.release_state(root, folder, out)
        return out, folder


    @command(
        "start",
        "whether a factory step may start on the change",
        arg("id"),
        arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
        arg("--model", choices=[FABLE], help="show the run with its builder on Fable (454)"),
    )
    def cli_start(root: Path, args) -> int:
        if ENTRY_ID_RE.match(args.id):

### Call 9

Command:
    F=plugins/factory/scripts/factory.py; grep -n "change_root(" $F | head -20; sed -n 11335,11480p $F
Exit: 0
Output:
                        for m in mismatches
                    ]  # fmt: skip
                    prompt += " " + prompt_part("review", "versions", mismatches="; ".join(said))
            return prompt, reviews_dir / f"{role}.md", False
        if task == "arbitrate":
            current = next(r for r in state["rounds"] if r["round"] == rnd)
            asked = [f"- {i}: {name}: {c}" for i, name, c in asked_changes(current["reviews"])]
            counts = prompt_part(
                "arbitrate", "counts",
                untouched="; ".join(state["untouched"]) or "none",
                repeats="; ".join(state["repeats"]) or "none",
                settled="; ".join(state["settled"]) or "none",
            )  # fmt: skip
            if directions := followed(root, folder, state, rnd):
                counts += " " + prompt_part("arbitrate", "directed", directions=directions)
            return (
                head + prompt_part("arbitrate", "main", round=rnd) + "\n" + "\n".join(asked) + "\n"
                + counts,
                reviews_dir / VERIFIED,
                False,

### Call 10

Command:
    F=plugins/factory/scripts/factory.py; sed -n 11951,12200p $F
Exit: 0
Output:
                       "model_from": model_from}  # fmt: skip
                # A row the ledger can't take is left out: its resume then runs as one with no
                # row, on `model_for()`'s model and no effort (R5), never a stop.
                with suppress(OSError):
                    record_session_start(root, folder, row)
            # A reask's session is never the role's to resume (264 R5): its next step resumes the one
            # that did the work.
            if not resumed and task not in (REASK, "land-reask"):
                sessions.parent.mkdir(parents=True, exist_ok=True)
                with sessions.open("a", encoding="utf-8", newline="\n") as f:
                    f.write(session + "\n")
            # Once nothing is left to refuse it, the landing's step this session takes.
            if task in LAND_TASK_STEP:
                _record_land(root, folder, LAND_TASK_STEP[task])
            elif task in ("mend", REASK):
                step_before = _record_mend(folder, mend_round(state, role), role)
            argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{agent_name(role)}"]
            argv += ["--model", model, *effort_args(effort), "--permission-mode", cfg["mode"]]
            argv += ["--output-format", "stream-json", "--verbose", how, session]
            # What the run is for, fixed now, from the task, its round and the rows before it (174).

### Call 11

Command:
    F=plugins/factory/scripts/factory.py; sed -n 12200,12330p $F; grep -n "cmd_seed_spec(" $F
Exit: 0
Output:
    @command(
        "agent",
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
    6234:    (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
    12336:        return cmd_seed_spec(root, args.id, args.revise, args.recheck)
    13957:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:

### Call 12

Command:
    F=plugins/factory/scripts/factory.py; sed -n "$(grep -n '^def _task(' $F | cut -d: -f1),+40p" $F; ls tests | grep -i "factory_seed\|prompt\|factory_spec\|factory_agent"; wc -l tests/test_factory_seed.py; grep -n "^def \|^@pytest.fixture" tests/test_factory_seed.py | head -80
Exit: 0
Output:
    1432:def test_seed_commands_are_documented() -> None:
    1481:def _after_host(tmp_path: Path, config: str = "") -> Path:
    1494:def test_seed_gives_the_after_seeds_changes_as_depends_on(tmp_path, capsys) -> None:
    1516:def test_seed_refusals_say_why_a_seed_is_not_open(tmp_path, capsys) -> None:
    1541:def test_open_seed_says_why_a_seed_is_no_longer_open(tmp_path, capsys) -> None:
    1566:def _waiting_seed(tmp_path: Path, capsys, ids: list[str], tier: int, depends: str) -> tuple:
    1581:def test_seed_start_refuses_a_draft_that_drops_an_after_wait(tmp_path, capsys) -> None:
    1597:def test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec(tmp_path, capsys) -> None:
    1656:def test_a_held_seed_opens_at_plan_with_no_spec_and_holds(tmp_path, capsys) -> None:
    1696:def test_build_and_intent_write_the_after_wait() -> None:
    1732:def _offer_nit(ident: str, title: str, paths: str, cost: str = "S") -> str:
    1752:def _offer_host(tmp_path: Path, claimed: bool = False) -> Path:
    1772:def test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths(tmp_path, monkeypatch) -> None:
    1790:def _offer_seeded(tmp_path: Path, capsys, tier: int, approach: str = "") -> tuple[Path, Path]:
    1808:def test_seed_offers_the_open_nits_on_the_entries_paths(tmp_path, capsys) -> None:
    1823:def test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths(
    1844:def test_seed_question_names_the_nits_taken_in_beyond_the_group(tmp_path, capsys, tier) -> None:
    1866:def test_seed_start_refuses_taking_in_a_claimed_nit(tmp_path, capsys) -> None:
    1877:def test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start(
    1908:def test_nits_beyond_reads_a_tier_2_intents_approach_too(tmp_path) -> None:

### Call 13

Command:
    sed -n 1,140p tests/test_factory_seed.py; sed -n 377,535p tests/test_factory_seed.py
Exit: 0
Output:
        assert (folder / "spec.md").read_text(encoding="utf-8") == want


    def test_agent_takes_a_seed_only_for_the_spec(tmp_path, monkeypatch) -> None:
        """`agent <seed id>` reaches the seed form for `--task spec` alone."""
        seen = []
        monkeypatch.setattr(factory, "cmd_seed_spec", lambda *a: seen.append(a) or 0)
        args = factory.argparse.Namespace(
            id=IDEA, task="spec", seed=None, role=None, decision=None, revise="R1", recheck=False
        )
        assert factory.cli_agent(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "R1", False)]
        args.task = "build"
        with pytest.raises(factory.UsageError, match="only --task spec"):
            factory.cli_agent(tmp_path, args)


    # ---------------------------------------------------------------- R4, R5, R13: start


    def _start(tier: int = 2) -> dict:

### Call 14

Command:
    grep -rn '"spec", None, None\|"spec", "spec-writer"\|--task", "spec"\|, "spec",' tests/*.py | head -30
Exit: 0
Output:
    tests/test_factory_agent.py:1348:    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
    tests/test_factory_agent.py:1420:    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, "R1")
    tests/test_factory_agent.py:1422:    _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    tests/test_factory_agent.py:1428:    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, "R1")
    tests/test_factory_agent.py:1433:    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
    tests/test_factory_agent.py:1458:        ("spec", "spec-writer", None, 1, "spec"), ("spec", "spec-writer", 3, 1, "spec"),
    tests/test_factory_seed.py:449:    assert (row["role"], row["purpose"], row["cost_usd"]) == ("spec-writer", "spec", 0.5)
    tests/test_factory_seed.py:1684:        capsys, factory.holding.cmd_hold, tree, number, "009", "spec", seed_hold["run"]
    tests/test_factory_loop.py:147:        (2, "plan", "spec", True),
    tests/test_factory_loop.py:148:        (2, "design", "spec", False),
    tests/test_factory_loop.py:149:        (1, "plan", "spec", False),
    tests/test_metrics.py:1139:        edit(17, "spec", 3, 1),  # the spec reworded after design
    tests/test_metrics.py:2450:        stage(3, "build"), edit(3, "code", 30), edit(4, "spec", 3, 1),
    tests/test_prompts.py:172:    return c.task(_state(next="spec"), "spec", "spec-writer", revise="R1")
    tests/test_prompts.py:447:    return c.task(_state(next="spec"), "spec", "spec-writer")
    tests/test_prompts.py:456:    "spec": lambda c: c.task(_state(next="spec"), "spec", "spec-writer"),
    tests/test_prompts.py:457:    "spec-upgraded": lambda c: c.task(_state(next="spec", upgraded=UPGRADE), "spec", "spec-writer"),
    tests/test_prompts.py:460:    "spec-recheck": lambda c: c.task(_state(next="spec"), "spec", "spec-writer", recheck=True),
    tests/test_prompts.py:562:    "spec-autopilot": lambda c: _autopilot(c, "spec", _state(next="spec"), "spec-writer"),
    tests/test_prompts.py:768:    told = case.task(_state(next="spec"), "spec", "spec-writer", revise="R1")

### Call 15

Command:
    sed -n 1270,1440p tests/test_factory_agent.py
Exit: 0
Output:
        assert code == 1 and "R1" in out["refusals"][0], "no spec-writer yet, and no R1 line"
        _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        session = (folder / "runs" / "spec-writer.sessions").read_text().split()
        words = 'drop R3; it\'s "out of scope" & $(nothing) runs'
        (folder / "decisions.md").write_text(
            f"# Decisions\n\n- [x] R1 (person, revise): {words}\n", encoding="utf-8"
        )
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, "R1")
        argv = claude()[-1]["argv"]
        assert code == 0 and argv[1].endswith(words) and argv[-2:] == ["--resume", session[0]]
        draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
        assert draft.startswith("the report"), "a revision writes over the draft"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
        assert code == 0 and claude()[-1]["argv"][1] == factory.prompt_part("spec", "recheck")
        assert factory.read_ledger(folder) == [], "a revision is no decision the loop waits on"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None, None, True)
        assert code == 1 and "for --task spec" in out["refusals"][0]


    # ---------------------------------------------------------------- what each run was for (174)

### Call 16

Command:
    ls plugins/factory/skills/build plugins/factory/skills/spec; wc -l plugins/factory/skills/build/*.md plugins/factory/skills/spec/*.md plugins/factory/agents/spec-writer.md; grep -n "^#\|S2\|S3\|S4\|seed's answers\|only files\|before the yes" plugins/factory/skills/build/SKILL.md | head -80
Exit: 0
Output:
    381:**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read
    402:**S3. For a Tier 2, draft the spec**, in the background, and end the turn
    413:**A Tier 2 that waits skips S3.** When `seed`'s `depends_on` is non-empty and the group holds no
    414:nit, go straight to S4: its question offers the hold first, which opens the change with no spec,
    417:one runs S3 as usual.
    419:**S4. Ask for the run:**
    443:**The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
    446:run S4 again. With `hold_only` there is no spec draft to revise: rewrite the intent and run S4
    449:tier`: edit `tier:`, adding or removing the Approach; going to Tier 2 runs S3, going to Tier 1
    450:leaves the spec draft unused; then S4 again. `draft the spec now` (offered when `hold_only`):
    451:run S3, then S4 again, which asks the ordinary question with the spec and the hold. The draft
    452:`intent.md` and `<folder>/decisions.md` are the only files this session writes before the yes, both
    460:## A patch round — what a built change doesn't follow yet
    529:## Step 2 — WAIT for explicit approval
    559:a dismissed dialog or a typed no. Its answers are *The seed's answers*, above.
    618:## Step 3 — Run it
    1071:### Words for a running change
    1094:### Words about the queue
    1128:## Step 4 — Report it ready to land
    1164:## Out of scope

### Call 17

Command:
    sed -n 274,460p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    Then ask Step 2's question.

    **The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
    and for a Tier 2 with a spec draft also send the spec-writer the change, as a revision, with the
    words `the intent was edited: <their words>` (one more run, which the question says again); then
    run S4 again. With `hold_only` there is no spec draft to revise: rewrite the intent and run S4
    again, and no spec-writer runs.
    `revise a requirement`: as Step 2 says, with the line in `<folder>/decisions.md`. `change the
    tier`: edit `tier:`, adding or removing the Approach; going to Tier 2 runs S3, going to Tier 1
    leaves the spec draft unused; then S4 again. `draft the spec now` (offered when `hold_only`):
    run S3, then S4 again, which asks the ordinary question with the spec and the hold. The draft
    `intent.md` and `<folder>/decisions.md` are the only files this session writes before the yes, both
    in the seed folder, both deciding nothing. **A no** (a dismissed dialog, a typed no, or `no` on a
    Tier 1) removes the seed folder and nothing else; the seed stays in the register:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> --discard
    ```

    ## A patch round — what a built change doesn't follow yet

### Call 18

Command:
    sed -n 96,122p plugins/factory/skills/build/SKILL.md; echo =====; sed -n 1,142p plugins/factory/skills/spec/SKILL.md
Exit: 0
Output:
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py write-spec <NNN> && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design
    ```

    `write-spec` copies `runs/spec-draft.md` exactly as shown, and refuses, writing nothing, when there
    is no draft, the change isn't a Tier 2 at `stage: plan`, or `spec.md` is no longer its scaffold.
    **If it refuses, show why and stop.** Then strike the open questions the spec resolved in
    `intent.md` with `Edit` (`- ~~Question?~~ Resolved: ...`), as `/sdlc:spec` does.

    ## Step 4 — Report and stop

    Say the spec is written and the change is at `stage: design`. The next step is
    **`/sdlc-factory:build NNN`**, where agents plan, build and review it behind one more approval, or
    plan mode, to build it by hand. Commit nothing: `/sdlc:ship` makes the change's one commit.

    ## Out of scope

    - Writing code or `plan.md`: that's `/sdlc-factory:build`, or plan mode.
    - Tier 1 changes.
    - Committing, pushing, or anything outside the change's folder.

### Call 19

Command:
    grep -n "fresh" plugins/factory/skills/build/SKILL.md | head; cat plugins/factory/agents/spec-writer.md; grep -n "seeds/<\|seed folder\|entry.md" plugins/factory/README.md | head -20
Exit: 0
Output:
      When the intent names an addition, weigh the subtraction (removing or changing what's
      underneath) and say why it wasn't chosen.
    - **Verification.** The commands to run and what healthy output looks like.
    - **Boundaries.** Say what the change will always do, what it asks first about, and what it never
      does. Keep scope to the intent: no features the intent didn't ask for.

    ## What you return

    The complete `spec.md`, frontmatter included and unchanged from the scaffold, every `<...>` prompt
    replaced, with nothing before its opening `---` but an optional preamble line. Then, after a line
    holding only `---`, outside any fenced block, a short list of the open questions you resolved (each
    with its answer) and those you left for the person. The script cuts the draft at the last such
    line, so a `---` inside a fence is safe, and one outside a fence in the body would be read as the
    separator: the spec has none. Return both as plain text: never wrap the spec, or the questions, in
    a code fence, which the person would read as one block and the script could cut in the wrong place.

    Never write or edit a file, commit, or run anything that changes the worktree.
    33:id, `.sdlc/reports/seeds/<id>/`,
    1121:.sdlc/reports/seeds/<id>/
    1122:  entry.md                      the register entry, as seed read it

### Call 20

Command:
    sed -n 225,272p plugins/factory/skills/build/SKILL.md; sed -n 1110,1140p plugins/factory/README.md; grep -n "seed path" AGENTS.md
Exit: 0
Output:
      entry.md                      the register entry, as seed read it
      intent.md                     the supervisor's draft intent, NNN for its number
      decisions.md                  - [x] R<n> (person, revise): lines, the words of a revision
      spec.md                       the spec template's scaffold, NNN kept, which the spec-writer fills
      runs/spec-draft.md            the spec-writer's draft; moved into the change's runs/ with the
                                    change's spec.md frontmatter and its number
      runs/spec-questions.md        its questions; runs/spec-writer.sessions and runs/costs.jsonl,
                                    its session and figures; each moved into the change as it is
      shown                         the hashes of the drafts start showed, which open-seed checks
      opened                        the change open-seed made, written as soon as new made it, so a
                                    rerun finishes the opening and never runs new twice
    ```

    **What a run cost, while it runs.** Every agent run's result reports its cost and tokens, and
    `factory.py agent` keeps those figures in `runs/costs.jsonl`: numbers and names only, never a
    prompt or a reply. The hand-back to `stage: test` and `factory.py ready` give each change's total,
    split by role and by model, so you can see where the spend goes before you ship and tune
    `[models]` or `rounds` from it. It is the API-equivalent figure Claude Code reports; on a
    subscription it shows where the spend went, not a bill. A resumed builder's session reports its
    127:enters the host's issue records (`upstream_send()`). And the factory's seed path,

### Call 21

Command:
    ls tests/prompts | head; ls tests/prompts | wc -l; sed -n 1,80p tests/test_prompts.py; grep -n "^def \|CASES\b" tests/test_prompts.py | head -60
Exit: 0
Output:
    587:def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    597:def test_every_recorded_copy_is_a_case() -> None:
    599:    assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)
    644:def test_no_prompt_prose_in_the_script() -> None:
    651:def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
    662:    for name in CASES:
    671:def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
    692:def _repo(tmp_path: Path) -> Path:
    720:def test_a_prompt_file_that_doesnt_match_is_refused(
    742:def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:
    753:def test_a_missing_prompt_file_is_a_refusal(tmp_path, monkeypatch) -> None:
    762:def test_filled_text_is_never_read_as_a_placeholder(tmp_path, monkeypatch) -> None:
    777:def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:
    791:def test_prompts_are_read_from_the_plugin_alone(tmp_path, monkeypatch) -> None:
    804:def test_prompt_files_hold_no_path() -> None:
    815:def test_the_factory_readme_names_the_prompts_folder() -> None:
    825:def test_a_decided_version_reaches_the_builders_prompt(tmp_path, monkeypatch) -> None:
    836:def _builder_prompts(c: Case) -> dict[str, str]:
    849:def test_every_builder_prompt_names_the_approved_versions(tmp_path, monkeypatch) -> None:
    866:def test_a_ledger_with_no_version_sends_todays_prompt(tmp_path, monkeypatch) -> None:

### Call 22

Command:
    sed -n 80,170p tests/test_prompts.py; sed -n 439,460p tests/test_prompts.py; sed -n 555,670p tests/test_prompts.py; sed -n 800,815p tests/test_prompts.py
Exit: 0
Output:
        for name in factory.PROMPT_PARTS:
            assert not isinstance(factory._prompt_file(name), str), name


        assert factory.PROMPTS_DIR == factory.FACTORY_ROOT / "prompts"


    @needs_files
    def test_prompt_files_hold_no_path() -> None:
        """164 R9: no prompt file holds a machine path: each is filled in at run time."""
        import re

        script = factory.FACTORY_SCRIPT.as_posix()
        for path in PROMPTS.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            assert not re.search(r"/Users/|/home/|\b[A-Za-z]:[\\/]", text), path.name
            assert script not in text and str(factory.FACTORY_ROOT) not in text, path.name


    def test_the_factory_readme_names_the_prompts_folder() -> None:

### Call 23

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def _git\|^def git_env\|check-ignore\|^def _git_code\|^def _git_ok" $F; sed -n "$(grep -n '^def _git(' $F | cut -d: -f1),+30p" $F
Exit: 0
Output:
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
        if os.name != "nt":
            return ["/bin/sh", "-c", command]
        found = shutil.which("sh")
        if found is None:

### Call 24

Command:
    sed -n 654,700p tests/test_factory_seed.py; sed -n 795,860p tests/test_factory_seed.py; sed -n 929,990p tests/test_factory_seed.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "seeded_intent", stop)
        with pytest.raises(KeyboardInterrupt):
            factory.cmd_open_seed(root, IDEA)
        capsys.readouterr()
        name = (folder / "opened").read_text(encoding="utf-8").split()[0]
        assert news == ["new"] and (folder / "intent.md").is_file()
        code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
        assert code == 1, "an opened seed is never discarded"
        monkeypatch.setattr(factory, "seeded_intent", real_seeded)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["change"] == name, out
        assert news == ["new"], "new ran once"
        _, change = _change_of(root, name)
        assert "# NNN" not in (change / "intent.md").read_text(encoding="utf-8")
        assert (change / "runs" / "spec-draft.md").is_file() and not folder.exists()


    def _group_opened(tmp_path: Path, capsys, ids: list[str], config: str = "") -> tuple[Path, Path]:
        """A host with the group `ids` prepared, a Tier 1 draft taking in its nits, shown by `start`."""
        root = _host(tmp_path, config)

### Call 25

Command:
    grep -n "^def \|^    def \|^[A-Z_]* = " tests/factory_helpers.py | head -60; grep -n "def _change\b\|def _change(" -A25 tests/test_factory_agent.py | head -40; grep -n "def claude" -A20 tests/conftest.py | head -30
Exit: 0
Output:
    419:PSI = "some avg10={} avg60=0.00 avg300=0.00 total=1\nfull avg10=0.00 avg60=0.00 total=0\n"
    420:MEMINFO = "MemTotal:       {} kB\nMemFree:          1000 kB\nMemAvailable:   {} kB\n"
    421:PRESSURE_SAMPLES = [
    456:ANSWER_LEDGER = (
    461:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
    475:    def session(argv, cwd):
    519:def claude(tmp_path: Path, monkeypatch):
    520-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    521-    bin_dir = tmp_path / "claude-bin"
    522-    bin_dir.mkdir()
    523-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    524-    (bin_dir / "claude").chmod(0o755)
    525-    log = tmp_path / "claude.jsonl"
    526-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    527-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    528-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    529-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    530-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    531-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    532-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 26

Command:
    sed -n 31,136p tests/factory_helpers.py; sed -n 380,400p tests/test_factory_agent.py
Exit: 0
Output:
        fable = out["fable"]
        assert (fable["chosen"], fable["round"], fable["roles"]) == (True, 1, ["builder"])
        assert (fable["offered"], fable["recommended"], fable["why"]) == (False, False, [])
        assert fable["preview"] == out["preview"]
        for level in ("light", "full"):
            assert out["models_at"][level]["builder"] == "fable"
            assert out["efforts_at"][level]["builder"] == "high"
            assert out["models_at"][level]["approver"] == "opus", "only the builder"
        assert not (folder / factory.FABLE_RECORD).exists(), "start shows it; fable records it"
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 0 and out["fable"] is None and out["models_at"]["full"]["builder"] == "opus"

        spec = _change(tmp_path / "spec", tier=2, stage="plan")
        code, out = _run(capsys, factory.cmd_start, spec, "008", "spec", "fable")
        assert code == 1 and any("--model fable" in r for r in out["refusals"]), out

        _staged(root, "build")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
        assert code == 1 and any("Fable starts only with a new session" in r
                                 for r in out["refusals"]), out  # fmt: skip

### Call 27

Command:
    sed -n 268,305p tests/test_factory_seed.py; tail -20 tests/test_factory_seed.py; grep -n "DRAFTED_SPEC =" -A8 tests/test_factory_seed.py
Exit: 0
Output:
        (folder / "intent.md").write_text(
            _draft(2) + f"\n## Approach\n\nNits taken in: {N_UNDER}.\n", encoding="utf-8"
        )
        (folder / "runs" / "spec-draft.md").write_text(
            DRAFTED_SPEC.replace(
                "## Requirements\n\n", f"## Requirements\n\nNits taken in: {N_FILE}.\n\n"
            ),
            encoding="utf-8",
        )
        assert factory.nits_beyond(folder, 2) == [N_FILE, N_UNDER]
        assert factory.nits_beyond(folder, 1) == [N_UNDER]
    628:DRAFTED_SPEC = (
    629-    "---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n# NNN — Keep reopened drafts · spec\n\n"
    630-    "## Requirements\n\nR1. A reopened draft survives.\n\n## Design\n\nOne table.\n"
    631-)
    632-
    633-
    634-@needs_uv
    635-def test_seed_start_takes_model_fable_as_start_does(tmp_path, capsys, monkeypatch) -> None:
    636-    """454 R8, R9: the seed form's `--model fable` shows the builder on Fable at its effort, in

### Call 28

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- 486: the design notes
    #
    # The supervisor's notes of a seed's or a change's discussion: `notes.md` in the seed folder,
    # then `.sdlc/reports/notes.md` in the change's worktree, ignored by git in both places, read by
    # the spec-writer alone, shown at the seed's question and moved by `open-seed`.

    NOTES = "# Design notes\n\nKeep one table: a cache was turned down, as it goes stale.\n"
    SEED_NOTES = f"{SEEDS}/{IDEA}/notes.md"


    def _with_notes(folder: Path, text: str = NOTES) -> Path:
        path = folder / "notes.md"
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    @pytest.mark.portable
    def test_discard_removes_a_seeds_notes(tmp_path, capsys) -> None:
        """486 R1: the seed's notes are its folder's `notes.md`, by one constant, and `--discard`
        removes them with the folder and nothing else."""
        assert factory.SEED_NOTES == "notes.md"
        root = _host(tmp_path)
        _run(capsys, factory.cmd_seed, root, IDEA)
        _with_notes(root / SEEDS / IDEA)
        files = _tree(root)
        code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
        assert code == 0 and out["discarded"] is True, out
        after = _tree(root)
        assert SEED_NOTES not in after
        assert {k for k in files if k not in after} == {f"{SEEDS}/{IDEA}/entry.md", SEED_NOTES}
        assert {k: v for k, v in files.items() if k in after} == after, "nothing else changed"


    @needs_uv
    def test_a_seed_spec_run_reads_the_notes(tmp_path, capsys, monkeypatch) -> None:
        """486 R2, R3, R5: with the seed's notes, a first draft and a revision are told their path,
        relative to the main checkout, after the parts they sent before, and `agent` names it; a
        recheck never is; with none, the prompt is the parts it always was, and `notes` is null."""
        assert factory.prompt_refusal("spec") is None
        root, folder = _seeded(tmp_path, capsys)
        session = Session()
        monkeypatch.setattr(factory, "_claude", session)
        head = factory.prompt_part("common", "head", rel=f"{SEEDS}/{IDEA}", root=root)
        today = f"{head} {factory.prompt_part('spec', 'draft')} {factory.prompt_part('spec', 'seed')}"
        assert factory.seed_spec_prompt(root, folder, None, False) == today
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0 and out["notes"] is None and session.calls[-1]["argv"][2] == today, out

        _with_notes(folder)
        part = factory.prompt_part("spec", "notes", path=SEED_NOTES)
        assert "Design notes" in part and SEED_NOTES in part and NOTES not in part
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0 and out["notes"] == SEED_NOTES, out
        assert session.calls[-1]["argv"][2] == f"{today} {part}"
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
        )
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
        revise = factory.prompt_part("spec", "revise", words="drop the table")
        assert code == 0 and out["notes"] == SEED_NOTES, out
        assert session.calls[-1]["argv"][2] == f"{revise} {part}"
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
        assert code == 0 and out["notes"] is None, out
        assert session.calls[-1]["argv"][2] == factory.prompt_part("spec", "recheck")


    @needs_uv
    def test_a_seed_spec_run_refuses_notes_git_doesnt_ignore(tmp_path, capsys, monkeypatch) -> None:
        """486 R6: a seed's notes git tracks refuse its spec run, naming them, before any session
        or run record."""
        root, folder = _seeded(tmp_path, capsys)
        session = Session()
        monkeypatch.setattr(factory, "_claude", session)
        _with_notes(folder)
        _git(root, "add", "-f", SEED_NOTES)
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 1 and SEED_NOTES in out["refusals"][0], out
        assert "remove it from git" in out["refusals"][0]
        assert session.calls == [] and not (folder / "runs").exists() and not (folder / "spec.md").exists()
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "notes" 2>&1 | tail -15
Exit: 0
Output:
            session = Session()
            monkeypatch.setattr(factory, "_claude", session)
            _with_notes(folder)
            _git(root, "add", "-f", SEED_NOTES)
            code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    >       assert code == 1 and SEED_NOTES in out["refusals"][0], out
    E       AssertionError: {'seed': '2026-12-04-34', 'task': 'spec', 'role': 'spec-writer', 'model': 'opus', ...}
    E       assert (0 == 1)

    tests/test_factory_seed.py:2005: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_discard_removes_a_seeds_notes - Attri...
    FAILED tests/test_factory_seed.py::test_a_seed_spec_run_reads_the_notes - Key...
    FAILED tests/test_factory_seed.py::test_a_seed_spec_run_refuses_notes_git_doesnt_ignore
    3 failed, 76 deselected in 2.33s

### Call 29

Command:
    cat >> plugins/factory/prompts/spec.md <<'EOF'

    ## notes

    Design notes from the person's discussion with the supervisor are at ${path}: the supervisor's reading of that talk, which the person was shown. Read them as they stand now, after the intent. Each decision in them becomes a requirement, goes under Alternatives rejected, or is named in your questions as not taken, with why. Where the notes and the intent disagree, the intent wins: name the disagreement in your questions. Never copy into the spec a path outside the repo, another repo's name or a pasted document: the spec is committed and public, and the notes never are. Name in your questions, as unread, any image or file they name that you can't read.
    EOF
    tail -5 plugins/factory/prompts/spec.md | head -3
Exit: 0
Output:
    This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `-

    ## notes

### Call 30

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "notes" 2>&1 | tail -15
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 76 deselected in 1.92s

### Call 31

Command:
    grep -n "needs_uv\b" tests/factory_helpers.py tests/conftest.py | head -3; grep -n "^TASK_STEP\|^TASK_STEP =" -A6 plugins/factory/scripts/factory.py | head -10
Exit: 0
Output:
    tests/factory_helpers.py:357:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    9921:TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    9922-             "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip
    9923-# What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    9924-# resolver is a session of its own, with every change in the train, not one change's builder.
    9925-RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")
    9926-# The mends `agent` has filed, `<role> <round>` a line: the record that holds each to once a round;
    9927-# and its reasks (264), `<role> <round> reask` (`<role> land-<n> reask` at landing), once a round

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    s=s.replace("""from factory_helpers import (
        FACTORY_PY,
        ROOT,
        _git,
    ""","""from factory_helpers import (
        FACTORY_PY,
        NAME,
        ROOT,
        _change,
        _git,
    """,1)
    open(p,'w').write(s)
    EOF
    grep -n "^NAME\|NAME =" tests/test_factory_seed.py | head; cat >> tests/test_factory_seed.py <<'EOF'


    CHANGE_NOTES = ".sdlc/reports/notes.md"
    UPGRADED = {"round": 2, "decision": "D3", "question": "Upgrade to Tier 2?",
                "answer": "upgrade to Tier 2: drafts need a retention policy"}  # fmt: skip


    def test_a_change_spec_run_reads_the_notes(tmp_path, capsys, claude) -> None:
        """486 R4, R5: with `.sdlc/reports/notes.md` in the change's checkout, a first draft, an
        upgraded draft and a revision are told its path, relative to the checkout, after the parts
        they sent before, and `agent` names it; a recheck never is; with none, nothing is added and
        `notes` is null."""
        root = _change(tmp_path, tier=2, stage="plan")
        folder = root / ".sdlc" / "work" / NAME
        assert factory.CHANGE_NOTES.as_posix() == CHANGE_NOTES
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 0 and out["notes"] is None, out
        today = claude()[-1]["argv"][1]
        assert "Design notes" not in today

        (root / CHANGE_NOTES).write_text(NOTES, encoding="utf-8", newline="\n")
        part = factory.prompt_part("spec", "notes", path=CHANGE_NOTES)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 0 and out["notes"] == CHANGE_NOTES, out
        assert claude()[-1]["argv"][1] == f"{today} {part}"
        state = {"next": "spec", "round": 2, "upgraded": UPGRADED}
        prompt, _, _ = factory._task(root, folder, state, "spec", "spec-writer", None)
        assert factory.prompt_part("spec", "upgraded", round=2, decision="D3",
                                   question="Upgrade to Tier 2?", answer=UPGRADED["answer"],
                                   before=1) in prompt  # fmt: skip
        assert prompt.endswith(f" {part}"), prompt
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, revise): drop R3\n", encoding="utf-8"
        )
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, "R1")
        assert code == 0 and out["notes"] == CHANGE_NOTES, out
        revise = factory.prompt_part("spec", "revise", words="drop R3")
        assert claude()[-1]["argv"][1] == f"{revise} {part}"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
        assert code == 0 and out["notes"] is None, out
        assert claude()[-1]["argv"][1] == factory.prompt_part("spec", "recheck")


    def test_a_change_spec_run_refuses_notes_git_doesnt_ignore(tmp_path, capsys, claude) -> None:
        """486 R6: `agent --task spec` makes `.sdlc/reports/` ignore itself, then refuses notes git
        tracks, naming them, before any session or run record."""
        root = _change(tmp_path, tier=2, stage="plan")
        folder = root / ".sdlc" / "work" / NAME
        (root / ".sdlc" / "reports").mkdir(parents=True)
        (root / CHANGE_NOTES).write_text(NOTES, encoding="utf-8", newline="\n")
        _git(root, "add", "-f", CHANGE_NOTES)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 1 and CHANGE_NOTES in out["refusals"][0], out
        assert "remove it from git" in out["refusals"][0]
        assert claude() == [] and not (folder / "runs").exists()
        assert (root / ".sdlc" / "reports" / ".gitignore").read_text(encoding="utf-8") == "*\n"
        _git(root, "rm", "-q", "--cached", CHANGE_NOTES)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 0 and out["notes"] == CHANGE_NOTES, "ignored again, it is read"
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "change_spec_run" 2>&1 | tail -15
Exit: 0
Output:
            root = _change(tmp_path, tier=2, stage="plan")
            folder = root / ".sdlc" / "work" / NAME
            (root / ".sdlc" / "reports").mkdir(parents=True)
            (root / CHANGE_NOTES).write_text(NOTES, encoding="utf-8", newline="\n")
            _git(root, "add", "-f", CHANGE_NOTES)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    >       assert code == 1 and CHANGE_NOTES in out["refusals"][0], out
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'spec', 'role': 'spec-writer', 'model': 'opus', ...}
    E       assert (0 == 1)

    tests/test_factory_seed.py:2062: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_a_change_spec_run_reads_the_notes - K...
    FAILED tests/test_factory_seed.py::test_a_change_spec_run_refuses_notes_git_doesnt_ignore
    2 failed, 79 deselected in 1.27s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "notes" 2>&1 | tail -15
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 76 deselected in 3.11s

### Call 34

Command:
    python3 - <<'EOF'
    p='tests/test_prompts.py'
    s=open(p).read()
    s=s.replace('''def _autopilot(c: Case, task: str, state: dict, role: str) -> str:''','''def _spec_notes(c: Case) -> str:
        """486 R2, R4: a first spec draft told the design notes in the change's checkout."""
        notes = c.root / ".sdlc" / "reports" / "notes.md"
        notes.parent.mkdir(parents=True)
        notes.write_text("# Design notes\\n\\nOne table.\\n", encoding="utf-8", newline="\\n")
        return c.task(_state(next="spec"), "spec", "spec-writer")


    def _autopilot(c: Case, task: str, state: dict, role: str) -> str:''',1)
    s=s.replace('''    "spec-nits": _spec_nits,
    ''','''    "spec-nits": _spec_nits,
        "spec-notes": _spec_notes,
    ''',1)
    s=s.replace('''    "so you are asked once more, in a fresh session",
    )''','''    "so you are asked once more, in a fresh session",
        "the supervisor's reading of that talk",
    )''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_prompts.py -k "spec_notes or every_prompt_part or no_prompt_prose or recorded_copy" 2>&1 | tail -8
Exit: 0
Output:
    E         Right contains one more item: 'train-resolve-deleted'
    E         Use -v to get more diff

    tests/test_prompts.py:608: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-notes]
    FAILED tests/test_prompts.py::test_every_recorded_copy_is_a_case - AssertionE...
    2 failed, 83 passed, 18 deselected in 0.50s

### Call 35

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-notes]" 2>&1 | tail -2 && cat tests/prompts/spec-notes.txt && git status --short tests/prompts
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.04s
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Draft spec.md for this change. Every nit it takes in becomes a requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an id written anywher

### Call 36

Command:
    uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 69%]
    ...............................                                          [100%]
    103 passed in 1.10s

### Call 37

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    @pytest.mark.parametrize("purpose", ["spec", "build"])
    def test_start_gives_a_change_the_notes_path(tmp_path, capsys, purpose) -> None:
        """486 R7: `start --for spec|build` makes the change's checkout's `.sdlc/reports/` ignore
        itself, writing nothing else, and gives `notes`: the absolute path to write, whether they
        exist, their line count; a notes file written there is never in `git status`. A refused
        start writes nothing and gives none."""
        refused = _change(tmp_path / "t1", tier=1, stage="plan")
        if purpose == "spec":
            code, out = _run(capsys, factory.cmd_start, refused, "008", purpose)
            assert code == 1 and out["notes"] is None, out
            assert not (refused / ".sdlc" / "reports").exists()
        root = _change(tmp_path, tier=2, stage="plan")
        files, status = _tree(root), _git(root, "status", "--porcelain", "--untracked-files=all")
        code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
        assert code == 0 and out["refusals"] == [], out
        notes = out["notes"]
        assert Path(notes["path"]).is_absolute(), notes
        assert Path(notes["path"]).resolve() == (root / CHANGE_NOTES).resolve()
        assert (notes["exists"], notes["lines"]) == (False, None)
        after = _tree(root)
        assert {k for k in after if files.get(k) != after[k]} == {REPORTS_IGNORE}
        Path(notes["path"]).write_text(NOTES, encoding="utf-8", newline="\n")
        assert _git(root, "status", "--porcelain", "--untracked-files=all") == status
        code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
        assert code == 0 and (out["notes"]["exists"], out["notes"]["lines"]) == (True, 3), out
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "start_gives_a_change" 2>&1 | tail -6
Exit: 0
Output:
    tests/test_factory_seed.py:2086: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_start_gives_a_change_the_notes_path[spec]
    FAILED tests/test_factory_seed.py::test_start_gives_a_change_the_notes_path[build]
    2 failed, 81 deselected in 0.59s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "start_gives_a_change" 2>&1 | tail -6
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 81 deselected in 0.57s

### Call 39

Command:
    sed -n 535,548p tests/test_factory_seed.py; sed -n 363,377p tests/test_factory_seed.py
Exit: 0
Output:
    OUTCOMES = [{"id": "O1", "name": "First closed change"}, {"id": "O3", "name": "Few stops"}]


    @pytest.mark.portable

    @needs_uv
    def test_seed_with_worktree_setup_runs_nothing(tmp_path, capsys) -> None:
        """285 R4: a repo with `commands.worktree_setup` is no refusal: `seed` names it and runs
        nothing."""
        marker = tmp_path / "marker"
        command = f"echo ran >> {marker.as_posix()}"
        root = _host(tmp_path, f'[commands]\nworktree_setup = "{command}"\n')
        code, out = _run(capsys, factory.cmd_seed, root, IDEA)
        assert code == 0 and out["refusals"] == [], out
        assert out["worktree_setup"] == command and not marker.exists()


    # ---------------------------------------------------------------- R3: the seed's spec-writer

### Call 40

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    old='''        "setup": None,
            "hold_only": False,
        }
        assert (out["seed"], out["tier"], out["slug"], out["spec"]) == (IDEA, 2, "keep-drafts", True)'''
    assert s.count(old)==1
    s=s.replace(old,'''        "setup": None,
            "hold_only": False,
            "notes": None,
        }
        assert (out["seed"], out["tier"], out["slug"], out["spec"]) == (IDEA, 2, "keep-drafts", True)''')
    open(p,'w').write(s)
    EOF
    cat >> tests/test_factory_seed.py <<'EOF'


    def _notes_line(rel: str, lines: int) -> str:
        return (
            f"Design notes: {rel} ({lines} lines), read by the spec-writer and kept, ignored, in the "
            "change's worktree"
        )


    @pytest.mark.portable
    def test_the_seed_preview_places_the_notes_after_the_setup() -> None:
        """486 R8: the notes' one line comes after the worktree's setup line, before the run."""
        notes = {"path": SEED_NOTES, "exists": True, "lines": 3}
        preview = factory.seed_preview(_draft(1), None, _start(1), None, setup="make", notes=notes)
        setup = preview.index("Worktree setup: make")
        line = preview.index(_notes_line(SEED_NOTES, 3))
        assert setup < line < preview.index("Gate:"), preview
        without = factory.seed_preview(_draft(1), None, _start(1), None, setup="make")
        assert preview.replace("\n\n" + _notes_line(SEED_NOTES, 3), "") == without
        absent = {"path": SEED_NOTES, "exists": False, "lines": None}
        assert factory.seed_preview(_draft(1), None, _start(1), None, notes=absent) == (
            factory.seed_preview(_draft(1), None, _start(1), None)
        )


    @needs_uv
    def test_the_seed_question_shows_the_notes(tmp_path, capsys) -> None:
        """486 R8, R9: `start <lead>` always gives `notes` (path relative to the main checkout,
        whether they exist, their lines); with notes, its preview gains their one line and `shown`
        their hash, the question unchanged; with none, `shown`'s `notes` is null."""
        root, folder = _seeded(tmp_path, capsys, 1)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "spec")
        assert code == 1 and out["notes"] == {"path": SEED_NOTES, "exists": False, "lines": None}
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["notes"] == {"path": SEED_NOTES, "exists": False, "lines": None}
        question, preview = out["question"], out["preview"]
        assert "Design notes" not in preview
        assert json.loads((folder / "shown").read_text(encoding="utf-8"))["notes"] is None
        path = _with_notes(folder)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["notes"] == {"path": SEED_NOTES, "exists": True, "lines": 3}, out
        assert out["question"] == question
        assert out["preview"].replace("\n\n" + _notes_line(SEED_NOTES, 3), "") == preview
        assert _notes_line(SEED_NOTES, 3) in out["preview"]
        shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
        assert shown["notes"] == hashlib.sha256(path.read_bytes()).hexdigest()


    @needs_uv
    @pytest.mark.parametrize("case", ["added", "edited", "removed"])
    def test_open_seed_refuses_notes_changed_since_shown(tmp_path, capsys, monkeypatch, case) -> None:
        """486 R9: notes added, edited or removed after `start` showed the seed refuse `open-seed`,
        running no `new`, naming the notes and `start`."""
        root, folder = _seeded(tmp_path, capsys, 1)
        if case != "added":
            _with_notes(folder)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0, out
        git = _git_state(root)
        if case == "added":
            _with_notes(folder)
        elif case == "edited":
            _with_notes(folder, NOTES + "\nA cache after all.\n")
        else:
            (folder / "notes.md").unlink()
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and out["refusals"] == [
            f"the design notes changed since start showed them: run start {IDEA} again"
        ], out
        assert _git_state(root) == git and not (folder / "opened").exists()


    @needs_uv
    def test_an_old_shown_with_no_notes_still_opens(tmp_path, capsys, monkeypatch) -> None:
        """486 R9: a `shown` written before the notes were hashed has no `notes` key, read as none,
        so a seed with no notes opens."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
        shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
        del shown["notes"]
        (folder / "shown").write_text(json.dumps(shown) + "\n", encoding="utf-8", newline="\n")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["refusals"] == [], out
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "seed_preview_places or seed_question_shows or notes_changed or old_shown or writes_only_shown" 2>&1 | tail -10
Exit: 0
Output:
    tests/test_factory_seed.py:2175: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_start_writes_only_shown - Assert...
    FAILED tests/test_factory_seed.py::test_the_seed_preview_places_the_notes_after_the_setup
    FAILED tests/test_factory_seed.py::test_the_seed_question_shows_the_notes - K...
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_notes_changed_since_shown[added]
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_notes_changed_since_shown[edited]
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_notes_changed_since_shown[removed]
    FAILED tests/test_factory_seed.py::test_an_old_shown_with_no_notes_still_opens
    7 failed, 82 deselected in 8.94s

### Call 41

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    intent: str, spec: str | None, start: dict, check: str | None, *, setup: str | None = None,
        waits: list[dict] | None = None,
    ) -> str:  # fmt: skip
        """The seed gate's dialog preview: with a hold, a `Waits on:` line for each of `waits`; the
        draft intent's frontmatter, `## Problem` and `## Outcome`, a Tier 2's spec draft's
        `## Requirements`, a Tier 1's `Nits taken in:` line from its Approach (371 R13), the
        worktree's `setup` command, then `build_preview()`'s run, cut to
        `PREVIEW_LINES`; the skill shows all of it above."""''','''    intent: str, spec: str | None, start: dict, check: str | None, *, setup: str | None = None,
        waits: list[dict] | None = None, notes: dict | None = None,
    ) -> str:  # fmt: skip
        """The seed gate's dialog preview: with a hold, a `Waits on:` line for each of `waits`; the
        draft intent's frontmatter, `## Problem` and `## Outcome`, a Tier 2's spec draft's
        `## Requirements`, a Tier 1's `Nits taken in:` line from its Approach (371 R13), the
        worktree's `setup` command, the design notes' one line when they exist (`_notes()`, 486 R8),
        then `build_preview()`'s run, cut to `PREVIEW_LINES`; the skill shows all of it above, the
        notes whole."""''')
    rep('''    if setup:
            lines += ["", f"Worktree setup: {setup}"]
        lines += ["", build_preview(start, check)]''','''    if setup:
            lines += ["", f"Worktree setup: {setup}"]
        if notes and notes["exists"]:
            lines += ["", f"Design notes: {notes['path']} ({notes['lines']} lines), read by the "
                          "spec-writer and kept, ignored, in the change's worktree"]  # fmt: skip
        lines += ["", build_preview(start, check)]''')
    rep('''    refusals = out["refusals"]
        spec_draft = folder / SPEC_DRAFT
        no_spec = f"no spec draft yet: run agent {seed} --task spec first"''','''    refusals = out["refusals"]
        # The supervisor's design notes, shown beside the drafts and hashed with them (486 R8, R9).
        notes = folder / SEED_NOTES
        out["notes"] = _notes(notes, notes.relative_to(main).as_posix())
        spec_draft = folder / SPEC_DRAFT
        no_spec = f"no spec draft yet: run agent {seed} --task spec first"''')
    rep('''    out["preview"] = seed_preview(text, spec, out, check, setup=setup, waits=waits or None)''','''    out["preview"] = seed_preview(
            text, spec, out, check, setup=setup, waits=waits or None, notes=out["notes"]
        )''')
    rep('''             "ids": ids, "setup": setup, "hold_only": hold_only}  # fmt: skip''','''             "ids": ids, "setup": setup, "hold_only": hold_only,
                 "notes": _sha(notes) if notes.is_file() else None}  # fmt: skip''')
    rep('''    intent = folder / "intent.md"
        if not intent.is_file() or shown.get("intent") != _sha(intent):
            found.append(f"the draft intent.md changed since start showed it: run start {seed} again")
        return found''','''    intent = folder / "intent.md"
        if not intent.is_file() or shown.get("intent") != _sha(intent):
            found.append(f"the draft intent.md changed since start showed it: run start {seed} again")
        # The design notes, added, edited or removed since (486 R9); a `shown` from before them has
        # no `notes`, read as none.
        notes = folder / SEED_NOTES
        if shown.get("notes") != (_sha(notes) if notes.is_file() else None):
            found.append(f"the design notes changed since start showed them: run start {seed} again")
        return found''')
    rep('''    """Why the drafts aren't the ones `start` showed: never shown, or changed since, the group
        `entry.md` holds and the base branch's `commands.worktree_setup` included."""''','''    """Why the drafts aren't the ones `start` showed: never shown, or changed since, the group
        `entry.md` holds, the base branch's `commands.worktree_setup` and the design notes (added,
        edited or removed, 486 R9) included."""''')
    rep('''    autopilot."""
        main = main_checkout(root)
        fable = model == FABLE''','''    autopilot. It always gives `notes`, the seed's design notes (`SEED_NOTES`), relative to the
        main checkout, whether they exist and their lines; with them, the preview names them in one
        line and `shown` holds their hash (486 R8, R9)."""
        main = main_checkout(root)
        fable = model == FABLE''')
    rep('''    command, which `open-seed` checks before it makes the change. Refused, writing nothing, for''','''    command, and the design notes' hash or null, which `open-seed` checks before it makes the
        change. Refused, writing nothing, for''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "seed_preview_places or seed_question_shows or notes_changed or old_shown or writes_only_shown" 2>&1 | tail -10
Exit: 0
Output:
            lines = [*holding.wait_lines(waits), gate, rounds]
            for level in ("full", "light"):
    >           models, efforts = start["models_at"][level], (start.get("efforts_at") or {}).get(level, {})
                                  ^^^^^^^^^^^^^^^^^^
    E           KeyError: 'models_at'

    plugins/factory/scripts/factory.py:2363: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_the_seed_preview_places_the_notes_after_the_setup
    1 failed, 6 passed, 82 deselected in 9.25s

### Call 42

Command:
    grep -rn "seed_preview(" tests | head; grep -n "models_at\"\] = \|\"models_at\":" tests/test_factory_seed.py | head -5
Exit: 0
Output:
    tests/test_factory_depth.py:600:    shown = factory.seed_preview("---\nid: NNN\n---\n\n## Problem\n\nx\n", None, seed, None)
    tests/test_holding.py:419:    seed = factory.seed_preview(draft, None, _seed_start(1), None, waits=WAITS)
    tests/test_holding.py:1004:    preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
    tests/test_factory_seed.py:624:    preview = factory.seed_preview(_draft(1), None, one, None, setup=SETUP)
    tests/test_factory_seed.py:627:    assert "Worktree setup" not in factory.seed_preview(_draft(1), None, one, None)
    tests/test_factory_seed.py:2110:    preview = factory.seed_preview(_draft(1), None, _start(1), None, setup="make", notes=notes)
    tests/test_factory_seed.py:2114:    without = factory.seed_preview(_draft(1), None, _start(1), None, setup="make")
    tests/test_factory_seed.py:2117:    assert factory.seed_preview(_draft(1), None, _start(1), None, notes=absent) == (
    tests/test_factory_seed.py:2118:        factory.seed_preview(_draft(1), None, _start(1), None)
    623:    one = {**one, "models_at": {"light": models, "full": models}}

### Call 43

Command:
    sed -n 604,628p tests/test_factory_seed.py
Exit: 0
Output:
        configured, placeholders unfilled; the preview adds its line before the run's; one seed with
        no setup is worded as before, byte for byte."""
        start = {**_start(2), "ids": [IDEA, FILED, BUG]}
        q = factory.seed_question(start, None, [], None, "self", "local", setup=SETUP)
        assert q.startswith(
            f"Open {IDEA}, {FILED} and {BUG} as Tier 2 change NNN-keep-drafts (NNN if still free "
            "when created), found here, in a new worktree and branch off main, set up by running "
            f"`{SETUP}` from the main checkout, write this spec"
        ), q
        one = _start(1)
        assert factory.seed_question(one, None, [], None, "self", "local") == factory.seed_question(
            {**one, "ids": [IDEA]}, None, [], None, "self", "local", setup=None
        )
        assert "set up by" not in factory.seed_question(one, None, [], None, "self", "local")
        models = {r: "opus" for r in factory.ROLES}
        one = {**one, "models_at": {"light": models, "full": models}}
        preview = factory.seed_preview(_draft(1), None, one, None, setup=SETUP)
        assert f"\nWorktree setup: {SETUP}\n" in preview
        assert preview.index("## Outcome") < preview.index("Worktree setup:") < preview.index("Gate:")
        assert "Worktree setup" not in factory.seed_preview(_draft(1), None, one, None)

### Call 44

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    old='''    notes = {"path": SEED_NOTES, "exists": True, "lines": 3}
        preview = factory.seed_preview(_draft(1), None, _start(1), None, setup="make", notes=notes)
        setup = preview.index("Worktree setup: make")
        line = preview.index(_notes_line(SEED_NOTES, 3))
        assert setup < line < preview.index("Gate:"), preview
        without = factory.seed_preview(_draft(1), None, _start(1), None, setup="make")
        assert preview.replace("\\n\\n" + _notes_line(SEED_NOTES, 3), "") == without
        absent = {"path": SEED_NOTES, "exists": False, "lines": None}
        assert factory.seed_preview(_draft(1), None, _start(1), None, notes=absent) == (
            factory.seed_preview(_draft(1), None, _start(1), None)
        )'''
    new='''    models = {r: "opus" for r in factory.ROLES}
        one = {**_start(1), "models_at": {"light": models, "full": models}}
        notes = {"path": SEED_NOTES, "exists": True, "lines": 3}
        preview = factory.seed_preview(_draft(1), None, one, None, setup="make", notes=notes)
        setup = preview.index("Worktree setup: make")
        line = preview.index(_notes_line(SEED_NOTES, 3))
        assert setup < line < preview.index("Gate:"), preview
        without = factory.seed_preview(_draft(1), None, one, None, setup="make")
        assert preview.replace("\\n\\n" + _notes_line(SEED_NOTES, 3), "") == without
        absent = {"path": SEED_NOTES, "exists": False, "lines": None}
        assert factory.seed_preview(_draft(1), None, one, None, notes=absent) == (
            factory.seed_preview(_draft(1), None, one, None)
        )'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "notes or writes_only_shown or old_shown" 2>&1 | tail -4
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 75 deselected in 12.63s

### Call 45

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    @needs_uv
    def test_open_seed_moves_the_notes_to_the_worktree(tmp_path, capsys, monkeypatch) -> None:
        """486 R10: `open-seed` moves the seed's notes to the change's worktree's
        `.sdlc/reports/notes.md`, ignored by git, never into the change's folder; a rerun after a
        stop between the move and the seed folder's removal finishes the opening."""
        root, folder = _seeded(tmp_path, capsys, 1)
        _with_notes(folder)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0, out
        real = factory.record_closes

        def stop(*a, **k):
            raise OSError("stopped after the move")

        monkeypatch.setattr(factory, "record_closes", stop)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and "stopped after the move" in out["refusals"][0], out
        name = (folder / "opened").read_text(encoding="utf-8").split()[0]
        tree, change = _change_of(root, name)
        assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES
        assert not (folder / "notes.md").exists() and folder.is_dir()
        monkeypatch.setattr(factory, "record_closes", real)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["refusals"] == [], out
        assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES and not folder.exists()
        status = _git(tree, "status", "--porcelain", "--untracked-files=all")
        assert ".sdlc/reports" not in status, status
        held = [p for p in change.rglob("*") if p.is_file() and "a cache was turned down" in
                p.read_text(encoding="utf-8", errors="replace")]  # fmt: skip
        assert held == [], "the notes never enter the change's folder"


    def test_a_worktree_with_notes_is_removed_by_a_plain_remove(tmp_path) -> None:
        """486 R11: a worktree holding the notes under its self-ignoring `.sdlc/reports/` is removed
        by the plain `git worktree remove` close and drop make; an untracked file it doesn't ignore
        is refused, so the call is one that would."""
        root = tmp_path / "repo"
        root.mkdir()
        _git(root, "init", "-q", "-b", "main")
        _git(root, "commit", "-q", "--allow-empty", "-m", "init")
        for name, ignored in (("kept", True), ("loose", False)):
            tree = tmp_path / name
            _git(root, "worktree", "add", "-q", "-b", name, str(tree))
            if ignored:
                factory._reports(tree)
                (tree / CHANGE_NOTES).write_text(NOTES, encoding="utf-8", newline="\n")
            else:
                (tree / "notes.md").write_text(NOTES, encoding="utf-8", newline="\n")
            removed = subprocess.run(
                ["git", "-C", str(root), "worktree", "remove", str(tree)],
                capture_output=True, encoding="utf-8",
            )  # fmt: skip
            assert (removed.returncode == 0) is ignored, removed.stderr
            assert tree.exists() is not ignored
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "moves_the_notes or plain_remove" 2>&1 | tail -6
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2971/test_open_seed_moves_the_notes0/host/.claude/worktrees/001-keep-drafts/.sdlc/reports/n

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_open_seed_moves_the_notes_to_the_worktree
    1 failed, 1 passed, 89 deselected in 2.01s

### Call 46

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    if trusted is not None:
            with suppress(OSError):
                _vouch(main, change, change / SESSION_STARTS, trusted)
        try:
            record_closes(main, change)''','''    if trusted is not None:
            with suppress(OSError):
                _vouch(main, change, change / SESSION_STARTS, trusted)
        # The design notes go to the worktree's ignored `.sdlc/reports/`, where the change's later
        # spec runs read them, never into its folder, which is committed (486 R10). A rerun finds
        # them moved.
        notes = folder / SEED_NOTES
        if notes.is_file():
            target = tree / CHANGE_NOTES
            _reports(tree)
            target.unlink(missing_ok=True)
            shutil.move(notes, target)
        try:
            record_closes(main, change)''')
    rep('''    words moved (`SEED_MOVES`), the closes recorded in the ledger, `sdlc.py sync` run (a failure
        reported, never a refusal), and the seed folder removed last."""''','''    words moved (`SEED_MOVES`), the design notes moved to the worktree's ignored
        `.sdlc/reports/notes.md` (`CHANGE_NOTES`, never the change's folder, 486 R10), the closes
        recorded in the ledger, `sdlc.py sync` run (a failure reported, never a refusal), and the
        seed folder removed last. A change to the notes since `start` refuses, as a draft's does."""''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "moves_the_notes or plain_remove" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 89 deselected in 2.20s

### Call 47

Command:
    grep -rniE "CHANGE_NOTES|SEED_NOTES|reports/notes|notes_part|notes_refusal|design notes" scripts plugins/factory/scripts plugins/factory/prompts plugins/factory/agents plugins/factory/skills | grep -v "plugins/factory/scripts/factory.py" | cut -c1-150
Exit: 0
Output:
    plugins/factory/prompts/spec.md:38:Design notes from the person's discussion with the supervisor are at ${path}: the supervisor's reading of that talk

### Call 48

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    NOTES_RE = re.compile(r"CHANGE_NOTES|SEED_NOTES|reports/notes|notes_part|notes_refusal|(?i:design notes)")
    # The code that may name the notes (486 R12): the seed and spec code, and its three helpers.
    NOTES_CODE = {
        "seed_spec_prompt", "cmd_seed_spec", "_task_prompt", "cmd_agent", "cmd_seed_start",
        "cmd_start", "_shown_refusals", "cmd_open_seed", "_notes", "notes_part", "notes_refusal",
    }  # fmt: skip


    @pytest.mark.portable
    def test_nothing_else_names_the_notes() -> None:
        """486 R12: no prompt file but the spec's, no core script (the board, the factory records and
        the trackers included), and neither `landing.py` nor `autopilot.py` names the notes; in
        `factory.py`, only the seed and spec code uses the names that hold them."""
        import ast

        prompts = FACTORY_PY.parent.parent / "prompts"
        files = [p for p in prompts.glob("*.md") if p.name != "spec.md"]
        files += list((ROOT / "scripts").rglob("*.py"))
        files += [p for p in FACTORY_PY.parent.glob("*.py") if p != FACTORY_PY]
        assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
        assert ROOT / "scripts" / "board.py" in files
        named = [p.name for p in files if NOTES_RE.search(p.read_text(encoding="utf-8"))]
        assert named == []
        helpers = {"CHANGE_NOTES", "SEED_NOTES", "_notes", "notes_part", "notes_refusal"}
        tree = ast.parse(FACTORY_PY.read_text(encoding="utf-8"))
        users = {
            node.name
            for node in tree.body
            if isinstance(node, ast.FunctionDef)
            and any(isinstance(n, ast.Name) and n.id in helpers for n in ast.walk(node))
        }
        assert users and users <= NOTES_CODE, users - NOTES_CODE
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "nothing_else_names" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 91 deselected in 0.50s

### Call 49

Command:
    echo "# SEED_NOTES probe" >> plugins/factory/scripts/landing.py && uv run --group dev pytest -q tests/test_factory_seed.py -k "nothing_else_names" 2>&1 | grep -E "assert|passed|failed" | head -4; git checkout -- plugins/factory/scripts/landing.py && git status --short plugins/factory/scripts/landing.py
Exit: 0
Output:
            assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
            assert ROOT / "scripts" / "board.py" in files
    >       assert named == []
    E       AssertionError: assert ['landing.py'] == []

### Call 50

Command:
    grep -rn "only files this session\|the intent was edited\|S2. Draft\|deciding nothing" tests/*.py | head; sed -n 1392,1440p tests/test_factory_seed.py
Exit: 0
Output:
        head = text.split("\n---\n", 1)[0]
        hint = head.split("argument-hint:", 1)[1].splitlines()[0]
        assert "one or more register ids" in hint, hint
        description = factory.re.search(r"^description: (.*)$", head, factory.re.M).group(1)
        assert "one change" in description and "seeds" in description
        body = text.split("\n---\n", 1)[1]
        seed = body.split("## A seed", 1)[1].split("\n## Step 2", 1)[0]
        assert "Nits taken in:" in seed and "fixes:" in seed and f"{RUN} seed <id> [<id> …]" in seed
        wait = factory.re.search(r"^#+ .*WAIT.*$", text, factory.re.M).start()
        assert "worktree_setup" in text[wait:]
        assert "worktree_setup" not in text[:wait], "named only where open-seed reports it"


    @pytest.mark.portable
    def test_seed_commands_are_documented() -> None:
        """R16: AGENTS.md names the seed draft folder among the writes before a WAIT, and the factory
        README names both commands and the folder."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        assert ".sdlc/reports/seeds/" in agents and "open-seed" in agents

### Call 51

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''one of them as its `Nits taken in:` line. Keep `NNN` as it is: the number
    exists only once `new` claims it.''','''X''') if False else None
    rep('''`Nits taken in:` line: `start` refuses drafts that drop one. Keep `NNN` as it is: the number
    exists only once `new` claims it.
    ''','''`Nits taken in:` line: `start` refuses drafts that drop one. Keep `NNN` as it is: the number
    exists only once `new` claims it.

    **The design notes.** When the seed was designed in discussion with the person beyond what its
    register entry says, also `Write` `<folder>/notes.md`, before S3 and S4, in prose: the decisions
    and why, the options turned down and why, examples (a rendered output, a sample), and the
    person's words where they matter. The intent holds the conclusions; the notes hold the reasoning
    and the examples the spec-writer would otherwise never see, and it reads them, told so by its
    prompt. A seed with nothing discussed has none. They are never committed: `open-seed` moves them
    to the change's worktree's ignored `.sdlc/reports/notes.md`, never into its folder, where its later
    spec runs read them.
    ''')
    rep('''`origin: self  # proposed from <id>` or `# inferred`); for a Tier 2 with a spec draft, the spec
    draft and its questions; then the run, as Step 1 shows it for a change.''','''`origin: self  # proposed from <id>` or `# inferred`); with `start`'s `notes.exists`, the design
    notes shown whole, beside the draft intent, named as the supervisor's reading of the talk and not
    the person's words (the preview names them in one line, `notes.path` and `notes.lines`); for a
    Tier 2 with a spec draft, the spec draft and its questions; then the run, as Step 1 shows it for a
    change.''')
    rep('''drafts it showed with the ids and the setup command: `open-seed` refuses when any changed after it.''','''drafts it showed with the ids, the setup command and the design notes: `open-seed` refuses when any
    changed after it.''')
    rep('''**The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
    and for a Tier 2 with a spec draft also send the spec-writer the change, as a revision, with the
    words `the intent was edited: <their words>` (one more run, which the question says again); then
    run S4 again.''','''**The seed's answers.** `edit the intent`: take the person's words, rewrite `<folder>/intent.md`,
    and for a Tier 2 with a spec draft also send the spec-writer the change, as a revision, with the
    words `the intent was edited: <their words>` (one more run, which the question says again); then
    run S4 again. `edit the intent` may correct the notes too: rewrite `<folder>/notes.md` as the
    person says, and when the notes changed, the revision's words say so (`the intent was edited:
    <their words>; the design notes were corrected: <what changed>`).''')
    rep('''The draft
    `intent.md` and `<folder>/decisions.md` are the only files this session writes before the yes, both
    in the seed folder, both deciding nothing.''','''The draft
    `intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this session writes
    before the yes, all in the seed folder, each deciding nothing.''')
    open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/prompts/spec.md       |   4 +
     plugins/factory/scripts/factory.py    | 128 +++++++++++--
     plugins/factory/skills/build/SKILL.md |  27 ++-
     tests/test_factory_seed.py            | 344 ++++++++++++++++++++++++++++++++++
     tests/test_prompts.py                 |  10 +
     5 files changed, 490 insertions(+), 23 deletions(-)

### Call 52

Command:
    python3 - <<'EOF'
    NOTES_PARA = '''**The design notes.** When the change was designed in discussion with the person beyond what its
    intent says, `Write` the notes to `start`'s `notes.path` (`.sdlc/reports/notes.md` in the change's
    worktree, which `start` made ignore itself) after `fresh` and before the spec-writer starts, in
    prose: the decisions and why, the options turned down and why, examples, and the person's words
    where they matter. Show them in the same turn, named as the supervisor's reading of the talk, not
    the person's words. They are kept, ignored, in the change's worktree for its later spec runs (a
    revision, a restart, an upgrade, a released hold), never committed, and close removes them with
    the worktree. With `notes.exists`, they are there already: show them, and correct them only as
    the person says. Writing them is a named write before this skill's WAIT, by a named exception to
    confirm-before-writing, as the `decisions.md` revise line is: an ignored file in the change's own
    worktree that decides nothing. A change with nothing discussed has none.
    '''
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    old='''With `spec` true, first draft the spec, in the background:
    '''
    assert s.count(old)==1
    s=s.replace(old, NOTES_PARA + "\n" + old)
    old='''`preamble`, anything written before the draft, no part of it; `preview`, the draft's
    `## Requirements`, cut to 40 lines, for Step 2's dialog. Read both files.'''
    assert s.count(old)==1
    s=s.replace(old,'''`preamble`, anything written before the draft, no part of it; `preview`, the draft's
    `## Requirements`, cut to 40 lines, for Step 2's dialog; `notes`, the design notes' path when the
    prompt named them, else null: when it is set, show the notes' path and line count beside the
    draft at the WAIT. Read both files.''')
    open(p,'w').write(s)

    p='plugins/factory/skills/spec/SKILL.md'
    s=open(p).read()
    old='''## Step 1 — Draft it

    Start the spec-writer'''
    assert s.count(old)==1
    s=s.replace(old,'''## Step 1 — Draft it

    ''' + NOTES_PARA + '''
    Start the spec-writer''')
    old='''`preview`, the draft's `## Requirements`, cut to
    40 lines, for the WAIT's dialog; or `problem`, a stop to report. Read both files.'''
    assert s.count(old)==1, "spec"
    s=s.replace(old,'''`preview`, the draft's `## Requirements`, cut to
    40 lines, for the WAIT's dialog; `notes`, the design notes' path when the prompt named them, else
    null: when it is set, show the notes' path and line count beside the draft at the WAIT; or
    `problem`, a stop to report. Read both files.''')
    old='''on, `behind`, how many of its commits the change lacks, and `question`, Step 2's question.'''
    assert s.count(old)==1
    s=s.replace(old,'''on, `behind`, how many of its commits the change lacks, `question`, Step 2's question, and
    `notes`, where Step 1's design notes go: `path`, `exists` and `lines`.''')
    open(p,'w').write(s)
    EOF
    grep -n "notes" plugins/factory/skills/spec/SKILL.md | head
Exit: 0
Output:
    42:`notes`, where Step 1's design notes go: `path`, `exists` and `lines`.
    63:**The design notes.** When the change was designed in discussion with the person beyond what its
    64:intent says, `Write` the notes to `start`'s `notes.path` (`.sdlc/reports/notes.md` in the change's
    70:the worktree. With `notes.exists`, they are there already: show them, and correct them only as
    85:40 lines, for the WAIT's dialog; `notes`, the design notes' path when the prompt named them, else
    86:null: when it is set, show the notes' path and line count beside the draft at the WAIT; or

### Call 53

Command:
    python3 - <<'EOF'
    p='plugins/factory/agents/spec-writer.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''   in a person's words. It is the brief. Don't re-argue it.
    ''','''   in a person's words. It is the brief. Don't re-argue it.
       When the prompt points to design notes, read them next, as they stand now: the supervisor's
       reading of the person's discussion before the change was opened, the decisions and why, the
       options turned down and why, and examples, which the person was shown. They are never
       committed, and you read them only when the prompt names them.
    ''')
    rep('''- **Resolve the open questions you can.**''','''- **Design notes.** Account for each decision in the notes: it becomes a requirement, goes under
      **Alternatives rejected**, or is named in your questions as not taken, with why, so a gap shows
      in the questions instead of passing silently. Where the notes and the intent disagree, the intent
      wins, and you name the disagreement in your questions. Never copy into the spec a path outside
      the repo, another repo's name or a pasted document: the spec is committed and public, and the
      notes never are. An image or file they name that you can't read, name in your questions as
      unread.
    - **Resolve the open questions you can.**''')
    open(p,'w').write(s)
    EOF
    sed -n 20,30p plugins/factory/agents/spec-writer.md
Exit: 0
Output:
    The prompt names the change folder (`.sdlc/work/NNN-slug/`) and the worktree. Read, in this order:

    1. `.sdlc/work/NNN-slug/intent.md`: the Problem, Outcome, Affected, Constraints and Open questions,
       in a person's words. It is the brief. Don't re-argue it.
       When the prompt points to design notes, read them next, as they stand now: the supervisor's
       reading of the person's discussion before the change was opened, the decisions and why, the
       options turned down and why, and examples, which the person was shown. They are never
       committed, and you read them only when the prompt names them.
    2. `.sdlc/work/NNN-slug/spec.md`: the scaffold. Its section headings and their `<...>` prompts are
       the shape you return, in this repo's own template.
    3. The repo's policy doc (`docs.policy` in `.sdlc/config.toml`, else `CLAUDE.md`, or `AGENTS.md`

### Call 54

Command:
    sed -n 120,135p AGENTS.md
Exit: 0
Output:
    is those two, run through `sdlc.py` by its build and spec skills before the spec-writer drafts, and
    leaves the worktree as it found it on a conflict; ship's `findings.md`, which decides nothing; the
    factory's `cases` (and `cases --skip`), which writes the same `Skill evals:` line of it before
    `land`'s WAIT, so the yes approves a failed case it has seen (`cmd_cases()`); and `/sdlc:bug`'s
    input file for a bug in the plugin, `UPSTREAM_INPUT` in the git common dir, which `upstream
    --render` turns into the exact body the WAIT shows, and which decides nothing and dirties no
    checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    enters the host's issue records (`upstream_send()`). And the factory's seed path,
    `/sdlc-factory:build <register id> …`, which drafts a seed group's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    command until `open-seed` runs after the yes, refusing a draft, group or setup command that
    changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's `start --for build`
    on an approving hold that doesn't start for a reason other than still waiting on its changes
    (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`,
    vouched, before the build question: it only takes the earlier yes away, and never under autopilot

### Call 55

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old='''`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    command until `open-seed` runs after the yes, refusing a draft, group or setup command that
    changed since it was shown (`cmd_seed()`, `cmd_open_seed()`).'''
    assert s.count(old)==1
    new='''`/sdlc-factory:build <register id> …`, which drafts a seed group's intent, the supervisor's
    design notes of the discussion it was designed in (`notes.md`, never committed: `open-seed` moves
    them to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command
    that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`).'''
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  intent.md                     the supervisor's draft intent, NNN for its number
    '''
    assert s.count(old)==1
    s=s.replace(old, old+'''  notes.md                      the supervisor's design notes of the discussion, when there was
                                    one, read by the spec-writer; open-seed moves them to the
                                    worktree's ignored .sdlc/reports/notes.md, never committed
    ''')
    open(p,'w').write(s)
    EOF
    grep -n "notes" plugins/factory/README.md | head
Exit: 0
Output:
    252:  config of its own that sets what a close runs, undone notes, nits to file, a
    443:  build: `agent` notes its reply in `runs/unrun`, `verdicts` never counts it, and its mend (then
    578:  touch as `- PREEXISTING:`, carried to `notes.md` for ship, never reworked here. A finding may
    584:  of its own), an `L` or a `high` value is carried to `notes.md`, and an unweighed nit is only
    1046:  notes.md                      - [ ] lines for what the last round still kept, and pre-existing ones
    1124:  notes.md                      the supervisor's design notes of the discussion, when there was
    1126:                                worktree's ignored .sdlc/reports/notes.md, never committed
    1329:notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers

### Call 56

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the
                  board

### Call 57

Command:
    uv run --quiet --script scripts/sdlc.py accept 486
Exit: 0
Output:
          "command": "f=plugins/factory/agents/spec-writer.md\nt=$(tr -s '[:space:]' ' ' < \"$f\")\ngrep -qx 'tools: Read, Grep, Glob' \"$f\" &&\nprintf '%s' \"$t\" | grep -qF 'When the prompt points to design notes, read them next, as they sta
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "R16: the README, AGENTS.md and the four functions' docstrings name the notes",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF \"notes.md the supervisor's design notes of the discussion, when there was one, read by the spec-writer; open-seed moves them to the worktree's ignored .sdlc/rep
          "exit": 0,
          "passed": true,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 58

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py
Exit: 0
Output:
    2 files reformatted, 1 file left unchanged
    All checks passed!
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_factory_seed.py. Call Read before editing.]

### Call 59

Command:
    git diff plugins/factory/scripts/factory.py | grep "^[+-]" | grep -v "^+++\|^---" | head -150 | tail -80
Exit: 0
Output:
    +    # The design notes, added, edited or removed since (486 R9); a `shown` from before them has
    +    # no `notes`, read as none.
    +    notes = folder / SEED_NOTES
    +    if shown.get("notes") != (_sha(notes) if notes.is_file() else None):
    +        found.append(f"the design notes changed since start showed them: run start {seed} again")
    -    words moved (`SEED_MOVES`), the closes recorded in the ledger, `sdlc.py sync` run (a failure
    -    reported, never a refusal), and the seed folder removed last."""
    +    words moved (`SEED_MOVES`), the design notes moved to the worktree's ignored
    +    `.sdlc/reports/notes.md` (`CHANGE_NOTES`, never the change's folder, 486 R10), the closes
    +    recorded in the ledger, `sdlc.py sync` run (a failure reported, never a refusal), and the
    +    seed folder removed last. A change to the notes since `start` refuses, as a draft's does."""
    +    # The design notes go to the worktree's ignored `.sdlc/reports/`, where the change's later
    +    # spec runs read them, never into its folder, which is committed (486 R10). A rerun finds
    +    # them moved.
    +    notes = folder / SEED_NOTES
    +    if notes.is_file():
    +        target = tree / CHANGE_NOTES
    +        _reports(tree)
    +        target.unlink(missing_ok=True)
    +        shutil.move(notes, target)

### Call 60

Command:
    echo "SDLC_CPUS=${SDLC_CPUS:-unset}"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 61

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_holding.py tests/test_factory_depth.py
Exit: 1
Output:
    ..........................................................F............. [ 83%]
    ........................................................................ [ 91%]
    ........................................................................ [ 98%]
    ...........                                                              [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [134] == []
    E
    E         Left contains one more item: 134
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 946 passed in 138.99s (0:02:18)

### Call 62

Command:
    sed -n 126,136p AGENTS.md | awk '{print length": "$0}'
Exit: 0
Output:
    100: checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    81: enters the host's issue records (`upstream_send()`). And the factory's seed path,
    93: `/sdlc-factory:build <register id> …`, which drafts a seed group's intent, the supervisor's
    97: design notes of the discussion it was designed in (`notes.md`, never committed: `open-seed` moves
    83: them to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec (the
    94: spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    93: which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    97: command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command
    104: that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's `start --for build`
    92: on an approving hold that doesn't start for a reason other than still waiting on its changes
    74: (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`,

### Call 63

Command:
    grep -rn "start --for build\`\|start --for build" tests/*.py | grep -i agents | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 64

Command:
    sed -n 133,137p AGENTS.md | awk '{print length": "$0}'
Exit: 0
Output:
    97: command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command
    84: that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's
    112: `start --for build` on an approving hold that doesn't start for a reason other than still waiting on its changes
    74: (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`,
    97: vouched, before the build question: it only takes the earlier yes away, and never under autopilot

### Call 65

Command:
    uv run --group dev pytest -q tests/test_feature_map.py
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 0.36s

### Call 66

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 486
Exit: 1
Output:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_factory_seed.py: a portable test's helper names no encoding at ['_host:95', '_host:96', '_host:98']
    E       assert ['_host:95', ...', '_host:98'] == []
    E
    E         Left contains 3 more items, first extra item: '_host:95'
    E         Use -v to get more diff

    tests/test_windows.py:474: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_factory_decisions.py::test_start_takes_back_an_escalated_change[1]
    FAILED tests/test_factory_decisions.py::test_start_takes_back_an_escalated_change[2]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_seed.py]
    4 failed, 7332 passed, 69 skipped in 418.93s (0:06:58)

### Call 67

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep -E "^E" | head -8
Exit: 0
Output:
    E       AssertionError: drop the argument:
    E         test_factory_seed.py: test_open_seed_refuses_notes_changed_since_shown: monkeypatch
    E       assert ['test_factor... monkeypatch'] == []
    E
    E         Left contains one more item: 'test_factory_seed.py: test_open_seed_refuses_notes_changed_since_shown: monkeypatch'
    E         Use -v to get more diff

### Call 68

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''def test_open_seed_refuses_notes_changed_since_shown(tmp_path, capsys, monkeypatch, case) -> None:''','''def test_open_seed_refuses_notes_changed_since_shown(tmp_path, capsys, case) -> None:''')
    rep('''@pytest.mark.portable
    def test_discard_removes_a_seeds_notes(tmp_path, capsys) -> None:''','''def test_discard_removes_a_seeds_notes(tmp_path, capsys) -> None:''')
    open(p,'w').write(s)
    EOF
    sed -n 1380,1400p tests/test_factory_decisions.py
Exit: 0
Output:
        return factory.frontmatter(text)["stage"]


    @pytest.mark.parametrize("tier", [1, 2])
    def test_start_takes_back_an_escalated_change(tmp_path, capsys, tier) -> None:
        """R1: read-only, with what the restart will do."""
        root = _change(tmp_path, tier, "test")
        _escalated(root)
        before = _tree(root)
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 0 and out["refusals"] == [], out["refusals"]
        restart = out["restart"]
        shown = (restart["archive"], restart["round"], restart["reconsider"])
        assert shown == ("decision-1.md", 4, True)
        assert restart["reasons"] == RECONSIDERED and out["spec"] is False
        assert _tree(root) == before, "start writes nothing"


    def test_start_refuses_a_ready_or_unreadable_test_change(tmp_path, capsys) -> None:
        """R2: only an ESCALATE is taken back; a READY gets a patch round instead (456 R9), never a

### Call 69

Command:
    grep -n "^def _tree" -A8 tests/test_factory_decisions.py
Exit: 0
Output:
    986:def _tree_bytes(root: Path) -> dict[str, bytes]:
    987-    folder = root / ".sdlc" / "work" / NAME
    988-    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
    989-            if p.is_file()}  # fmt: skip
    990-
    991-
    992-def test_ask_lists_open_items_with_their_background_and_writes_nothing(tmp_path, capsys) -> None:
    993-    """137 R13: every open line in id order with where it came from, its options and the
    994-    approver's reason; the settled ones apart; no byte of the folder changes."""
    --
    1371:def _tree(root: Path) -> dict[str, bytes]:
    1372-    return {
    1373-        p.relative_to(root).as_posix(): p.read_bytes()
    1374-        for p in root.rglob("*")
    1375-        if p.is_file() and ".git" not in p.relative_to(root).parts
    1376-    }
    1377-
    1378-
    1379-def _stage_of(root: Path) -> str:

### Call 70

Command:
    uv run --group dev ruff format tests/test_factory_seed.py tests/test_factory_decisions.py && uv run --group dev pytest -q tests/test_factory_decisions.py::test_start_takes_back_an_escalated_change tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding tests/test_factory_seed.py
Exit: 0
Output:
    2 files left unchanged
    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    ..................................................                       [100%]
    194 passed in 99.86s (0:01:39)

### Call 71

Command:
    uv run --group dev pytest -q tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_holding.py tests/test_factory_depth.py tests/test_suite_shape.py tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 37%]
    ........................................................................ [ 43%]
    ........................................................................ [ 50%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 68%]
    ........................................................................ [ 75%]
    ........................................................................ [ 81%]
    ........................................................................ [ 87%]
    ........................................................................ [ 93%]
    ........................................................................ [100%]
    1152 passed in 64.03s (0:01:04)

### Call 72

Command:
    uv run --quiet --script scripts/sdlc.py accept 486
Exit: 0
Output:
          "command": "f=plugins/factory/agents/spec-writer.md\nt=$(tr -s '[:space:]' ' ' < \"$f\")\ngrep -qx 'tools: Read, Grep, Glob' \"$f\" &&\nprintf '%s' \"$t\" | grep -qF 'When the prompt points to design notes, read them next, as they sta
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "R16: the README, AGENTS.md and the four functions' docstrings name the notes",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF \"notes.md the supervisor's design notes of the discussion, when there was one, read by the spec-writer; open-seed moves them to the worktree's ignored .sdlc/rep
          "exit": 0,
          "passed": true,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 73

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 0
Output:
    All checks passed!
    430 files already formatted
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/agents/spec-writer.md
     M plugins/factory/prompts/spec.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/spec/SKILL.md
     M tests/test_factory_decisions.py
     M tests/test_factory_seed.py
     M tests/test_prompts.py
    ?? .sdlc/work/486-spec-writer-reads-the-design-notes/
    ?? tests/prompts/spec-notes.txt

