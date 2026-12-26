# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 32beac02-4f38-4c3c-8919-a9857bc31791
Task: build

### Call 1

Command:
    ls .sdlc/work/597-plan-is-the-builders-choice/ && cat .sdlc/work/597-plan-is-the-builders-choice/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green.
      pytest includes the new tests in `tests/test_output_checks.py`, `tests/test_stage_lifecycle.py`,
      `tests/test_metrics.py`, `tests/test_board.py` and `tests/test_land.py`.
    - `uv run --group dev pytest -q tests/test_output_checks.py tests/test_stage_lifecycle.py tests/test_sdlc.py`:
      green. These are the fast tests of the rule itself.
    - `uv run --quiet --script scripts/sdlc.py vet --strict` in the main checkout exits 0, and
      `sdlc.py drift` reports nothing (after `sdlc.py record`).
    - `uv run --quiet --script scripts/sdlc.py accept NNN` from the change's worktree runs the four
      `checks.md` sections: each exits 0.
    - The person's, paid: one factory Tier 2 build of a real change (`/sdlc-factory:build`). Healthy:
      the builder writes a `plan.md` or doesn't, the run is never stopped on the plan, `status` and
      the board show no `plan~` for it, and `/sdlc-factory:land` lands it with `Sdlc-Spec: … plan=0`
      or `plan=1` on its `Close` commit.
    - The person's, paid: `sdlc.py run-cases` for the factory's build skill, if its cases touch the
      plan's wording.

    ?? .sdlc/work/597-plan-is-the-builders-choice/
    13d6dfd6 Close 594-landing-scans-every-pushed-file
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register

### Call 2

Command:
    git grep -n -e 'first_build' -e 'upgraded_build' -e 'owes_plan' -e 'PLAN_REQUIRED_FROM' -e 'builder_started' -e 'BUILDER_SESSIONS' -e 'UPGRADE_SCAFFOLDS' -e 'spec_line' -e '_spec_trailer' -- scripts plugins tests | grep -v '^tests/.*fixtures'
Exit: 0
Output:
    tests/test_retro.py:4652:def _spec_trailer(**fields) -> str:
    tests/test_retro.py:4669:    _close(root, "001-keep-one-draft", tier=2, trailers=(_spec_trailer(**REVISED_ONLY),))
    tests/test_retro.py:4670:    _close(root, "002-draft-titles", tier=2, trailers=(_spec_trailer(**FAILED_EVERYWHERE),))
    tests/test_retro.py:4672:           trailers=(_spec_trailer(requirements=4, model="hand"),))  # fmt: skip
    tests/test_sdlc.py:305:def _first_build(root: Path, **files: str) -> Path:
    tests/test_sdlc.py:330:def test_check_leaves_out_the_template_plan_during_a_live_first_build(tmp_path, step) -> None:
    tests/test_sdlc.py:333:    _first_build(tmp_path, **({"runs__step.md": step} if step else {}))
    tests/test_sdlc.py:342:def test_the_template_plan_shows_once_the_first_build_is_not_live(tmp_path, case) -> None:
    tests/test_sdlc.py:351:    d = _first_build(tmp_path, **files)
    tests/test_sdlc.py:361:def _upgraded_build(root: Path, **files: str) -> Path:
    tests/test_sdlc.py:385:def test_check_leaves_out_the_template_plan_during_a_live_upgraded_build(tmp_path) -> None:
    tests/test_sdlc.py:388:    d = _upgraded_build(tmp_path)
    tests/test_sdlc.py:402:def test_the_template_plan_shows_once_the_upgraded_build_is_not_live(tmp_path, case) -> None:
    tests/test_sdlc.py:411:    d = _upgraded_build(tmp_path, **files)
    tests/test_sdlc.py:423:def test_a_live_first_build_hides_no_other_problem(tmp_path) -> None:
    tests/test_sdlc.py:425:    d = _first_build(tmp_path)
    tests/test_stage_lifecycle.py:364:    "sdlc.artifact_gaps plan": ("owes_plan", (2,), None, _owes("plan.md")),
    tests/test_stage_lifecycle.py:390:        "owes_spec": (late | {"design"},) * 2, "owes_plan": (late,) * 2,
    tests/test_stage_lifecycle.py:450:    (sdlc, "SPEC_REQUIRED_FROM", "owes_spec"), (sdlc, "PLAN_REQUIRED_FROM", "owes_plan"),
    tests/test_stage_lifecycle.py:805:        "closing._spec_trailer closing._use_lines closing._step_verify closing.measure_change "

### Call 3

Command:
    sed -n 80,95p scripts/run_records.py; echo ----; sed -n 195,210p scripts/run_records.py; echo ---; sed -n 260,275p scripts/run_records.py; echo ----; sed -n 795,880p scripts/run_records.py; echo ----; sed -n 1545,1600p scripts/run_records.py; echo; sed -n 3125,3145p scripts/run_records.py
Exit: 0
Output:
    # The record, in the change's folder: beside the factory's round files, and matched by none of
    # their readers (`round-*`, `*.gate.md`).
    HAND_GATE = Path("build") / "gate.md"
    # A run's records by the paths a host's ignore rule could catch (335): `sdlc.py`'s `PROBE_PATHS`
    # asks git about each, so a rule on `runs/`, `build/`, `reviews/` or one record is named before
    # a change opens, and ship refuses a folder that would land without it. Relative to the change's
    # folder, `/`-separated; a round's files by round 1's names, which every run writes first.
    RECORD_PROBES = (
        DECISION_FILE,
        LEDGER_FILE,
        BUILDER_SESSIONS.as_posix(),
        COSTS.as_posix(),
        STEP.as_posix(),
        HAND_GATE.as_posix(),
        (HAND_GATE.parent / "round-1.md").as_posix(),
        (Path("reviews") / "round-1" / VERIFIED).as_posix(),
    )


    # The records ledger: one JSON line for each version of a gate, build or accept record the script

### Call 4

Command:
    sed -n 1815,1900p scripts/sdlc.py; echo -----; sed -n 2880,2950p scripts/sdlc.py
Exit: 0
Output:
                            "kind": "unfilled artifact",
                            "detail": f"{name} is still the template at stage: {stage}",
                        }
                    )
            # Not at stage: plan — an intent being drafted is *supposed* to look like the
            # template, and a tool whose own `new` produces something that instantly fails `vet`
            # teaches you to ignore it. Age in `status` is what surfaces a stub left here.
            if stage != "plan" and is_unfilled(folder / "intent.md"):
                problems.append(
                    {
                        "dir": where,
                        "kind": "unfilled artifact",
                        "detail": f"intent.md is still the template at stage: {stage}",
                    }
                )
            # What `sync`, `ship` and `close` would refuse (428), once the intent is being written.
            if not is_unfilled(folder / "intent.md"):
                for g in artifact_gaps(folder, root, "vet"):
                    # A spec or plan missing or left as the template is reported above already.
                    if g["detail"] in (f"no {g['file']}", f"{g['file']} is still the template"):

### Call 5

Command:
    grep -n -e 'def analyze' -e '"unfilled"' -e '"artifacts"' -e 'def is_unfilled' -e 'def _scaffold_left' -e 'def run_mode' scripts/sdlc.py scripts/board.py scripts/run_records.py | head -50
Exit: 0
Output:
    scripts/sdlc.py:1585:        "artifacts": sorted(p.name for p in path.glob("*.md")),
    scripts/sdlc.py:1795:def _scaffold_left(text: str, root: Path, name: str) -> list[str]:
    scripts/sdlc.py:1978:def is_unfilled(path: Path) -> bool:
    scripts/sdlc.py:2854:def analyze(root: Path, today: date | None = None) -> dict:
    scripts/sdlc.py:2870:        rec["unfilled"] = [n for n in rec["artifacts"] if is_unfilled(folder / n)]
    scripts/sdlc.py:2912:            if name not in rec["artifacts"]:
    scripts/sdlc.py:9051:def run_mode(folder: Path) -> str:
    scripts/sdlc.py:9477:    "problem", "outcome", "artifacts",
    scripts/sdlc.py:9696:        for key, value in {**values, "artifacts": artifacts}.items():
    scripts/sdlc.py:16147:            n.removesuffix(".md") + ("~" if n in rec["unfilled"] else "") for n in rec["artifacts"]
    scripts/sdlc.py:16244:    tildes = [k for k, (recs, _) in states.items() if any(r["unfilled"] for r in recs)]
    scripts/sdlc.py:16652:            "spec_filled": "spec.md" in rec["artifacts"] and "spec.md" not in rec["unfilled"],
    scripts/board.py:583:        "stage": None, "title": "", "artifacts": [], "open_questions": 0, "depends_on": [],
    scripts/board.py:598:        "artifacts": rec["artifacts"],
    scripts/board.py:599:        "unfilled": read("its artifacts", lambda: [
    scripts/board.py:600:            n for n in rec["artifacts"] if sdlc.is_unfilled(folder / n)
    scripts/board.py:740:    entry["spec_filled"] = "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]
    scripts/board.py:1122:    if "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]:

### Call 6

Command:
    sed -n 1560,1600p scripts/sdlc.py; echo ----; sed -n 1975,2000p scripts/sdlc.py; echo ----; sed -n 2854,2880p scripts/sdlc.py; echo ---; sed -n 570,610p scripts/board.py; echo; sed -n 16135,16155p scripts/sdlc.py; echo; sed -n 16230,16250p scripts/sdlc.py
Exit: 0
Output:
    def print_status(a: dict) -> None:
        print(f"{a['work']} — {len(a['open'])} open, {len(a['changes'])} total   today: {a['today']}")
        # What the status skill reads its side file for (524): said only when it is enabled, so a host
        # without the factory is told nothing of it.
        if a.get("factory"):
            print("■ Factory: enabled")

        states = _by_state(a)
        # A landed change's deploy its close still runs is on its way, under Landing; every other
        # open deploy is the person's, under Needs you (488 R9).
        running = [d for d in a.get("deploys") or [] if d.get("running")]
        # The `~` legend once, after the last section that showed one.
        tildes = [k for k, (recs, _) in states.items() if any(r["unfilled"] for r in recs)]
        for key, label in STATUS_STATES:
            recs, closing = states[key]
            landing = running if key == "landing" else []
            print(f"\n■ {label}: {len(recs) + len(closing) + len(landing)}")
            for rec in recs:
                for line in _change_lines(rec, a):

### Call 7

Command:
    git grep -n -e "\[.artifacts.\]" -e 'get("artifacts")' -- scripts plugins | grep -v '^tests'; sed -n 9470,9480p scripts/sdlc.py; sed -n 9685,9700p scripts/sdlc.py
Exit: 0
Output:
        "problem", "outcome", "artifacts",
    )  # fmt: skip
    ARTIFACT_ORDER = {
        "intent.md": 0, "spec.md": 1, "plan.md": 2, "notes.md": 3, "checks.md": 4, "findings.md": 5,
            "updated": rec["updated"] or "?",
            "problem": _section(intent, "Problem") or "—",
            "outcome": _section(intent, "Outcome") or "—",
        }

        def fill(shown: list[tuple[str, str]], rest: list[str]) -> str:
            artifacts = "\n".join(b for _, b in shown)
            if rest:
                listed = ", ".join(f"`{n}`" for n in rest)
                artifacts += f"\n*Too long for this body, posted as comments at close: {listed}.*\n"
            body = template
            for key, value in {**values, "artifacts": artifacts}.items():
                body = body.replace("{{" + key + "}}", value)
            return f"{lead}\n{body}"

        keep = len(blocks)

### Call 8

Command:
    sed -n 565,595p scripts/closing.py; echo ----; sed -n 2300,2360p scripts/metrics.py; echo ---; grep -n '"spec"' scripts/metrics.py | head; echo ---; sed -n 1785,1825p scripts/retro.py
Exit: 0
Output:
                source = "history"
                try:
                    show, listing = _records_at(home, rec)
                    counts = sdlc.run_records.spec_counts(show, listing)
                    folder = f"{sdlc.work_rel(home)}/{rec['name']}"
                    counts = sdlc.with_hand_spec(counts, home, rec["sha"], folder)
                    line = sdlc.metrics.spec_line(show("spec.md"), counts, 2)
                    fields = (sdlc.metrics.parse_trailers(line) or {}).get("spec") if line else None
                    if fields is None:
                        missing["no spec.md"] += 1
                        continue
                except Exception:
                    missing["unreadable"] += 1
                    continue
            rows.append({"name": rec["name"], "source": source, "tier": str(rec.get("tier")),
                         **fields})  # fmt: skip

        def grouped(key) -> dict:
            groups: dict[str, list[dict]] = {}
            for r in rows:

### Call 9

Command:
    grep -n -i 'sdlc-spec\|SPEC_INT\|_SPEC' scripts/metrics.py | head -30; sed -n 1,60p scripts/metrics.py | sed -n 20,60p
Exit: 0
Output:
    `run_records.spec_counts()`: `model` is the spec-writer's (`unknown` with none recorded,
    `hand` for a spec written by hand, which has `requirements` and `model` alone, the run's own
    fields when the factory built it, and drift when its intent's `spec_hash:` names the blob
    `sdlc.py mark-spec` recorded at its yes, built by the factory or not), drift is the
    approved draft against the landed spec, and a decision cites a requirement when its reasons or
    its reconsider section name one of the spec's ids as a whole word. Every field but the first two
    is left out when it can't be known, never 0. Close writes it on a Tier 2 change's `Close` commit,
    never a dropped one's; a failure leaves it out and `Sdlc-Coverage` gains ` spec=failed`. A `Close`
    commit without it was closed before it was recorded: the retrospective works it out from history.

    On a factory change, `Sdlc-Rework` counts its ledger: `blocking=`, `defaults=` (every default
    line), `defaults_open=` (those still unticked) and `defaults_settled=` (those the approver
    settled, never the person's word; absent from a change closed before it was counted, never 0).

    An event is a dict with `ts` (an aware datetime) and `kind`:

        skill{name}  turn{ms}  human{reply, command, plugin, asked, interrupt, words}  harness
        tokens{in, cache_create, cache_read, out}
        edit{artifact, added, removed, role?}  stage{to}  plan{action}  question  answer{reply, waited}
        check{ok}  permission{name, rejected}  mode{modes}  tool{name, error, role?}

### Call 10

Command:
    grep -n 'def parse_trailers' -A60 scripts/metrics.py | grep -n -i 'spec\|int(\|_fields\|def ' | head -30
Exit: 0
Output:
    1:2393:def parse_trailers(body: str | None) -> dict | None:

### Call 11

Command:
    sed -n 2393,2480p scripts/metrics.py
Exit: 0
Output:
            elif key == "use" and name:
                out.setdefault("use", {})[name] = fields
            elif key == "aftergate" and name:
                out.setdefault("after_gate", {})[name] = fields
            elif key == "blocked" and name:
                out["blocked"][name] = fields.get("minutes", 0)
            elif key == "byhand":
                stages = str(fields.get("stages") or "none")
                out["by_hand"] = [] if stages == "none" else stages.split(",")
            elif key == "review" and name:
                out.setdefault("reviews", {})[name] = fields
            elif key in ("fixes", "retired", "triaged") and name:
                out.setdefault(key, {})[name] = fields
            elif key == "machine":
                # The class is a hash, kept as written: `01234567` read as an int is another class.
                raw = [w.partition("=")[2] for w in words if w.startswith("class=")]
                out[key] = {**fields, **({"class": raw[-1]} if raw else {})}
            else:
                out[key] = fields
        return out if found else None

### Call 12

Command:
    sed -n 3760,3860p scripts/sdlc.py
Exit: 0
Output:
            report["created"].append(name)
        intent.write_text(stamped, encoding="utf-8", newline="\n")
        report.update(tier=2, stage="plan")
        return emit(0)


    @command(
        "upgrade",
        "make this checkout's Tier 1 change a Tier 2, its spec and plan scaffolded",
        arg("id", help="the change, e.g. 023"),
    )
    def cli_upgrade(root: Path, home: Path, args) -> int:
        return cmd_upgrade(root, args.id)


    # The frontmatter key `mark-spec` writes: the blob id of `spec.md` as the person approved it, which
    # `hand_spec_counts()` reads back at close and in the retrospective.
    SPEC_HASH = "spec_hash"
    # A git object id, sha1 or sha256: what `spec_hash:` must hold before it is handed to git.
    OBJECT_ID_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")

### Call 13

Command:
    git grep -n 'plan\.md\|plan mode\|the plan\b' -- plugins/factory/agents plugins/factory/prompts plugins/factory/skills/build | grep -v '^plugins/factory/agents/builder.md'; echo ----; git grep -n -i 'plan' -- plugins/factory/scripts/factory.py | grep -i 'upgrad\|rewrite' 
Exit: 0
Output:
    plugins/factory/agents/approver.md:20:The change folder in the prompt. Read `intent.md`, `spec.md` (Tier 2), `plan.md`, every
    plugins/factory/agents/approver.md:50:departing from the spec in a way `plan.md` doesn't explain; a requirement the reviewers couldn't
    plugins/factory/agents/approver.md:111:spec, the plan or the approach is what should change, not only the code. A run also stops this
    plugins/factory/agents/approver.md:187:  and committed with the item. Start from `plan.md`'s Rollback, checked against the paths actually
    plugins/factory/agents/arbiter.md:22:those answers were). Read `intent.md`, `spec.md` (Tier 2) and `plan.md`, then the code each change
    plugins/factory/agents/autopilot-planner.md:26:The rank is where you start, not the plan. Read each candidate's entry in `.sdlc/work/inbox.md` and
    plugins/factory/agents/reviewer-code.md:22:and `plan.md`, then the diff: `git diff` and `git status` in the worktree (the work is uncommitted
    plugins/factory/agents/reviewer-docs.md:21:`spec.md` and `plan.md`, then the diff: `git diff` and `git status` in the worktree (the work is
    plugins/factory/agents/reviewer-test.md:19:(Tier 1), `plan.md`'s Tests section, and the diff (`git diff`, `git status`). Read the repo's
    plugins/factory/prompts/build.md:10:Build it: plan.md first (Tier 2), then the code, test first.
    plugins/factory/prompts/build.md:14:The approver escalated this change after round ${before}, and the person sent it back for another build: read ${rel}/${archive} and build round ${round} to answer it, plan.md first where the approach chan
    plugins/factory/prompts/build.md:26:${decision} is decided in decisions.md: ${answer}. So this change is now Tier 2, upgraded before round ${round}, and ${rel}/spec.md is its approved spec. Rewrite ${rel}/plan.md against it first, keeping w
    plugins/factory/skills/build/SKILL.md:46:problem. The builder's `plan.md` is accepted by approving this run: nobody reads it first.
    ----
    plugins/factory/scripts/factory.py:2260:            f"resumed, rewrites plan.md against it and builds round {upgraded['round']}"
    plugins/factory/scripts/factory.py:2527:            f"plan.md against it and builds round {upgraded['round']}."
    plugins/factory/scripts/factory.py:8033:    `sdlc.py upgrade` of this factory's own version, which sets `tier: 2` and `stage: plan` and

### Call 14

Command:
    git grep -n -e 'plan.md first' -e 'rewrites plan' -e 'Rewrite .*plan' -e 'First: the plan' -e 'departs from' -e "doesn't explain" -e 'nobody reads it first' -e 'Tests section' -- tests plugins/factory/tests 2>/dev/null | head -20; ls plugins/factory
Exit: 0
Output:
    tests/prompts/build-restart-words.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. The approver escalated this change after round 2, and the person sent it back for another build: read .sdlc/work/008-reopen-drafts/decisi
    tests/prompts/build-restart.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. The approver escalated this change after round 2, and the person sent it back for another build: read .sdlc/work/008-reopen-drafts/decision-1.m
    tests/prompts/build-skip.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Build it: plan.md first (Tier 2), then the code, test first.
    tests/prompts/build-upgraded.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. D3 is decided in decisions.md: upgrade to Tier 2: drafts need a retention policy. So this change is now Tier 2, upgraded before round 2, and .
    tests/prompts/build.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Build it: plan.md first (Tier 2), then the code, test first.
    tests/test_factory_depth.py:489:        "rewrites plan.md against it and builds round 2, with no gate configured, code, security, "
    tests/test_factory_docs.py:411:    departs from a numbered requirement is a blocking decision, `change R<n> to:` (or `drop R<n>`)
    tests/test_metrics.py:626:        user(0, "Build it: plan.md first (Tier 2), then the code, test first."),
    tests/test_playbook.py:91:        "When implementation departs from the plan, plan.md is updated in the same commit",
    tests/test_playbook.py:92:        [r"departs from the plan, update `plan\.md` in the same commit"],
    tests/test_prompts.py:708:    "Build it: plan.md first",
    tests/test_sdlc.py:386:    """112 R12: the resumed builder rewrites plan.md first; while round P is live, the scaffold is
    agents
    hooks
    MACHINE.md
    NOTICE
    prompts
    README.md
    scripts
    skills

### Call 15

Command:
    sed -n 690,730p tests/test_prompts.py; grep -n 'UPDATE\|regen\|golden' tests/test_prompts.py | head; sed -n 615,635p tests/test_metrics.py; sed -n 80,100p tests/test_playbook.py
Exit: 0
Output:
            "Build",
            "Nothing is implemented without an accepted plan, made in plan mode, saved as plan.md",
            [
                r"Nothing is implemented without an accepted plan",
                r"plan mode already \*is\* this stage",
                r"save it as `plan\.md`",
            ],
        ),
        (
            "Build",
            "When implementation departs from the plan, plan.md is updated in the same commit",
            [r"departs from the plan, update `plan\.md` in the same commit"],
        ),
        (
            "Build",
            "CLAUDE.md is under a page, in git, and a mistake made twice becomes a correction in it",
            [r"under a page, checked into git", r"same mistake twice, the correction goes into it"],
        ),
        (
            "Build",

### Call 16

Command:
    sed -n 1,30p tests/test_prompts.py; grep -n '_check_recorded' -A15 tests/test_prompts.py | head -30
Exit: 0
Output:
    672-
    673-@pytest.mark.parametrize("name", sorted(CASES))
    674-def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    675-    """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
    676-    told = _render(name, tmp_path, monkeypatch)
    677-    record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))
    678:    _check_recorded(told, RECORDED / f"{name}.txt", record)
    679-
    680-
    681-def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
    682-    """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
    683-    matches passes and one that differs fails."""
    684-    path = tmp_path / "prompts" / "case.txt"
    685-    with pytest.raises(pytest.fail.Exception, match="recorded case.txt: review it in the diff"):
    686:        _check_recorded("the prompt\n", path, True)
    687-    assert path.read_text(encoding="utf-8") == "the prompt\n"
    688:    _check_recorded("the prompt\n", path, False)
    689-    with pytest.raises(AssertionError):
    690:        _check_recorded("another prompt\n", path, False)
    691-

### Call 17

Command:
    git grep -n 'plan\.md\|plan`' -- docs/REFERENCE.md guide/process.md plugins/factory/README.md skills/status/SKILL.md docs/FEATURES.md AGENTS.md | grep -v -i 'plan mode' | head -60
Exit: 0
Output:
    guide/process.md:270:without an accepted plan.** A Tier 2 change owes `plan.md` from `stage: build` on, and
    guide/process.md:272:files. When the build departs from the plan, update `plan.md` in the same commit: a plan that no
    guide/process.md:578:- **Age of open intents.** `/sdlc:status` prints it. An intent at `stage: plan` for a month is a
    plugins/factory/README.md:25:session in the main checkout, with the change at `stage: plan`, where `/sdlc-factory:build NNN`
    plugins/factory/README.md:111:`stage: plan`, so its spec is drafted when the hold is released, on that day's base. A seed that
    plugins/factory/README.md:119:- **The artifacts.** The agents write the same `spec.md`, `plan.md` and code a person would, in
    plugins/factory/README.md:150:- **`/sdlc-factory:build NNN`**, the **supervisor** (Tier 2 at `stage: plan` or `design`, Tier 1
    plugins/factory/README.md:151:  at `stage: plan`): your own session, usually a long-running one in the main checkout, which you
    plugins/factory/README.md:154:  and takes the next change while the first builds. For a Tier 2 at `plan`, the `spec-writer`
    plugins/factory/README.md:851:  plan` and scaffold `spec.md` and `plan.md` where they are missing, keeping a plan the builder
    plugins/factory/README.md:855:  rewrites `plan.md` against the approved spec, and builds to it. Round P is gated, reviewed
    plugins/factory/README.md:929:| `spec` | `plan` or `design` | your yes to the upgraded change's spec | you |
    plugins/factory/README.md:1192:| `builder` | writes `plan.md` and the code, test first, in slices; reworks | yes |
    plugins/factory/README.md:1673:(`AUTOPILOT_STEPS`), a change waiting at `stage: plan` until every change it `depends_on` has its
    skills/status/SKILL.md:25:**Do not read the process doc, the review, `.sdlc/work/inbox.md`, or any `intent.md`/`spec.md`/`plan.md`**
    skills/status/SKILL.md:120:`spec.md` and `plan.md` from the plugin's templates, so a change whose spec and plan are still
    skills/status/SKILL.md:123:these at `stage: plan` deliberately (a tool whose own `new` produced something that instantly failed
    skills/status/SKILL.md:179:- **Age.** The signal worth watching: an intent sitting at `stage: plan`
    skills/status/SKILL.md:182:- **Unresolved open questions on a Tier 2 at `stage: plan`** — that is exactly what `/sdlc:spec` is
    skills/status/SKILL.md:185:- **Stub artifacts** — a Tier 2 whose `spec.md` or `plan.md` carries a `~`. Say "scaffolded, not

### Call 18

Command:
    sed -n 1,80p tests/test_output_checks.py; echo ......; sed -n 230,330p tests/test_output_checks.py
Exit: 0
Output:
    # ---------------------------------------------------------------- R3, R4, R7: sync, ship, vet


    def _git(root: Path, *args: str) -> str:
        done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True,
                              encoding="utf-8")  # fmt: skip
        return done.stdout


    def _repo(tmp_path: Path, tier: int = 1) -> tuple[Path, Path]:
        root = tmp_path / "repo"
        root.mkdir()
        _git(root, "init", "-q", "-b", "main")
        folder = _change(root, tier)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "start")
        return root, folder


    class _Tracker:

### Call 19

Command:
    sed -n 80,230p tests/test_output_checks.py; echo ......; sed -n 330,470p tests/test_output_checks.py
Exit: 0
Output:
        assert out["refusals"] == [
            "2026-10-04-1 has no `Raised by: NNN-slug (pass)` line: /sdlc:ship Step 4 — Present "
            "findings and the draft commit (Raised by:) writes it"
        ]


    @both_forms
    def test_inbox_commit_refuses_an_entry_with_no_description(tmp_path, capsys, form) -> None:
        root = _register(tmp_path)
        _write_register(root, "## [2026-10-03-1] [idea] Keep drafts longer\n")
        code, out = record(sdlc, form, root, capsys)
        assert code == 1
        assert out["refusals"] == [
            "2026-10-03-1 has no line of description: /sdlc:idea Step 3 — Draft and show it ([idea]) "
            "writes it"
        ]


    @both_forms
    def test_an_older_broken_entry_never_blocks_filing_a_good_one(tmp_path, capsys, form) -> None:

### Call 20

Command:
    git grep -n 'cmd_ship(' -- tests | head -20; grep -n 'def cmd_ship' -A40 scripts/sdlc.py | head -80
Exit: 0
Output:
    13951-    found_risk = _risk_report(root, path)
    13952-    risk = found_risk or {"sensitive": [], "irreversible": []}
    13953-    passes = _passes_said(_passes_report(root, path, found_risk), found["passes"])
    13954-    question, why = ship_question(
    13955-        f"{rel}/{path.name}", load_change(path, home).get("closes") or [],
    13956-        cfg["archive"]["target"], context, nits, closing, split, f"{rel}/{INBOX}", bugs,
    13957-        risk["sensitive"], bool(risk["irreversible"]), found["fresh"], found["entries"],
    13958-        found["cases"], conflicts_resolved(path), passes,
    13959-        ci_reading.base_ci(home, cfg, ci_reading.CI_FRESH),
    13960-        question_rounds(review_rounds_of(root, path.name), found["entries"]),
    13961-        [d["id"] for d in run_records.open_ledger(path)["assumed"]], changed,
    13962-    )  # fmt: skip
    13963-    if question is None:
    13964-        print(f"⚠  {path.name}: {why}. Not asking.", file=sys.stderr)
    13965-        return 1
    13966-    print(question)
    13967-    return 0
    13968-
    13969-
    13970-def _readable_findings(path: Path) -> dict | None:

### Call 21

Command:
    sed -n 1,120p tests/test_findings.py | grep -n 'def \|FINDINGS\|tier' | head -30; sed -n 290,316p tests/test_findings.py
Exit: 0
Output:
        step4 = ship.split("## Step 4", 1)[1].split("## Step 5", 1)[0]
        assert "sdlc.py findings <NNN>" in step4 and "Never count it by hand" in step4
        assert "Pre-existing findings" in step4 and "[bug]" in step4


    def test_retro_reads_the_review_s_noise_beside_answered() -> None:
        retro = _flat("skills/retro/SKILL.md")
        assert "`dispositions`" in retro and "`answered`" in retro
        assert "the review's noise" in retro and "`wrong`" in retro


    def test_ship_refuses_an_open_finding_and_ships_with_no_file(change, capsys) -> None:
        root, folder = change
        _write(folder, FINDINGS.replace("Disposition: fixed", "Disposition: open"))
        assert sdlc.cmd_ship(root, "001") == 1
        assert "F1" in capsys.readouterr().err
        assert "stage: build" in (folder / "intent.md").read_text(encoding="utf-8")
        (folder / "findings.md").unlink()
        assert sdlc.cmd_ship(root, "001") == 0
        assert "stage: shipped" in (folder / "intent.md").read_text(encoding="utf-8")

### Call 22

Command:
    sed -n 60,110p tests/test_findings.py
Exit: 0
Output:
        )
        return out.stdout.strip()


    @pytest.fixture
    def change(tmp_path: Path) -> tuple[Path, Path]:
        """A repo on a change's branch, its folder holding an intent and nothing else yet."""
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        _git(root, "checkout", "-q", "-b", "001-reopen-drafts")
        folder = root / ".sdlc" / "work" / "001-reopen-drafts"
        folder.mkdir()
        (folder / "intent.md").write_text(INTENT, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "work")
        return root, folder

### Call 23

Command:
    grep -n '^def \|^@pytest.fixture\|tier: 2\|tier=2\|plan.md' tests/test_land.py | head -80
Exit: 0
Output:
    1524:def _stepped(root: Path, slug: str) -> Path:
    1534:def test_land_check_carries_person_steps(tmp_path, capsys) -> None:
    1550:def test_a_person_step_keeps_the_batch_from_clearing(tmp_path, capsys) -> None:
    1566:def test_the_landing_question_names_person_steps() -> None:
    1586:def test_a_person_step_is_never_an_acceptance_check(tmp_path, capsys) -> None:
    1608:def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
    1629:def test_the_question_names_the_reused_gate_when_gated() -> None:
    1641:def test_the_landed_gate_kinds_are_the_trailers() -> None:
    1672:def test_intent_parts_quote_the_title_problem_and_outcome(tmp_path) -> None:
    1685:def test_the_dialog_shows_each_failed_or_skipped_case() -> None:
    1710:def test_land_shown_names_each_changes_impact() -> None:
    1729:def test_the_dialog_shows_each_disposition_and_assumed_decision() -> None:
    1776:def _given(root: Path, capsys, tree: Path, *impacts: str) -> dict:
    1786:def _landed_impact(tree: Path) -> str:
    1792:def test_a_batch_landed_with_a_changed_impact_stamps_it(tmp_path, capsys) -> None:
    1803:def test_a_batch_landed_without_a_change_keeps_the_approvers(tmp_path, capsys) -> None:
    1821:def test_a_changed_impact_is_recorded_on_sdlc_landed(tmp_path, capsys) -> None:
    1838:def test_a_persons_impact_lands_a_change_with_none_proposed(tmp_path, capsys) -> None:
    1857:def test_an_impact_major_left_in_flight_lands_as_breaking(tmp_path, capsys) -> None:
    1884:def test_a_changed_impact_never_clears_a_batch(tmp_path, capsys) -> None:

### Call 24

Command:
    sed -n 398,490p tests/test_land.py; sed -n 657,735p tests/test_land.py
Exit: 0
Output:
        tree = _ready(root, "noted", "noted's one")
        folder = _folder(tree)
        code_md = folder / "reviews" / "round-1" / "code.md"
        code_md.write_text(code_md.read_text() + "\n## Notes\n\n- NIT: README.md:1: terse\n")
        assert _run(capsys, factory.cmd_carry, tree, "001")[1]["findings"] == 1
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        body = _git(tree, "log", "-1", "--format=%B")
        assert "Sdlc-Findings" not in body and "Sdlc-Landed: by=person" in body
        shown = _git(tree, "show", "--name-only", "--format=")
        assert f".sdlc/work/{tree.name}/findings.md" in shown.splitlines()
        landed = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/findings.md")
        assert "By: code" in landed and "Fresh review: skipped" in landed


    CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"


    def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name

### Call 25

Command:
    sed -n 734,760p tests/test_land.py; grep -n 'def ' tests/intents.py; sed -n 1,60p tests/intents.py
Exit: 0
Output:
        wanted = [*SECTIONS, *(["Approach"] if tier and tier.group(1) == "1" else [])]
        for name in wanted:
            heading = f"## {name}"
            lines = body.splitlines()
            if heading not in (ln.rstrip() for ln in lines):
                body = body.rstrip("\n") + f"\n\n{heading}\n\nWritten.\n"
                continue
            at = next(i for i, ln in enumerate(lines) if ln.rstrip() == heading)
            rest = lines[at + 1 :]
            end = next((i for i, ln in enumerate(rest) if ln.startswith("## ")), len(rest))
            if not any(ln.strip() for ln in rest[:end]):
                lines[at + 1 : at + 1] = ["", "Written."]
                body = "\n".join(lines) + ("\n" if body.endswith("\n") else "")
        return head + body


    def write(path: Path, origin: str = "self") -> Path:
        """Rewrite the intent at `path` as `written()` gives it; `path` back."""
        path.write_text(written(path.read_text(encoding="utf-8"), origin), "utf-8", newline="\n")
        return path

### Call 26

Command:
    ls tests | grep -i record; sed -n 340,470p tests/test_stage_lifecycle.py
Exit: 0
Output:
        (sdlc, "SPEC_REQUIRED_FROM", "owes_spec"), (sdlc, "PLAN_REQUIRED_FROM", "owes_plan"),
    )  # fmt: skip


    def _add(monkeypatch, guard: str, stage: str, tier: int) -> None:
        """`stage` added to `guard` in the table, in each script's copy of it, and in the name each
        script gives the guard at load."""
        for script in (sdlc, factory):
            table = script.run_records.STAGE_LIFECYCLE
            if guard in table:
                pair = isinstance(table[guard][0], tuple)
                monkeypatch.setitem(table, guard, (*table[guard], (tier, stage) if pair else stage))
            else:
                row = next(row for row in table["transitions"] if row[2] == guard)
                monkeypatch.setitem(table, "transitions", (*table["transitions"], (stage, *row[1:])))
            for owner, name, key in NAMED:
                if owner is script and key == guard:
                    read = table.get(guard) or script.run_records.starts_from(table, guard)
                    given = {"build": read} if name == "STARTS" else read
                    monkeypatch.setattr(script, name, given)

### Call 27

Command:
    grep -n 'def guards' -A20 tests/lifecycles.py; grep -rn 'owes_plan\|"stays"' tests/*.py | grep -v 'test_stage_lifecycle.py:3[69]' | head
Exit: 0
Output:
    54-
    55-def registered(script) -> dict[str, set[str]]:
    56-    """Each command `script` registers, with every flag and argument its parser takes."""
    57-    found = {}
    58-    for name, command in script.COMMANDS.items():
    59-        taken = set()
    60-        for spec in command.specs:
    61-            for each in spec[2] if spec[0] == "group" else (spec,):
    62-                taken |= set(each[1])
    63-        found[name] = taken
    64-    return found
    65-
    66-
    67-def malformed(table: dict, scripts: list[dict[str, set[str]]]) -> list[str]:
    68-    """Each transition, guard or `stays` pair that names a state the table doesn't declare, and
    tests/lifecycles.py:29:SHAPE = ("states", "transitions", "stays")
    tests/lifecycles.py:82:    for state, command in table.get("stays", ()):
    tests/test_lifecycles.py:47:        ({"stays": (("dim", "press"),)}, "stays: no state dim"),
    tests/test_skills.py:664:    assert "stays" in factory
    tests/test_stage_lifecycle.py:450:    (sdlc, "SPEC_REQUIRED_FROM", "owes_spec"), (sdlc, "PLAN_REQUIRED_FROM", "owes_plan"),

### Call 28

Command:
    sed -n 20,48p tests/lifecycles.py; sed -n 67,110p tests/lifecycles.py; grep -rn 'lifecycles.guards\|malformed(' tests/*.py | head
Exit: 0
Output:
        first the one it built; `ways` gives the pairs that can end more than one way each of theirs
        (one run, `way` None, for any other). Every step of a trail must be a declared move, so a pair
        with none leaves the state as it was, and every declared move must be seen."""
        declared, seen, problems = set(table["transitions"]), set(), []
        for state in states(table):
            for command in commands(table):
                for way in (ways or {}).get((state, command), (None,)):
                    trail = list(run(state, command, way))
                    if trail[0] != state:
                        problems.append(f"the run of {command} in {state} starts in {trail[0]}")
    tests/lifecycles.py:67:def malformed(table: dict, scripts: list[dict[str, set[str]]]) -> list[str]:
    tests/test_lifecycles.py:33:    assert lifecycles.malformed(LAMP, [SCRIPT]) == []
    tests/test_lifecycles.py:54:    assert said in lifecycles.malformed({**LAMP, **change}, [SCRIPT])
    tests/test_lifecycles.py:60:    assert lifecycles.malformed(table, [SCRIPT]) == []
    tests/test_lifecycles.py:143:    assert lifecycles.malformed(TABLES[name], scripts) == []
    tests/test_record_lifecycle.py:186:    assert lifecycles.guards(table) == {
    tests/test_proposal_lifecycle.py:186:    assert lifecycles.guards(LIFECYCLE) == {"refreshes": ("stale",), "finishes": ("merged",)}
    tests/test_release_lifecycle.py:164:    assert lifecycles.guards(LIFECYCLE) == {
    tests/test_remote_gate.py:1292:def _malformed(how: str) -> dict:
    tests/test_remote_gate.py:1315:    run = _malformed(how)

### Call 29

Command:
    grep -n 'def _owes' -A15 tests/test_stage_lifecycle.py; grep -n 'builder.sessions\|BUILDER_SESSIONS' tests/test_stage_lifecycle.py tests/lifecycles.py
Exit: 0
Output:
    316:def _owes(name: str) -> Callable:
    317-    """Whether the change owes file `name` in its stage, as `artifact_gaps()` reads it, and `vet`
    318-    with it but for a dropped change, exempt before it asks."""
    319-
    320-    def ask(root: Path, stage: str, capsys) -> bool:
    321-        folder = _tree(root) / WORK
    322-        (folder / name).unlink()
    323-        gaps = [g["file"] for g in sdlc.artifact_gaps(folder, root, "vet")]
    324-        found = [p["detail"] for p in sdlc.analyze(root)["problems"]]
    325-        assert (name in gaps) == any(f"has no {name}" in d for d in found) or stage == "dropped"
    326-        return name in gaps
    327-
    328-    return ask
    329-
    330-
    331-def _started(root: Path, stage: str, capsys) -> bool:

### Call 30

Command:
    sed -n 1,40p tests/test_run_records.py; grep -n '^def test_builder\|builder_started' tests/test_run_records.py | head
Exit: 0
Output:
        in `test_a_real_builder_report_reads_as_its_builder_meant`."""
        text = (
            "Built slice 1.\n\n"
            "- SKIP REVIEW: `Test` — the diff adds no requirement's test\n"
            "  - skip review: UX - no page changed\n"
            "- SKIP REVIEW: none\n"
        )
        assert run_records.skipped_reviews(text) == (
            [
                ("test", "the diff adds no requirement's test"),
                ("ux", "no page changed"),
            ],
            None,
        )
        assert run_records.skipped_reviews("Built it.\n") == ([], None)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("report", "read"),

### Call 31

Command:
    cat >> tests/test_run_records.py <<'EOF'


    @pytest.mark.portable
    def test_built_by_reads_the_builder_session(tmp_path: Path) -> None:
        """597 R1: a builder's session file makes the build the factory's; a seed's spec records
        alone, an empty folder and one that isn't there are a hand's."""
        folder = tmp_path / "042-keep-drafts"
        assert run_records.built_by(folder) == "hand", "no folder at all"
        (folder / "runs").mkdir(parents=True)
        (folder / run_records.SPEC_SESSIONS).write_text("s1\n", encoding="utf-8")
        (folder / "runs" / "session-start.jsonl").write_text("{}\n", encoding="utf-8")
        assert run_records.built_by(folder) == "hand", "a seed's spec drafting builds nothing"
        (folder / run_records.BUILDER_SESSIONS).write_text("s2\n", encoding="utf-8")
        assert run_records.built_by(folder) == "factory"
        (folder / run_records.BUILDER_SESSIONS).unlink()
        (folder / run_records.BUILDER_SESSIONS).mkdir()
        assert run_records.built_by(folder) == "hand", "a directory is no session file"
    EOF
    uv run --group dev pytest -q tests/test_run_records.py -k built_by 2>&1 | tail -5
Exit: 0
Output:
    tests/test_run_records.py:115: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_run_records.py::test_built_by_reads_the_builder_session - A...
    1 failed, 9 deselected in 1.18s

### Call 32

Command:
    grep -n 'AGENT_TIMEOUT\|time\.time\|^import time\|STEP_RE\|ROUND_RE\b' scripts/run_records.py | head -20
Exit: 0
Output:
    57:import time
    205:STEP_RE = re.compile(r"^STEP: ([a-z]+)\s*$")
    213:ROUND_RE = re.compile(r"^ROUND: ?(\d*)\s*$")
    226:AGENT_TIMEOUT = 3 * 3600
    424:    keys = {"round": ROUND_RE, "resource": RESOURCE_RE, "holder": HOLDER_RE, "since": SINCE_RE,
    634:    deadline = datetime.fromtimestamp(since.timestamp() + AGENT_TIMEOUT, UTC)
    651:    owed, at, rnd = field(OWED_RE), field(OWED_AT_RE), field(ROUND_RE)
    679:    step = STEP_RE.match(lines[0]) if lines else None
    703:    step = STEP_RE.match(lines[0]) if lines else None
    806:    `plan.md` now: a builder session started less than `AGENT_TIMEOUT` ago (no session outlives
    812:        if time.time() - started >= AGENT_TIMEOUT:
    822:    first = STEP_RE.match(lines[0]) if lines else None
    823:    rounds = [m.group(1) for m in map(ROUND_RE.match, lines) if m]
    841:    round P, written less than `AGENT_TIMEOUT` ago (the builder is resumed, so its session file is
    855:        if time.time() - step.stat().st_mtime >= AGENT_TIMEOUT:
    860:    first = STEP_RE.match(lines[0]) if lines else None
    861:    found = [m.group(1) for m in map(ROUND_RE.match, lines) if m]
    903:    is younger than `AGENT_TIMEOUT` at `now`, timed from its mtime. A revision resumes that
    906:    revised draft rewrites, and younger than `AGENT_TIMEOUT`, timed from its mtime."""
    925:    if now - mtime < AGENT_TIMEOUT and ids[-1] not in {r.get("session") for r in _json_rows(text)}:

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    t = p.read_text()
    start = t.index("def first_build(folder: Path) -> bool:")
    end = t.index("def upgraded(folder: Path) -> bool:")
    t = t[:start] + t[end:]
    start = t.index("def upgraded_build(folder: Path) -> bool:")
    end = t.index("def builder_started(folder: Path)")
    t = t[:start] + t[end:]
    p.write_text(t)
    EOF
    grep -n 'time\.' scripts/run_records.py | grep -v datetime | head
Exit: 0
Output:
    852:    is younger than `AGENT_TIMEOUT` at `now`, timed from its mtime. A revision resumes that
    855:    revised draft rewrites, and younger than `AGENT_TIMEOUT`, timed from its mtime."""
    1632:# of each at a time. Their records are `sdlc.py`'s `RECORDS`; `stale` is a base that moved or an
    2978:    never idle time. A row without times, and an attempt without the line, add nothing. And

### Call 34

Command:
    grep -nE '(^|[^a-z_.])time\.[a-z]' scripts/run_records.py | head; sed -n 198,206p scripts/run_records.py; sed -n 262,270p scripts/run_records.py; sed -n 800,815p scripts/run_records.py
Exit: 0
Output:
    # A run upgraded to Tier 2 part way: `build/round-<P>.upgraded.md`, round P the upgraded run's
    # first, which `upgraded_build()` reads.
    UPGRADED_FILE_RE = re.compile(r"^round-(\d+)\.upgraded\.md$")
    # The step a landing is at, written by each landing command as it starts (`factory.py`'s
            found.append(member)
        return found


    def upgraded(folder: Path) -> bool:
        """Whether a factory run in `folder` was upgraded to Tier 2 part way: any
        `build/round-<P>.upgraded.md`, so its factory run, not a hand, drafts its spec (401). Never
        raises: a folder that won't list is none."""
        try:
            return any(UPGRADED_FILE_RE.match(p.name) for p in (folder / "build").iterdir())
        except OSError:
            return False


    def builder_started(folder: Path) -> float | None:
        """When the run's first builder session started (`runs/builder.sessions`' mtime), or None

### Call 35

Command:
    sed -n 50,60p scripts/run_records.py; sed -n 220,228p scripts/run_records.py
Exit: 0
Output:
    from __future__ import annotations

    import getpass
    import hashlib
    import json
    import re
    import tempfile
    import time
    from collections import Counter
    from collections.abc import Iterator
    from datetime import UTC, datetime, timedelta
    AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
    # The role a `mend` step answers for, which `factory.py agent --task mend` writes as it starts.
    ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
    # A reviewer the run's builder left out of its light panel, and why (569 R10): one line a skip
    # that stood, as `verdicts` read the panel (`panel_reading()`), for the board's label.
    SKIPPED_RE = re.compile(r"^SKIPPED: ([a-z]+): (.+?)\s*$")
    AGENT_TIMEOUT = 3 * 3600
    # A change parked on a host resource (222): `runs/parked.md`, written only by `gate` (vouched
    # first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("import tempfile\nimport time\n", "import tempfile\n")
    rep("""# The step a run's last `verdicts --record` read, and the longest an agent session can run: what
    # `first_build()` reads to tell a builder writing `plan.md` right now from a stale run.
    """, "# The step a run's last `verdicts --record` read.\n")
    rep("""# A run upgraded to Tier 2 part way: `build/round-<P>.upgraded.md`, round P the upgraded run's
    # first, which `upgraded_build()` reads.
    """, """# A run upgraded to Tier 2 part way: `build/round-<P>.upgraded.md`, round P the upgraded run's
    # first, which `upgraded()` reads.
    """)
    rep('''def builder_started(folder: Path) -> float | None:''', '''def built_by(folder: Path) -> str:
        """Whose build change folder `folder` holds (597): `"factory"` once a builder session has
        started (`BUILDER_SESSIONS` is a file, written as the session starts and committed with the
        folder), else `"hand"`. A seed's spec records alone build nothing. Never raises: a folder that
        can't be read is `"hand"`."""
        try:
            return "factory" if (folder / BUILDER_SESSIONS).is_file() else "hand"
        except OSError:
            return "hand"


    def plan_owed(folder: Path, stage: str | None, shipping: bool) -> bool:
        """Whether a Tier 2 change in `folder` owes `plan.md` (597): at a stage the table's
        `owes_plan` names, or whatever its stage when `shipping`, and only for a build `owes_plan_by`
        names (`built_by()`). The one reading of the rule, for `sdlc.py`'s `artifact_gaps()`, `vet`,
        `status` and the board."""
        due = shipping or stage in STAGE_LIFECYCLE["owes_plan"]
        return due and built_by(folder) in STAGE_LIFECYCLE["owes_plan_by"]


    def builder_started(folder: Path) -> float | None:''')
    rep("""# and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at. Where a
    # restart or an upgrade may begin is `starts_from()`. `tests/test_stage_lifecycle.py`.""",
    """# and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at, and
    # `owes_plan_by` the builds that owe the plan (`built_by()`, 597): a factory build's is its
    # builder's choice. Where a restart or an upgrade may begin is `starts_from()`.
    # `tests/test_stage_lifecycle.py`.""")
    rep('''    "owes_plan": ("build", "test", "ship", "shipped"),
    ''', '''    "owes_plan": ("build", "test", "ship", "shipped"),
        "owes_plan_by": ("hand",),
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_run_records.py -k built_by 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 9 deselected in 0.17s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_output_checks.py -k 'plan' 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_output_checks.py::test_a_plan_left_as_the_template_is_a_gap
    FAILED tests/test_output_checks.py::test_a_factory_build_owes_no_plan[none-build]
    FAILED tests/test_output_checks.py::test_a_factory_build_owes_no_plan[none-test]
    FAILED tests/test_output_checks.py::test_a_factory_build_owes_no_plan[none-ship]
    FAILED tests/test_output_checks.py::test_a_factory_build_owes_no_plan[template-build]
    FAILED tests/test_output_checks.py::test_a_factory_build_owes_no_plan[template-test]
    FAILED tests/test_output_checks.py::test_a_factory_build_owes_no_plan[template-ship]
    FAILED tests/test_output_checks.py::test_a_hand_build_still_owes_its_plan[none-build]
    FAILED tests/test_output_checks.py::test_a_hand_build_still_owes_its_plan[none-test]
    FAILED tests/test_output_checks.py::test_a_hand_build_still_owes_its_plan[none-ship]
    FAILED tests/test_output_checks.py::test_a_hand_build_still_owes_its_plan[template-build]
    FAILED tests/test_output_checks.py::test_a_hand_build_still_owes_its_plan[template-test]
    FAILED tests/test_output_checks.py::test_a_hand_build_still_owes_its_plan[template-ship]
    FAILED tests/test_output_checks.py::test_plan_owed_follows_the_table - Attrib...
    14 failed, 46 deselected in 7.98s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("""    line, a numbered requirement), and its plan, owed from `PLAN_REQUIRED_FROM` or at `ship`
        (filled, but while the factory is writing it). `at` is `sync`, `ship` or `vet`: it decides
        only whether the spec and plan are owed whatever the stage. Writes nothing.""",
    """    line, a numbered requirement), and its plan, filled, where `run_records.plan_owed()` says
        it is owed (from `PLAN_REQUIRED_FROM` or at `ship`, by a build done by hand). `at` is `sync`,
        `ship` or `vet`: it decides only whether the spec and plan are owed whatever the stage.
        Writes nothing.""")
    rep("""    if at == "ship" or stage in PLAN_REQUIRED_FROM:
            plan = path / "plan.md"
            writing = run_records.first_build(path) or run_records.upgraded_build(path)
            if not plan.is_file():
                gaps.append(_gap("plan.md", "plan", "no plan.md"))
            elif is_unfilled(plan) and not (stage == "build" and writing):
                gaps.append(_gap("plan.md", "plan", "plan.md is still the template"))""",
    """    if run_records.plan_owed(path, stage, at == "ship"):
            plan = path / "plan.md"
            if not plan.is_file():
                gaps.append(_gap("plan.md", "plan", "no plan.md"))
            elif is_unfilled(plan):
                gaps.append(_gap("plan.md", "plan", "plan.md is still the template"))""")
    rep("""        for name, due_from in (("spec.md", SPEC_REQUIRED_FROM), ("plan.md", PLAN_REQUIRED_FROM)):
                if tier != 2 or stage not in due_from:
                    continue""",
    """        owed = {
                "spec.md": stage in SPEC_REQUIRED_FROM,
                "plan.md": run_records.plan_owed(folder, stage, False),
            }
            for name, due in owed.items():
                if tier != 2 or not due:
                    continue""")
    rep("""            elif is_unfilled(folder / name) and not (
                    # The factory's builder writes plan.md as its first step, and rewrites it first in
                    # an upgraded run's round P: a live build's scaffold is the plan being written,
                    # not one left behind.
                    name == "plan.md"
                    and stage == "build"
                    and (run_records.first_build(folder) or run_records.upgraded_build(folder))
                ):""",
    """            elif is_unfilled(folder / name):""")
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_output_checks.py -k 'plan' 2>&1 | tail -15
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 46 deselected in 2.54s

### Call 39

Command:
    sed -n 290,445p tests/test_sdlc.py
Exit: 0
Output:
        (d / "spec.md").write_text(
            (REPO / "templates" / "spec.md").read_text(encoding="utf-8"), encoding="utf-8"
        )
        (d / "intent.md").write_text(
            _fm(tier=2, stage="build") + "\n<a prompt>\n<another prompt>\n", encoding="utf-8"
        )
        details = _details(tmp_path)
        assert PLAN_PROBLEM not in details
        assert "spec.md is still the template at stage: build" in details
        assert "intent.md is still the template at stage: build" in details


    @pytest.mark.parametrize(
        "bad,needle",
        [
            ({"tier": 3}, "tier must be 1 or 2"),
            ({"stage": "finished"}, "stage must be one of"),
            ({"created": ""}, "missing created"),
        ],
    )

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_sdlc.py")
    t = p.read_text()
    start = t.index('PLAN_PROBLEM = "plan.md is still the template at stage: build"')
    end = t.index("@pytest.mark.portable\ndef test_a_live_first_build_hides_no_other_problem")
    new_head = '''PLAN_PROBLEM = "plan.md is still the template at stage: build"


    def _factory_build(root: Path) -> Path:
        """A Tier 2 change at stage: build, its plan the scaffold, whose factory builder has started:
        `runs/builder.sessions` written (597)."""
        plan = (REPO / "templates" / "plan.md").read_text(encoding="utf-8")
        d = _change(root, "001-x", _fm(tier=2, stage="build"),
                    {"spec.md": "# spec\\n\\nWritten.\\n", "plan.md": plan})  # fmt: skip
        (d / "runs").mkdir()
        (d / "runs" / "builder.sessions").write_text("s-1\\n", encoding="utf-8", newline="\\n")
        return d


    def _details(root: Path) -> list[str]:
        return [p["detail"] for p in sdlc.analyze(root, today=date(2026, 10, 17))["problems"]]


    '''
    t = t[:start] + new_head + t[end:]
    old = '''@pytest.mark.portable
    def test_a_live_first_build_hides_no_other_problem(tmp_path) -> None:
        """105 R10: only the plan's problem is left out: an unfilled spec or intent still shows."""
        d = _first_build(tmp_path)'''
    new = '''@pytest.mark.portable
    def test_a_factory_build_hides_no_other_problem(tmp_path) -> None:
        """597 R3: only the plan's problem is left out of a factory build: an unfilled spec or
        intent still shows."""
        d = _factory_build(tmp_path)'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff check tests/test_sdlc.py scripts/run_records.py scripts/sdlc.py 2>&1 | tail -10
Exit: 0
Output:
    All checks passed!

### Call 41

Command:
    sed -n 2060,2085p tests/test_modules.py; sed -n 2140,2160p tests/test_modules.py
Exit: 0
Output:
    OLD_NAMES = {
        *(f"FACTORY_{n}" for n in (
            "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
            "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
            "ROUND_RE", "UPGRADED_FILE_RE", "GATE_FAIL_RE", "REASON_KINDS", "DECIDED", "SETTLED",
            "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS", "LAND_STEPS", "AGENT_TIMEOUT",
            "RECONSIDER",
        )),
        "_factory_opening", "factory_stop", "factory_land_stop", "factory_landing",
        "factory_first_build", "factory_upgraded_build", "factory_newest_round", "factory_reasons",
        "factory_reading", "_gate_attempts", "_hand_placeholders", "_hand_login", "_hand_terms",
        "HAND_DEFUSE", "HAND_TERMS_FILE", "REVIEWER_ROLES", "_factory", "_reviewed", "_timed_rows",
        "_land_sinces",
    }  # fmt: skip

    # R4: core's own rules over the records, and the copies of what isn't a run's record.
    CONSUMER_NAMES = {
        "needs_of", "column", "seen_stage", "answered", "decide_step", "touched_paths", "BY_STAGE",
        "FACTORY_STOP_NEEDS", "hand_gate", "hand_build", "cmd_gate", "GATE_TIMEOUT", "GATE_TAIL",
        "SLOT_NAME", "_try_lock", "_machine_at", "FACTORY_CONFIG", "_ui_at", "_current_shots",

### Call 42

Command:
    sed -n 2040,2058p tests/test_modules.py; grep -n 'RECORD_NAMES\b' tests/test_modules.py | head
Exit: 0
Output:
        `factory.py` defines it, and neither it nor a bound module defines `share_env` or
        `agent_env`."""
        assert "child_env" in _defined(_tree(FACTORY_PY))
        for path in FACTORY_SCRIPTS:
            old = {"share_env", "agent_env"} & _defined(_tree(path))
            assert not old, f"{path.name} still defines {sorted(old)}"


    # 163: the factory's records, read in core through one pure module.
    RECORDS_PY = ROOT / "scripts" / "run_records.py"
    BOARD_PY = ROOT / "scripts" / "board.py"
    RETRO_PY = ROOT / "scripts" / "retro.py"

    # R3: every copy of the factory's record parsing, in the module.
    RECORD_NAMES = {
        # regexes
        "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    2056:RECORD_NAMES = {
    2505:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    2507:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))

### Call 43

Command:
    git grep -n -e 'first_build' -e 'upgraded_build' -- scripts plugins tests; uv run --group dev pytest -q -n 8 tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_modules.py tests/test_sdlc.py tests/test_output_checks.py tests/test_run_records.py 2>&1 | tail -6
Exit: 0
Output:
    tests/test_board.py:1089:def test_a_first_build_runs_from_its_builder_session(repo) -> None:
    tests/test_factory_decisions.py:1902:def test_the_upgraded_build_resumes_the_builder_into_round_p(tmp_path, capsys, claude) -> None:
    tests/test_factory_depth.py:1256:def test_the_first_build_prompt_names_what_may_be_skipped(tmp_path, capsys, monkeypatch):
    tests/test_modules.py:2150:    "factory_first_build", "factory_upgraded_build", "factory_newest_round", "factory_reasons",
    E       assert not ['run_records.plan_owed reads the state: list it']

    tests/test_stage_lifecycle.py:946: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out
    1 failed, 709 passed in 117.17s (0:01:57)

### Call 44

Command:
    sed -n 780,950p tests/test_stage_lifecycle.py
Exit: 0
Output:
        sample = (
            "def key(rec):\n    return rec['stage'] == 'test'\n"
            "def got(rec):\n    return rec.get('stage')\n"
            "def given(stage):\n    return stage\n"
            "def called(folder):\n    return sdlc._stage(folder)\n"
            "def writes(rec):\n    rec['stage'] = 'test'\n"
            'def other(rec):\n    """Its stage."""\n    return rec[\'tier\']\n'
        )
        assert lifecycles.found_in("board", sample, _reads) == {
            "board.key", "board.got", "board.given", "board.called",
        }  # fmt: skip
        named = [name for group in NAMES.values() for name in group.split()]
        lists = (READERS, RUN_IN_EVERY_STAGE, named, PASSES_ON)
        assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
        assert not left, "\n".join(left)


    @pytest.mark.portable
    def test_a_function_names_the_stages_its_entry_says() -> None:

### Call 45

Command:
    uv run --group dev pytest -q -n 8 tests/test_stage_lifecycle.py 2>&1 | tail -3
Exit: 0
Output:
    ....................................................                     [100%]
    52 passed in 21.43s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_run_records.py::test_built_by_reads_the_builder_session 2>&1 | grep -E 'assert|passed|failed' | head -5
Exit: 0
Output:
            assert run_records.built_by(folder) == "hand", "no folder at all"
    >       assert run_records.built_by(folder) == "hand", "a seed's spec drafting builds nothing"
    E       assert 'factory' == 'hand'
    1 failed in 0.32s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_run_records.py::test_built_by_reads_the_builder_session 2>&1 | tail -1; uv run --group dev pytest -q tests/test_output_checks.py::test_plan_owed_follows_the_table 2>&1 | grep -E '^E|passed|failed' | head -5
Exit: 0
Output:
    1 passed in 0.10s
    E       AssertionError: assert [] == [('plan', 'no plan.md')]
    E
    E         Right contains one more item: ('plan', 'no plan.md')
    E         Use -v to get more diff
    1 failed in 0.22s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_output_checks.py::test_plan_owed_follows_the_table 2>&1 | tail -1; uv run --group dev pytest -q tests/test_output_checks.py -k test_a_factory_build_owes_no_plan 2>&1 | grep -E '^E  .*assert|passed|failed' | head -4
Exit: 0
Output:
    1 failed in 51.34s
    E           assert [{'file': 'pl...(plan mode)'}] == []
    E           assert [{'file': 'pl...(plan mode)'}] == []
    E           assert [{'file': 'pl...(plan mode)'}] == []
    E           assert [{'file': 'pl...(plan mode)'}] == []

### Call 49

Command:
    uv run --group dev pytest -q tests/test_output_checks.py -k 'test_a_factory_build_owes_no_plan or test_a_hand_build_still_owes_its_plan' 2>&1 | grep -E '^E  .*assert|passed|failed' | head -4
Exit: 0
Output:
    E       AssertionError: assert [] == [('missing ar... no plan.md')]
    E       AssertionError: assert [] == [('missing ar... no plan.md')]
    E       AssertionError: assert [] == [('missing ar... no plan.md')]
    E       AssertionError: assert [] == [('unfilled a...tage: build')]

### Call 50

Command:
    uv run --group dev pytest -q -n 4 tests/test_output_checks.py tests/test_run_records.py 2>&1 | tail -1
Exit: 0
Output:
    70 passed in 1.68s

### Call 51

Command:
    grep -n '^def test_vet_reports_each_gap' tests/test_output_checks.py
Exit: 0
Output:
    424:def test_vet_reports_each_gap(tmp_path) -> None:

### Call 52

Command:
    uv run --group dev pytest -q tests/test_output_checks.py -k test_ship_commits_a_factory 2>&1 | grep -E '^E |passed|failed' | head -10
Exit: 0
Output:
    E       AssertionError: ⚠  042-keep-drafts's findings.md doesn't say whether Behaviour check ran, and it applies: add `Behaviour check: ran`, or `Behaviour check: skipped, <why>`, to its note and re-run. Not stamping.
    E
    E       assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x10afc2340>(PosixPath('<tmp>/pytest-of-<user>/pytest-882/test_ship_commits_a_factory_ti0/repo'), '042')
    E        +    where <function cmd_ship at 0x10afc2340> = sdlc.cmd_ship
    E       AssertionError: ⚠  042-keep-drafts's findings.md doesn't say whether Behaviour check ran, and it applies: add `Behaviour check: ran`, or `Behaviour check: skipped, <why>`, to its note and re-run. Not stamping.
    E
    E       assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x10afc2340>(PosixPath('<tmp>/pytest-of-<user>/pytest-882/test_ship_commits_a_factory_ti1/repo'), '042')
    E        +    where <function cmd_ship at 0x10afc2340> = sdlc.cmd_ship

### Call 53

Command:
    git grep -n 'Behaviour check: ' -- tests | head -5
Exit: 0
Output:
    tests/test_archive.py:3384:    "findings.md": "# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command\n"
    tests/test_evals.py:345:    "# Findings\n\n> What 002-rename-drafts's review found.\n>\n> Behaviour check: ran\n>\n"
    tests/test_evals.py:348:    "# Findings\n\n> What 002-rename-drafts's review found. Behaviour check: ran. Docs review:"
    tests/test_evals.py:350:    "# Findings\n\n> Nothing to fix.\n\nBehaviour check: ran\n": True,
    tests/test_evals.py:351:    "# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command to run\n": True,

### Call 54

Command:
    uv run --group dev pytest -q tests/test_output_checks.py -k test_ship_commits_a_factory 2>&1 | grep -E '^E |passed|failed' | head -10
Exit: 0
Output:
    E       AssertionError: ⚠  042-keep-drafts's findings.md doesn't say whether Docs review ran, and it applies: add `Docs review: ran`, or `Docs review: skipped, <why>`, to its note and re-run. Not stamping.
    E
    E       assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x10732e340>(PosixPath('<tmp>/pytest-of-<user>/pytest-890/test_ship_commits_a_factory_ti0/repo'), '042')
    E        +    where <function cmd_ship at 0x10732e340> = sdlc.cmd_ship
    E       AssertionError: ⚠  042-keep-drafts's findings.md doesn't say whether Docs review ran, and it applies: add `Docs review: ran`, or `Docs review: skipped, <why>`, to its note and re-run. Not stamping.
    E
    E       assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x10732e340>(PosixPath('<tmp>/pytest-of-<user>/pytest-890/test_ship_commits_a_factory_ti1/repo'), '042')
    E        +    where <function cmd_ship at 0x10732e340> = sdlc.cmd_ship

### Call 55

Command:
    uv run --group dev pytest -q tests/test_output_checks.py -k test_ship_commits_a_factory 2>&1 | grep -E '^E |passed|failed' | head -10
Exit: 0
Output:
    E       AssertionError: ⚠  042-keep-drafts/intent.md: impact must be one of breaking|minor|patch|none, got ''. Say what this change does to someone holding the previous release (the process doc, Releases) and re-run. Not stamping.
    E
    E       assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x10996a340>(PosixPath('<tmp>/pytest-of-<user>/pytest-898/test_ship_commits_a_factory_ti0/repo'), '042')
    E        +    where <function cmd_ship at 0x10996a340> = sdlc.cmd_ship
    E       AssertionError: ⚠  042-keep-drafts/intent.md: impact must be one of breaking|minor|patch|none, got ''. Say what this change does to someone holding the previous release (the process doc, Releases) and re-run. Not stamping.
    E
    E       assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x10996a340>(PosixPath('<tmp>/pytest-of-<user>/pytest-898/test_ship_commits_a_factory_ti1/repo'), '042')
    E        +    where <function cmd_ship at 0x10996a340> = sdlc.cmd_ship

### Call 56

Command:
    uv run --group dev pytest -q tests/test_output_checks.py -k test_ship_commits_a_factory 2>&1 | grep -E '^E |passed|failed' | head -10
Exit: 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-906/test_ship_commits_a_factory_ti0/hand/repo'
    1 failed, 1 passed, 60 deselected in 0.50s

### Call 57

Command:
    uv run --group dev pytest -q tests/test_output_checks.py -k test_ship_commits_a_factory 2>&1 | grep -E '^E |passed|failed' | head -10; sed -n 436,440p tests/test_output_checks.py
Exit: 0
Output:
    2 passed, 60 deselected in 0.53s
        folder = _change(root, 2, "test")
        _edit(folder, "intent.md", "impact:\n", "impact: minor\n")
        findings ="# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command\n"
        (folder / "findings.md").write_text(findings, "utf-8", newline="\n")
        if by == "factory":

### Call 58

Command:
    sed -n 1,32p tests/test_land.py | grep -n 'import\|REVIEWED\|needs_uv'; grep -n '^REVIEWED\|^def _verdict\|^def _recorded' tests/*.py | head
Exit: 0
Output:
    18:import shutil
    19:import subprocess
    20:import sys
    21:from pathlib import Path
    23:import in_process
    24:import intents
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train
    tests/factory_helpers.py:180:def _recorded(reply: Path, text: str | None = None) -> None:
    tests/factory_helpers.py:232:def _verdicts(root, capsys, head=None) -> dict:
    tests/test_evals.py:476:def _verdicts(scope: str, first: dict, reruns: dict | None = None) -> dict:
    tests/test_factory_park.py:72:def _verdicts(root, capsys, now: datetime, head=None, record=False) -> dict:
    tests/test_land_pr.py:37:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    tests/test_land.py:44:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    tests/test_land.py:2713:def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    tests/test_land.py:6919:def _verdict_alone(monkeypatch) -> None:
    tests/test_patch_round.py:56:def _verdicts(root: Path, capsys, record: bool = False) -> dict:
    tests/test_train.py:51:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]

### Call 59

Command:
    uv run --group dev pytest -q tests/test_land.py -k test_a_factory_tier_2_lands 2>&1 | grep -E '^E |passed|failed' | head -10
Exit: 0
Output:
    2 passed, 340 deselected in 2.04s

### Call 60

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_output_checks.py -k 'test_a_factory_tier_2_lands or test_ship_commits_a_factory' 2>&1 | grep -E '^E  .*(assert|plan)|passed|failed' | head -8
Exit: 0
Output:
    E       AssertionError: {'change': '001-planless', 'state': 'refused', 'refusals': ['sdlc.py ship refused: ⚠  001-planless/plan.md: no plan.md... it yourself rather than through the skill, ask the person to start the skill named. Not stampi
    E       assert (1, 'refused') == (0, 'committed')
    E       AssertionError: ⚠  042-keep-drafts/plan.md: no plan.md. /sdlc:spec Step 6 — Report and hand over to plan mode (plan mode) supplies it.
    E       assert 1 == 0
    2 failed, 2 passed, 400 deselected in 1.80s

### Call 61

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_output_checks.py -k 'test_a_factory_tier_2_lands or test_ship_commits_a_factory' 2>&1 | tail -1
Exit: 0
Output:
    4 passed, 400 deselected in 2.13s

### Call 62

Command:
    git grep -n 'cmd_upgrade\|"upgrade"' -- tests/test_sdlc.py tests/test_upgrade*.py 2>/dev/null | head; git grep -ln 'cmd_upgrade' tests
Exit: 0
Output:
    (eval):1: no matches found: tests/test_upgrade*.py
    tests/test_factory_decisions.py
    tests/test_sdlc.py
    tests/test_stage_lifecycle.py

### Call 63

Command:
    grep -n 'cmd_upgrade' tests/test_sdlc.py tests/test_factory_decisions.py | head; grep -n 'def test_upgrade\|def _upgrad' tests/test_sdlc.py
Exit: 0
Output:
    tests/test_sdlc.py:3216:    code = sdlc.cmd_upgrade(root, ident)
    tests/test_factory_decisions.py:1692:    return _run(capsys, factory.cmd_upgrade, root, "008")
    3203:def _upgradable(tmp_path: Path, tier: int = 1, stage: str = "build") -> tuple[Path, Path]:
    3215:def _upgrade(root: Path, capsys, ident: str = "012") -> tuple[int, dict]:
    3226:def test_upgrade_sets_tier_and_stage_by_line(tmp_path, capsys) -> None:
    3245:def test_upgrade_scaffolds_only_what_is_missing(tmp_path, capsys) -> None:
    3266:def test_upgrade_leaves_check_strict_clean(tmp_path, capsys) -> None:
    3276:def test_upgrade_refuses_and_writes_nothing(tmp_path, capsys, case) -> None:

### Call 64

Command:
    sed -n 3195,3275p tests/test_sdlc.py; sed -n 1680,1740p tests/test_factory_decisions.py | grep -n 'plan' 
Exit: 0
Output:
        (tmp_path / "b").mkdir()
        root, folder = _upgradable(tmp_path / "b", stage="plan")
        (folder / "plan.md").write_text("# a plan\n\nWritten by the builder.\n", encoding="utf-8")
        code, out = _upgrade(root, capsys)
        assert (code, out["created"], out["kept"]) == (0, ["spec.md"], ["plan.md"]), out
        written = "# a plan\n\nWritten by the builder.\n"
        assert (folder / "plan.md").read_text(encoding="utf-8") == written


    @pytest.mark.portable
    def test_upgrade_leaves_check_strict_clean(tmp_path, capsys) -> None:
        """R1, R12: a Tier 2 at `plan` with its scaffolds owes nothing yet."""
        root, folder = _upgradable(tmp_path)
        assert _upgrade(root, capsys)[0] == 0
        problems = sdlc.analyze(root, today=date(2026, 10, 17))["problems"]
        assert [p for p in problems if p["dir"].endswith(UPGRADE_NAME)] == []


    @pytest.mark.portable
    @pytest.mark.parametrize("case", ["tier-2", "stage-design", "another-change", "base-branch"])

### Call 65

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k 'upgrade' 2>&1 | grep -E '^E  .*assert|passed|failed' | head -6
Exit: 0
Output:
    E       assert (0, ['spec.md...plan.md'], []) == (0, ['spec.md'], [])
    1 failed, 6 passed, 344 deselected in 1.53s

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''# What `upgrade` takes a Tier 1 change from, and the files it owes as a Tier 2.
    UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
    UPGRADE_SCAFFOLDS = ("spec.md", "plan.md")''',
    '''# What `upgrade` takes a Tier 1 change from, and the files it scaffolds as a Tier 2: the spec
    # alone, since the factory runs it and a factory build's plan is its builder's choice (597).
    # `UPGRADE_KEEPS` are reported `kept` where they are already there.
    UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
    UPGRADE_SCAFFOLDS = ("spec.md",)
    UPGRADE_KEEPS = ("spec.md", "plan.md")''')
    rep('''    `updated:` edited in place by `stamp_shipped`'s rule, every other byte of `intent.md` kept,
        and `spec.md` and `plan.md` scaffolded from the templates `new` uses, only where missing: a
        file there already is `kept`, never written over.''',
    '''    `updated:` edited in place by `stamp_shipped`'s rule, every other byte of `intent.md` kept,
        and `spec.md` scaffolded from the template `new` uses, only where missing: a `spec.md` or a
        `plan.md` there already is `kept`, never written over, and no `plan.md` is scaffolded.''')
    rep('''    for name in UPGRADE_SCAFFOLDS:
            if (folder / name).exists():
                report["kept"].append(name)
                continue
            rendered''', '''    for name in UPGRADE_KEEPS:
            if (folder / name).exists():
                report["kept"].append(name)
                continue
            if name not in UPGRADE_SCAFFOLDS:
                continue
            rendered''')
    rep('''    "make this checkout's Tier 1 change a Tier 2, its spec and plan scaffolded",''',
        '''    "make this checkout's Tier 1 change a Tier 2, its spec scaffolded",''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py -k 'upgrade' 2>&1 | grep -E '^E  .*assert|passed|failed' | head -6
Exit: 0
Output:
    7 passed, 344 deselected in 0.71s

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''# alone, since the factory runs it and a factory build's plan is its builder's choice (597).
    # `UPGRADE_KEEPS` are reported `kept` where they are already there.
    UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
    UPGRADE_SCAFFOLDS = ("spec.md",)
    UPGRADE_KEEPS = ("spec.md", "plan.md")''', '''# alone, since the factory runs it and a factory build's plan is its builder's choice (597).
    UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
    UPGRADE_SCAFFOLDS = ("spec.md",)''')
    rep('''    for name in UPGRADE_KEEPS:''', '''    for name in (*UPGRADE_SCAFFOLDS, "plan.md"):''')
    p.write_text(t)
    EOF
    git grep -n 'UPGRADE_SCAFFOLDS\|UPGRADE_KEEPS' -- scripts plugins tests
Exit: 0
Output:
    scripts/sdlc.py:3767:UPGRADE_SCAFFOLDS = ("spec.md",)
    scripts/sdlc.py:3821:    missing = [n for n in UPGRADE_SCAFFOLDS if not template_path(home, n)[0].is_file()]
    scripts/sdlc.py:3833:    for name in (*UPGRADE_SCAFFOLDS, "plan.md"):
    scripts/sdlc.py:3837:        if name not in UPGRADE_SCAFFOLDS:

### Call 68

Command:
    sed -n 8025,8045p plugins/factory/scripts/factory.py; git grep -n "plan.md" -- tests/test_factory_decisions.py | head -20
Exit: 0
Output:
    @memo_call
    def cmd_upgrade(root: Path, ident: str) -> int:
        """Upgrade a Tier 1 change to Tier 2 during its run, once the person's answer to a blocking
        decision said so: refused unless `verdicts` names `upgrade`. Writes
        `build/round-<P>.upgraded.md`, `P` one past the newest round built or reviewed, then runs
        `sdlc.py upgrade` of this factory's own version, which sets `tier: 2` and `stage: plan` and
        scaffolds what a Tier 2 owes. The record first, so a rerun after a stop between the two
        finishes the same upgrade, writing no second record. Commits nothing."""
        state, refusal = run_state.loop_state(root, ident, None)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if state["next"] != "upgrade":
            why = f"verdicts says {state['next']!r}, not 'upgrade'"
            return emit({"change": state["change"], "refusals": [why]}, 1)
        folder, _ = find_change(root, ident)
        stage = run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage")
        upgrades = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
        if stage not in upgrades:
    tests/test_factory_decisions.py:1756:        ["spec.md", "plan.md"],
    tests/test_factory_decisions.py:1916:    assert "Tier 2" in prompt and "spec.md" in prompt and "plan.md" in prompt

### Call 69

Command:
    sed -n 1740,1765p tests/test_factory_decisions.py; sed -n 1900,1925p tests/test_factory_decisions.py
Exit: 0
Output:
        (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
        _upgraded(root, folder)
        _approved(folder)
        first = (folder / "build" / "round-1.md").read_bytes()
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and out["to"].endswith("build/round-2.md"), out
        argv = claude()[-1]["argv"]
        assert argv[-2:] == ["--resume", "s-1"], "resumed, never a new session"
        prompt = argv[1]
        assert "D1" in prompt and "Upgrade to Tier 2: keep 30 days" in prompt
        assert "Tier 2" in prompt and "spec.md" in prompt and "plan.md" in prompt
        assert "round 2" in prompt and "test first" in prompt
        assert (folder / "build" / "round-2.md").read_text().startswith("the report")
        assert (folder / "build" / "round-1.md").read_bytes() == first, "never added to round 1"
        assert (folder / "runs" / "builder.sessions").read_text() == "s-1\n"


    def test_decided_refuses_while_an_upgrade_is_under_way(tmp_path, capsys, claude) -> None:
        """R9: the upgrading decision never, and no decision at upgrade, spec or round P's build."""
        other = "- [x] D2 (builder round 1, blocking): CSV or JSON? → decided: CSV\n"

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    t = p.read_text()
    old = '''    assert (out["tier"], out["stage"], out["created"], out["kept"]) == (
            2,
            "plan",
            ["spec.md", "plan.md"],
            [],
        )'''
    new = '''    assert (out["tier"], out["stage"], out["created"], out["kept"]) == (2, "plan", ["spec.md"], [])'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''`sdlc.py upgrade` of this factory's own version, which sets `tier: 2` and `stage: plan` and
        scaffolds what a Tier 2 owes.'''
    new = '''`sdlc.py upgrade` of this factory's own version, which sets `tier: 2` and `stage: plan` and
        scaffolds the spec.'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k 'test_upgrade_writes_the_record' 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 201 deselected in 1.14s

### Call 71

Command:
    git grep -n 'plan~\|spec~' -- tests | head; grep -n 'def cli_status' -A30 scripts/sdlc.py | grep -n 'json\|analyze' | head
Exit: 0
Output:
    2:16567-    a = analyze(root)
    3:16568-    if getattr(args, "json", False):
    22:16587-        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],

### Call 72

Command:
    sed -n 16560,16600p scripts/sdlc.py; git grep -n '"status", "--json"\|status --json\|cli_status' -- tests | head -5; git grep -n '"unfilled"\]' -- tests | head
Exit: 0
Output:
                                          "seeds": found["seeds"], "startable": found["startable"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
                              "train": train_of(home), "deploys": deploys_of(home)}))  # fmt: skip
            return 0
        a["ready"] = ready_to_close(root) + held_by_rebase(home)
        a["deploys"] = deploys_of(home)
        a["factory"] = factory_enabled(home)[0]
        a["train"] = train_of(home)
        a["on_remote"] = remote_changes(home, load_config(home)[0])
        # Unconfigured, status shows only a count, so the intents behind it aren't read.
        cfg = load_config(home)[0]
    tests/test_autopilot.py:574:    """`sdlc.py` as the factory runs it, stood in for: `config` and `status --json` answered, every
    tests/test_autopilot.py:582:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:1361:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:2703:    """R10 through the real `sdlc.py` (no stand-in for `_sdlc`): `status --json` gives `next_up`'s
    tests/test_autopilot.py:3019:    """R1 through the real `sdlc.py`: `status --json` gives `direction`, its open goals and
    tests/test_board.py:158:    assert two["depends_on"] == ["001"] and two["unfilled"] == ["spec.md"] and two["checks"] == 1
    tests/test_factory_loop.py:696:    assert rec["unfilled"] == [] and rec["undone"] == []

### Call 73

Command:
    grep -n 'def _stalled_changes' -A25 scripts/sdlc.py | head -35
Exit: 0
Output:
    16538-    now = clock.strftime("%Y-%m-%dT%H:%M:%SZ")
    16539-    out = []
    16540-    for rec in a["open"]:
    16541-        folder = Path(root, rec["dir"])
    16542-        reading = rec | {
    16543-            "mode": run_mode(folder),
    16544-            "change": f"{rec['id']}-{rec['slug']}",
    16545-            "now": now,
    16546-        }
    16547-        reading |= stall(folder, reading)
    16548-        if reading["owed"] is None and reading["live"] is False:
    16549-            touched = last_touched(root, rec, trunk)
    16550-            reading["touched_ago"] = None if touched is None else clock.timestamp() - touched
    16551-        out.append({"change": reading["change"], "stage": rec["stage"],
    16552-                    "stalled": stalled_of(reading)})  # fmt: skip
    16553-    return out
    16554-
    16555-
    16556-@command(
    16557-    "status",

### Call 74

Command:
    grep -n 'json.dumps(a\b\|json.dumps(analyze\|json.dumps(a,' scripts/sdlc.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 75

Command:
    grep -n '= analyze(' scripts/*.py plugins/factory/scripts/*.py | head -20
Exit: 0
Output:
    scripts/sdlc.py:16567:    a = analyze(root)
    scripts/sdlc.py:16756:    a = analyze(root)

### Call 76

Command:
    sed -n 16740,16775p scripts/sdlc.py; sed -n 16640,16665p scripts/sdlc.py
Exit: 0
Output:
            ledger = where / run_records.RECORDS_LEDGER if where else None
            seen = (
                run_records.reading(folder, ledger) if (folder / "runs").is_dir() else {"problems": []}
            )
            reading = rec | seen | {
                "problems": rec["errors"] + seen["problems"],
                "spec_filled": "spec.md" in rec["artifacts"] and "spec.md" not in rec["unfilled"],
                # A landing stopped before its commit; one stopped after is in the ready list.
                "land_stop": run_records.read_land_stop(folder) if rec["stage"] == "test" else None,
                "mode": run_mode(folder),
                "change": f"{rec['id']}-{rec['slug']}",
                "now": a["now"],
            }  # fmt: skip
            # A landing in flight, and a record that won't read, as the board reads them.
            reading["in_flight"], problem = run_records.landing(folder, rec["stage"])
            reading["problems"] += [problem] if problem else []
            # A train landing whose loop isn't running (401), as the board reads it.
            reading["loop_idle"] = loop_idle(folder, rec["stage"])
            # A step its supervisor owes, with nothing running on it (435), as the board reads it.
            reading |= stall(folder, reading)

### Call 77

Command:
    grep -n '^def _change\b\|^def _fm\b' -A12 tests/test_sdlc.py | head -30; grep -n '^def test_a_factory_build_hides_no_other_problem' tests/test_sdlc.py
Exit: 0
Output:
    233-    (d / "intent.md").write_text(frontmatter_body, encoding="utf-8", newline="\n")
    234-    for fname, text in (extra or {}).items():
    235-        (d / fname).write_text(text, encoding="utf-8", newline="\n")
    236-    return d
    237-
    238-
    239:def _fm(**kw) -> str:
    240-    base = {
    241-        "id": "001",
    242-        "slug": "x",
    243-        "tier": 1,
    244-        "stage": "plan",
    245-        "created": "2026-10-01",
    246-        "updated": "2026-10-01",
    247-        "origin": "self",
    248-    }
    249-    base.update(kw)
    250-    lines = "\n".join(f"{k}: {v}" for k, v in base.items() if v is not None)
    251-    # A body the output checks (428) pass: written sections, a Tier 1's Approach included.
    321:def test_a_factory_build_hides_no_other_problem(tmp_path) -> None:

### Call 78

Command:
    sed -n 300,340p tests/test_sdlc.py
Exit: 0
Output:
    def test_a_factory_build_hides_no_other_problem(tmp_path) -> None:
        """597 R3: only the plan's problem is left out of a factory build: an unfilled spec or
        intent still shows."""
        d = _factory_build(tmp_path)
        (d / "spec.md").write_text(
            (REPO / "templates" / "spec.md").read_text(encoding="utf-8"), encoding="utf-8"
        )
        (d / "intent.md").write_text(
            _fm(tier=2, stage="build") + "\n<a prompt>\n<another prompt>\n", encoding="utf-8"
        )
        details = _details(tmp_path)
        assert PLAN_PROBLEM not in details
        assert "spec.md is still the template at stage: build" in details
        assert "intent.md is still the template at stage: build" in details


    @pytest.mark.parametrize(
        "bad,needle",
        [
            ({"tier": 3}, "tier must be 1 or 2"),

### Call 79

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k 'test_status_hides' 2>&1 | grep -E '^E  |passed|failed' | head -8
Exit: 0
Output:
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'001': (['intent.md', 'plan.md', 'spec.md'], ['plan.md'])} != {'001': (['intent.md', 'spec.md'], [])}
    E         Use -v to get more diff
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''def open_items(folder: Path) -> list[dict]:''', '''def shown_artifacts(folder: Path, names: list[str]) -> tuple[list[str], list[str]]:
        """The artifacts change folder `folder` holds, of `names`, and those still the template, as
        `status` and the board show them: a `plan.md` still the template that the change's build
        doesn't owe (`run_records.plan_owed()`, at any stage) is left out of both (597)."""
        unfilled = [n for n in names if is_unfilled(folder / n)]
        if "plan.md" in unfilled and not run_records.plan_owed(folder, None, True):
            return [n for n in names if n != "plan.md"], [n for n in unfilled if n != "plan.md"]
        return names, unfilled


    def open_items(folder: Path) -> list[dict]:''')
    rep('''        rec["unfilled"] = [n for n in rec["artifacts"] if is_unfilled(folder / n)]
            rec["undone"]''', '''        rec["artifacts"], rec["unfilled"] = shown_artifacts(folder, rec["artifacts"])
            rec["undone"]''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py -k 'test_status_hides' 2>&1 | grep -E '^E  |passed|failed' | head -8
Exit: 0
Output:
    E       AssertionError: assert 'plan' not in '    001  T2... intent spec'
    E
    E         'plan' is contained here:
    E               001  T2 plan      16d  x                            intent spec
    E         ?             ++++
    1 failed, 4 passed, 351 deselected in 1.12s

### Call 81

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k 'test_status_hides' 2>&1 | grep -E '^E  |passed|failed' | head -8
Exit: 0
Output:
    5 passed, 351 deselected in 1.08s

### Call 82

Command:
    sed -n 60,160p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_every_open_change_is_on_the_board_with_its_next_step(repo) -> None:
        cards = _cards(repo)
        assert list(cards) == ["001-reopen-drafts", "002-draft-history", "003-draft-export",
                               "004-draft-purge"], "a shipped change is not open"  # fmt: skip
        one, two = cards["001-reopen-drafts"], cards["002-draft-history"]
        assert (one["tier"], one["stage"], one["mode"], one["column"]) == (
            1,
            "plan",
            "manual",
            "planned",
        )
        assert one["next"] == "plan mode, then build it"
        assert one["title"] == "001 — Reopen drafts" and one["open_questions"] == 1
        assert one["undone"] == ["say why a draft closes"] and one["issue"] is None
        assert one["files"] == ["intent.md", "notes.md"] and one["problems"] == []
        assert (two["column"], two["next"]) == ("designing", "plan mode, then build it")
        assert two["depends_on"] == ["001"] and two["unfilled"] == ["spec.md"] and two["checks"] == 1
        assert "rounds" not in two, "a change built by hand has no factory fields"
        assert "progress" not in one and "progress" not in two, "nor a step track"

### Call 83

Command:
    grep -n '^ROOT\|^from\|^import' tests/test_board.py | head; uv run --group dev pytest -q tests/test_board.py -k 'test_a_factory_builds_unwritten_plan' 2>&1 | grep -E '^E  |passed|failed' | head -8
Exit: 0
Output:
    8:from __future__ import annotations
    10:import argparse
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    18:import threading
    E       AssertionError: assert ('plan.md' not in ['decision.md', 'decisions.md', 'intent.md', 'plan.md'])
    1 failed, 739 deselected in 0.87s

### Call 84

Command:
    uv run --group dev pytest -q tests/test_board.py -k 'test_a_factory_builds_unwritten_plan or test_every_open_change_is_on_the_board' 2>&1 | grep -E '^E  |passed|failed' | head -8; grep -n '"files"' scripts/board.py | head -3
Exit: 0
Output:
    2 passed, 738 deselected in 0.64s
    610:        "files": read("the folder", lambda: _files(folder), []),
    968:    notes = sdlc.run_records.file_notes(folder, entry["files"], ledger)
    969:    if NOTES in entry["files"] and entry["undone"]:

### Call 85

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_sdlc.py -k 'test_a_factory_builds_unwritten_plan or test_status_hides' 2>&1 | grep -E '^E  .*assert|passed|failed' | head -8
Exit: 0
Output:
    E       AssertionError: assert ('plan.md' not in ['decision.md', 'decisions.md', 'intent.md', 'plan.md'])
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    6 failed, 1090 deselected in 1.38s

### Call 86

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_sdlc.py -k 'test_a_factory_builds_unwritten_plan or test_status_hides' 2>&1 | grep -E "^E  .*(assert|003)|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert ('plan.md' in ['decision.md', 'decisions.md', 'intent.md'])
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E         {'003': (['intent.md', 'spec.md'], [])} != {'003': (['intent.md', 'plan.md', 'spec.md'], [])}
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E         {'003': (['intent.md', 'spec.md'], [])} != {'003': (['intent.md', 'plan.md', 'spec.md'], [])}
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}
    E         {'003': (['intent.md', 'spec.md'], [])} != {'003': (['intent.md', 'plan.md', 'spec.md'], [])}
    E       AssertionError: assert {'001': (['in...pec.md'], [])} == {'001': (['in...pec.md'], [])}

### Call 87

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_sdlc.py -k 'test_a_factory_builds_unwritten_plan or test_status_hides' 2>&1 | tail -1
Exit: 0
Output:
    6 passed, 1090 deselected in 1.42s

### Call 88

Command:
    sed -n 3340,3460p tests/test_archive.py; sed -n 2505,2570p tests/test_metrics.py
Exit: 0
Output:
        }  # fmt: skip
        line = metrics.spec_line(spec, counts, 2)
        for field in line.removeprefix("Sdlc-Spec: ").split(" "):
            assert re.fullmatch(r"[a-z_]+=(\d+|[A-Za-z0-9_.,-]+)", field), field
            if field.startswith("drift_ids="):
                assert all(re.fullmatch(r"R\d+", i) for i in field[10:].split(",")), field


    def test_spec_line_round_trips() -> None:
        """240 R7: the line reads back as the dict it was built from, numbers as ints."""
        spec = _spec(7, R1="Changed.")
        counts = {**HOST_CASE, "draft": _spec(7), "models": ["model-b", "model-a"]}
        assert metrics.parse_trailers(metrics.spec_line(spec, counts, 2))["spec"] == {
            "requirements": 7, "model": "model-a,model-b", "revisions": 0, "drift": 2,
            "drift_reqs": 1, "drift_ids": "R1", "untestable": 1, "escalations": 2,
            "escalations_cited": 2, "restarts": 1, "restarts_cited": 1,
        }  # fmt: skip


    def test_the_spec_line_leaves_rework_alone() -> None:

### Call 89

Command:
    grep -n '^FACTORY_FILES' -A12 tests/test_archive.py; grep -n 'def _tier2_shipped' -A30 tests/test_archive.py | head -40
Exit: 0
Output:
    3326-    if spec_hash:
    3327-        head += f"\nspec_hash: {spec_hash}"
    3328-    body = "# 001 — The thing\n\n## Problem\n\nIt's gone.\n\n## Outcome\n\nIt's back.\n"
    3329-    text = f"{head}\n---\n\n{body}"
    3330-    intent.write_text(text.replace("tier: 1\n", "tier: 2\n", 1), encoding="utf-8")
    3331-    if approved is not None:
    3332-        (folder / "spec.md").write_text(approved, encoding="utf-8")
    3333-        assert sdlc.cmd_mark_spec(sdlc.checkout_of(folder), "001") == 0
    3334-    for rel, body in {"spec.md": SPEC, "plan.md": PLAN, **(files or {})}.items():
    3335-        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
    3336-        (folder / rel).write_text(body, encoding="utf-8")
    3337-    assert _ship_all(root, folder.name.split("-")[0]) == 0
    3338-    tree = sdlc.checkout_of(folder)
    3339-    _git(tree, "add", "-A")
    3340-    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    3341-    return folder.name
    3342-
    3343-
    3344-def test_close_writes_the_spec_line(tmp_path, gh, capsys, monkeypatch) -> None:
    3345-    """240 R5: a Tier 2 change's `Close` carries `Sdlc-Spec` after `Sdlc-Runtime`, measured

### Call 90

Command:
    grep -n '^def test_the_spec_line_leaves_rework_alone' tests/test_metrics.py
Exit: 0
Output:
    2570:def test_the_spec_line_leaves_rework_alone() -> None:

### Call 91

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k 'test_the_spec_trailer_records_the_plan' 2>&1 | grep -E '^E  |passed|failed' | head -4
Exit: 75
Output:
    597-plan-is-the-builders-choice: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 92

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k 'test_the_spec_trailer_records_the_plan' 2>&1 | grep -E '^E  |passed|failed' | head -4
Exit: 0
Output:
    E               TypeError: spec_line() got an unexpected keyword argument 'plan'
    1 failed, 287 deselected in 0.87s

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    spec_line(spec, counts, tier)                 -> line | None  `Sdlc-Spec`''',
        '''    spec_line(spec, counts, tier, plan)           -> line | None  `Sdlc-Spec`''')
    rep('''`Sdlc-Spec: requirements=<n> model=<m> revisions=<n> drift=<lines> drift_reqs=<n>
    drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n> restarts=<n>
    restarts_cited=<n>`, read back as `spec`,''', '''`Sdlc-Spec: requirements=<n> model=<m> revisions=<n> drift=<lines> drift_reqs=<n>
    drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n> restarts=<n>
    restarts_cited=<n> plan=<0|1>`, read back as `spec`,''')
    rep('''never a dropped one's; a failure leaves it out and `Sdlc-Coverage` gains ` spec=failed`. A `Close`
    commit without it was closed before it was recorded: the retrospective works it out from history.''',
    '''never a dropped one's; a failure leaves it out and `Sdlc-Coverage` gains ` spec=failed`. A `Close`
    commit without it was closed before it was recorded: the retrospective works it out from history.
    `plan` (597) is whether the change landed with a written `plan.md`, 1 or 0, left out of a line
    written before it was recorded, which reads as unrecorded, never 0.''')
    rep('''def spec_line(spec: str | None, counts: dict | None, tier: int) -> str | None:
        """The `Sdlc-Spec` line of a Tier 2 change, from its committed `spec.md` and
        `run_records.spec_counts()`' result: `requirements=` and `model=` always, every other
        field only when it can be known, never written as 0 in its place. None for any other tier, or
        with no spec. Numbers, model words and `R<n>` ids only: the spec's text and a decision's
        reasons are read only to count."""
        if tier != 2 or not isinstance(spec, str):
            return None''', '''def spec_line(
        spec: str | None, counts: dict | None, tier: int, plan: bool | None = None
    ) -> str | None:
        """The `Sdlc-Spec` line of a Tier 2 change, from its committed `spec.md` and
        `run_records.spec_counts()`' result: `requirements=` and `model=` always, every other
        field only when it can be known, never written as 0 in its place, and last `plan=1|0` when
        `plan` says whether a written `plan.md` landed (597). None for any other tier, or with no
        spec. Numbers, model words and `R<n>` ids only: the spec's text and a decision's reasons are
        read only to count."""
        if tier != 2 or not isinstance(spec, str):
            return None
        tail = "" if plan is None else f" plan={int(bool(plan))}"''')
    rep('''    if not counts:
            return f"Sdlc-Spec: {_pairs(fields)}"
        if counts.get("revisions") is not None:''', '''    if not counts:
            return f"Sdlc-Spec: {_pairs(fields)}{tail}"
        if counts.get("revisions") is not None:''')
    rep('''        fields["restarts_cited"] = sum(1 for archive in restarts if archive in cited)
        return f"Sdlc-Spec: {_pairs(fields)}"''', '''        fields["restarts_cited"] = sum(1 for archive in restarts if archive in cited)
        return f"Sdlc-Spec: {_pairs(fields)}{tail}"''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k 'spec_line or spec_trailer' 2>&1 | grep -E '^E  |passed|failed' | head -4
Exit: 0
Output:
    5 passed, 283 deselected in 0.05s

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''def is_unfilled(path: Path) -> bool:
        """True if this artifact is still mostly the scaffold it was created from. A prompt line inside
        a fenced code block is an example, not a prompt, so fences are skipped, as `open_items()` skips
        them; but not in `checks.md`, whose fence is the check itself and holds a prompt until it's
        written."""
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            return False
        prompts, fenced = 0, False
        for line in text.splitlines():
            if FENCE_RE.match(line):
                fenced = not fenced
            elif PROMPT_RE.match(line) and (not fenced or path.name == CHECKS):
                prompts += 1
        return prompts >= UNFILLED_THRESHOLD''', '''def is_unfilled(path: Path) -> bool:
        """True if this artifact is still mostly the scaffold it was created from, by
        `unfilled_text()`'s rule; False for a file that won't read."""
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            return False
        return unfilled_text(text, path.name)


    def unfilled_text(text: str, name: str) -> bool:
        """True if `text`, an artifact named `name`, is still mostly its scaffold: the one rule, which
        `is_unfilled()` reads a file by and close a branch's blob by (597). A prompt line inside a
        fenced code block is an example, not a prompt, so fences are skipped, as `open_items()` skips
        them; but not in `checks.md`, whose fence is the check itself and holds a prompt until it's
        written."""
        prompts, fenced = 0, False
        for line in text.splitlines():
            if FENCE_RE.match(line):
                fenced = not fenced
            elif PROMPT_RE.match(line) and (not fenced or name == CHECKS):
                prompts += 1
        return prompts >= UNFILLED_THRESHOLD''')
    p.write_text(t)

    p = Path("scripts/closing.py")
    t = p.read_text()
    rep('''    (`_branch_files()`), so a change measured from history gets it too; None for any other. A
        failure drops only this line, and `Sdlc-Coverage` gains ` spec=failed`. A spec written by
        hand gets its drift from `sdlc.with_hand_spec()` (307)."""''', '''    (`_branch_files()`), so a change measured from history gets it too; None for any other. A
        failure drops only this line, and `Sdlc-Coverage` gains ` spec=failed`. A spec written by
        hand gets its drift from `sdlc.with_hand_spec()` (307). `plan=` says whether the branch's
        `plan.md` is written, by `sdlc.unfilled_text()`'s rule (597)."""''')
    rep('''        return sdlc.metrics.spec_line(show("spec.md"), counts, tier)
        except Exception:
            summary["coverage"] += " spec=failed"''', '''        plan = show("plan.md")
            written = isinstance(plan, str) and not sdlc.unfilled_text(plan, "plan.md")
            return sdlc.metrics.spec_line(show("spec.md"), counts, tier, written)
        except Exception:
            summary["coverage"] += " spec=failed"''')
    p.write_text(t)

    p = Path("scripts/retro.py")
    t = p.read_text()
    rep('''                line = sdlc.metrics.spec_line(show("spec.md"), counts, 2)''', '''                plan = show("plan.md")
                    written = isinstance(plan, str) and not sdlc.unfilled_text(plan, "plan.md")
                    line = sdlc.metrics.spec_line(show("spec.md"), counts, 2, written)''')
    p.write_text(t)
    EOF
    grep -n 'def _branch_files' -A25 scripts/closing.py | grep -n 'def show' -A8
Exit: 0
Output:
    7:304-    def show(rel: str) -> str | None:
    8-305-        return sdlc._git(main, "show", f"{branch}:{folder}/{rel}")
    9-306-
    10-307-    def listing(rel: str) -> str:
    11-308-        listed = sdlc._git(main, "ls-tree", "-r", "--name-only", branch, f"{folder}/{rel}") or ""
    12-309-        return "\n".join(path[len(folder) + 1 :] for path in listed.splitlines())
    13-310-
    14-311-    return show, listing
    15-312-

### Call 95

Command:
    uv run --group dev pytest -q tests/test_archive.py -k 'spec' 2>&1 | grep -E '^E  .*Sdlc-Spec|passed|failed' | head -12
Exit: 0
Output:
    E       ValueError: 'Sdlc-Spec: requirements=2 model=model-s revisions=0 drift=2 drift_reqs=1 drift_ids=R2 untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0' is not in list
    E       AssertionError: assert 'Sdlc-Spec: r...ids=R2 plan=1' == 'Sdlc-Spec: r... drift_ids=R2'
    E       AssertionError: assert 'Sdlc-Spec: r...reqs=0 plan=1' == 'Sdlc-Spec: r... drift_reqs=0'
    E       AssertionError: assert 'Sdlc-Spec: r...ited=0 plan=1' == 'Sdlc-Spec: r...tarts_cited=0'
    E       AssertionError: assert 'Sdlc-Spec: r...ited=0 plan=1' == 'Sdlc-Spec: r...tarts_cited=0'
    E       AssertionError: assert 'Sdlc-Spec: r...l=hand plan=1' == 'Sdlc-Spec: r...=2 model=hand'
    E         - Sdlc-Spec: requirements=2 model=hand
    E         + Sdlc-Spec: requirements=2 model=hand plan=1
    E       AssertionError: assert 'Sdlc-Spec: r...l=hand plan=1' == 'Sdlc-Spec: r...=2 model=hand'
    E         - Sdlc-Spec: requirements=2 model=hand
    E         + Sdlc-Spec: requirements=2 model=hand plan=1
    7 failed, 1 passed, 197 deselected in 8.31s

### Call 96

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("tests/test_archive.py")
    t = p.read_text()
    start = t.index("def test_close_writes_the_spec_line")
    end = t.index("def test_a_spec_line_that_fails_never_stops_close")
    seg = t[start:end]
    reps = [
     ('"untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0"\n    )\n    assert lines[at - 1]',
      '"untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1"\n    )\n    assert lines[at - 1]'),
     ('"Sdlc-Spec: requirements=2 model=hand drift=0 drift_reqs=0" if same\n        else "Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2"',
      '"Sdlc-Spec: requirements=2 model=hand drift=0 drift_reqs=0 plan=1" if same\n        else "Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2 plan=1"'),
     ('"escalations=0 escalations_cited=0 restarts=0 restarts_cited=0"\n    )\n\n\ndef test_a_spec_writers_drift',
      '"escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1"\n    )\n\n\ndef test_a_spec_writers_drift'),
     ('"untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0"\n    )\n\n\n@pytest.mark.parametrize("hashed"',
      '"untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1"\n    )\n\n\n@pytest.mark.parametrize("hashed"'),
     ('assert _spec_line(root) == "Sdlc-Spec: requirements=2 model=hand"\n',
      'assert _spec_line(root) == "Sdlc-Spec: requirements=2 model=hand plan=1"\n'),
    ]
    for o, n in reps:
        assert seg.count(o) == 1, o
        seg = seg.replace(o, n)
    seg += '''def test_close_records_a_factory_tier_2_that_landed_with_no_plan(
        tmp_path, gh, capsys, monkeypatch
    ) -> None:
        """597 R13: a Tier 2 the factory built, its plan left the template, closes with `plan=0` on
        `Sdlc-Spec`, the template owed by no one."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        root = _repo(tmp_path)
        template = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
        files = {**FACTORY_FILES, "runs/builder.sessions": "s1\\n", "plan.md": template}
        _tier2_shipped(root, files)
        code, out = _close(root, capsys, "001")
        assert code == 0, out
        assert _spec_line(root).endswith(" restarts_cited=0 plan=0"), _spec_line(root)


    '''
    t = t[:start] + seg + t[end:]
    p.write_text(t)
    EOF
    grep -n '^ROOT\|^REPO' tests/test_archive.py | head -3; uv run --group dev pytest -q tests/test_archive.py -k 'spec' 2>&1 | grep -E '^E  |passed|failed' | head -12
Exit: 0
Output:
    34:ROOT = Path(__file__).resolve().parents[1]
    8 passed, 198 deselected in 16.27s

### Call 97

Command:
    uv run --group dev pytest -q tests/test_archive.py -k 'test_close_records_a_factory_tier_2' 2>&1 | grep -E '^E  |passed|failed' | head -6
Exit: 75
Output:
    597-plan-is-the-builders-choice: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 98

Command:
    uv run --group dev pytest -q tests/test_archive.py -k 'test_close_records_a_factory_tier_2' 2>&1 | grep -E '^E  |passed|failed' | head -6
Exit: 75
Output:
    597-plan-is-the-builders-choice: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 99

Command:
    grep -n 'plan' plugins/factory/agents/builder.md
Exit: 0
Output:
    11:skills/test-driven-development, skills/planning-and-task-breakdown. See NOTICE.
    30:## First: the plan (Tier 2)
    32:Before any code, write `.sdlc/work/NNN-slug/plan.md`, replacing the scaffold's prompts. Read the
    33:code first; the plan's value is that it was written after reading it.
    40:they point at before your plan rests on it. The same holds while you rework.
    48:A Tier 1 change gets no `plan.md` unless its Approach touches more than a couple of files; then
    86:edit after it voids it, `plan.md`, `notes.md` and `checks.md` included, as does staging a file, and
    150:When the build departs from `plan.md`, update `plan.md`: a plan that no longer says what was built
    244:then resumed for the next round, told the answer: rewrite `plan.md` against the approved spec
    280:`plan.md`, and anything left in `notes.md`. Leave the gate's result to `build/round-N.gate.md`,

### Call 100

Command:
    sed -n 26,52p plugins/factory/agents/builder.md; echo ----; sed -n 146,154p plugins/factory/agents/builder.md; echo ----; sed -n 240,248p plugins/factory/agents/builder.md; echo ---; sed -n 276,284p plugins/factory/agents/builder.md
Exit: 0
Output:
    ----
    - DECISION: [blocking] Upgrade to Tier 2? Drafts need a retention policy the Approach doesn't settle. Options: upgrade to Tier 2; stay Tier 1 without retention. Recommend upgrade to Tier 2: the policy needs requirements to check against.
    ```

    If the person upgrades it, a spec-writer drafts the spec and the person approves it. You are
    then resumed for the next round, told the answer: rewrite `plan.md` against the approved spec
    first, keeping what still holds, then build to it, test first. A change is upgraded once, and
    never back.

    ## Rework rounds
    ---
    modules the diff touches.

    A short report: the slices built, the tests added and what they prove, with each requirement's
    broken run (*Prove it can fail*), the named tests you ran and their counts, what changed in
    `plan.md`, and anything left in `notes.md`. Leave the gate's result to `build/round-N.gate.md`,
    which the script writes after your report. In a rework round, one line per `- KEPT:` change saying
    what you did about it. Then every `- DECISION:` line you raised this time. The skill writes the
    report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are collected.

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/builder.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''## First: the plan (Tier 2)

    Before any code, write `.sdlc/work/NNN-slug/plan.md`, replacing the scaffold's prompts. Read the
    code first; the plan's value is that it was written after reading it.

    **You may start read-only sub-agents to read it**, when the change reaches across more code than
    you can read well yourself: `Explore` to find and read what a part of the repo holds, `Plan` to
    weigh how a piece should be built, each with one narrow question, several at once when they're
    independent. Never any other kind: they read and report, they never write, edit or commit, so you
    stay the only one who changes the change. What they report is a lead, not a fact: read the code
    they point at before your plan rests on it. The same holds while you rework.

    - **Files to change**, and the existing functions to reuse rather than re-derive.
    - **Work order** as vertical slices: each slice a thin path through every layer it needs, that
      works and is tested on its own. Not "all the models, then all the handlers".
    - **Tests**: which requirement each test proves.
    - **Rollback**: what `git revert` wouldn't undo (data written, something published), and how.

    A Tier 1 change gets no `plan.md` unless its Approach touches more than a couple of files; then
    write one the same way.
    ''', '''## First: read the code

    Read the code the change touches before you change it.

    **You may start read-only sub-agents to read it**, when the change reaches across more code than
    you can read well yourself: `Explore` to find and read what a part of the repo holds, `Plan` to
    weigh how a piece should be built, each with one narrow question, several at once when they're
    independent. Never any other kind: they read and report, they never write, edit or commit, so you
    stay the only one who changes the change. What they report is a lead, not a fact: read the code
    they point at before your build rests on it. The same holds while you rework.

    A `plan.md` in the change folder is your choice, at any tier: write one if it helps, kept short,
    naming its files under `## Files to change`, the heading the board reads. A scaffold left
    unfilled is no plan. Either way, the reviewers and the approver work from the spec, the diff and
    the reviews.
    ''')
    rep('''When the build departs from `plan.md`, update `plan.md`: a plan that no longer says what was built
    misleads the review that reads it.

    ''', '')
    rep('''then resumed for the next round, told the answer: rewrite `plan.md` against the approved spec
    first, keeping what still holds, then build to it, test first. A change is upgraded once, and
    never back.''', '''then resumed for the next round, told the answer: build to the approved spec, test first. A
    change is upgraded once, and never back.''')
    rep('''broken run (*Prove it can fail*), the named tests you ran and their counts, what changed in
    `plan.md`, and anything left in `notes.md`.''', '''broken run (*Prove it can fail*), the named tests you ran and their counts, what changed in
    `plan.md` when there is one, and anything left in `notes.md`.''')
    p.write_text(t)
    EOF
    git grep -n -i 'the plan\b\|plan\.md' -- plugins/factory/agents/builder.md
Exit: 0
Output:
    plugins/factory/agents/builder.md:41:A `plan.md` in the change folder is your choice, at any tier: write one if it helps, kept short,
    plugins/factory/agents/builder.md:81:edit after it voids it, `plan.md`, `notes.md` and `checks.md` included, as does staging a file, and
    plugins/factory/agents/builder.md:271:`plan.md` when there is one, and anything left in `notes.md`. Leave the gate's result to `build/round-N.gate.md`,

### Call 102

Command:
    git grep -n -e 'First: the plan' -e 'Before any code' -e 'Prove it can fail' -e 'a Tier 1 change gets no' -- tests plugins docs | grep -v '^plugins/factory/agents/builder.md' | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 103

Command:
    sed -n 18,23p plugins/factory/agents/approver.md; echo; sed -n 47,53p plugins/factory/agents/approver.md; echo; sed -n 183,192p plugins/factory/agents/approver.md; echo; sed -n 20,25p plugins/factory/agents/arbiter.md; echo; sed -n 20,25p plugins/factory/agents/reviewer-code.md; echo; sed -n 19,24p plugins/factory/agents/reviewer-docs.md; echo; sed -n 16,22p plugins/factory/agents/reviewer-test.md
Exit: 0
Output:
    The change folder and round in the prompt. Read `intent.md`, `spec.md` (its numbered requirements)
    and `plan.md`, then the diff: `git diff` and `git status` in the worktree (the work is uncommitted
    by design). Read the repo's policy doc for its invariants (`docs.policy` in `.sdlc/config.toml`,
    else `CLAUDE.md`, or `AGENTS.md` where that's the only one) and its review doc, if present, for
    the failure classes this repo adds to the passes below: those come first (`docs.review`, else

    `[docs] context` and `[docs] reviewed`, as files), and `Stale lines:`, each doc line that names a
    path the diff deletes or renames, which the script found and you judge. Read `intent.md`,
    `spec.md` and `plan.md`, then the diff: `git diff` and `git status` in the worktree (the work is
    uncommitted by design). Read every doc the prompt names, plus any `CLAUDE.md` or `AGENTS.md` in
    a directory above a changed path.


    ## What you're given

    The change folder and round in the prompt. Read `spec.md` (Tier 2) or the intent's Approach
    (Tier 1), `plan.md`'s Tests section, and the diff (`git diff`, `git status`). Read the repo's
    `CLAUDE.md` for how its tests run and what a healthy run looks like.

    A landing round's change is committed: read the diff its prompt names, from the commit the

### Call 104

Command:
    grep -n 'Verification' plugins/factory/agents/reviewer-test.md | head -5; sed -n 105,114p plugins/factory/agents/approver.md
Exit: 0
Output:
    intent `closes:` an issue: the prompt says when, and then each default is SETTLED or ESCALATED. A
    READY resting on a default it may not carry is asked again, once. When in doubt, escalate it.

    **When the rounds ran out** with changes still kept (the prompt says so), the loop didn't
    converge, and another round of the same rarely does: the decision is ESCALATE, with a
    `## Reconsider the approach` section saying what kept coming back, round to round, and whether the
    spec, the plan or the approach is what should change, not only the code. A run also stops this
    way before its rounds run out, when the arbiter kept the same change two rounds running or the
    builder reports a requirement it can't test (the prompt names which): then say, in that section,
    the next step you'd take, a requirement to rewrite, a model to try or an approach to change. The

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for o, n in pairs:
            assert t.count(o) == 1, (path, o)
            t = t.replace(o, n)
        p.write_text(t)
    edit("plugins/factory/agents/approver.md", [
     ('''The change folder in the prompt. Read `intent.md`, `spec.md` (Tier 2), `plan.md`, every
    `reviews/round-N/*.md` in order,''', '''The change folder in the prompt. Read `intent.md`, `spec.md` (Tier 2), `plan.md` when there is
    one (the builder's choice; a scaffold left unfilled is none), every `reviews/round-N/*.md` in order,'''),
     ('''departing from the spec in a way `plan.md` doesn't explain;''', '''departing from the spec in a way nothing in the folder explains;'''),
     ('''and committed with the item. Start from `plan.md`'s Rollback, checked against the paths actually
      touched.''', '''and committed with the item. Start from `plan.md`'s Rollback where there is one, else from the
      paths actually touched and the reviews, always checked against those paths.'''),
    ])
    edit("plugins/factory/agents/arbiter.md", [
     ('''Read `intent.md`, `spec.md` (Tier 2) and `plan.md`, then the code each change
    names,''', '''Read `intent.md`, `spec.md` (Tier 2) and `plan.md` when there is one, then the
    code each change names,'''),
    ])
    edit("plugins/factory/agents/reviewer-code.md", [
     ('''The change folder and round in the prompt. Read `intent.md`, `spec.md` (its numbered requirements)
    and `plan.md`, then the diff:''', '''The change folder and round in the prompt. Read `intent.md`, `spec.md` (its numbered requirements)
    and `plan.md` when there is one, then the diff:'''),
    ])
    edit("plugins/factory/agents/reviewer-docs.md", [
     ('''`spec.md` and `plan.md`, then the diff:''', '''`spec.md` and `plan.md` when there is one, then the diff:'''),
    ])
    edit("plugins/factory/agents/reviewer-test.md", [
     ('''The change folder and round in the prompt. Read `spec.md` (Tier 2) or the intent's Approach
    (Tier 1), `plan.md`'s Tests section, and the diff (`git diff`, `git status`).''', '''The change folder and round in the prompt. Read `spec.md` (Tier 2), its Verification included, or
    the intent's Approach (Tier 1), `plan.md`'s Tests section when there is one, and the diff
    (`git diff`, `git status`).'''),
    ])
    EOF
    awk 'length > 100 {print FILENAME": "FNR": "length}' plugins/factory/agents/*.md | head
Exit: 0
Output:
    plugins/factory/agents/approver.md: 3: 449
    plugins/factory/agents/approver.md: 21: 165
    plugins/factory/agents/approver.md: 50: 101
    plugins/factory/agents/approver.md: 135: 105
    plugins/factory/agents/approver.md: 158: 104
    plugins/factory/agents/approver.md: 179: 108
    plugins/factory/agents/approver.md: 188: 161
    plugins/factory/agents/arbiter.md: 3: 403
    plugins/factory/agents/autopilot-planner.md: 3: 480
    plugins/factory/agents/autopilot-planner.md: 62: 101

### Call 106

Command:
    sed -n 20,23p plugins/factory/agents/approver.md; echo; sed -n 48,52p plugins/factory/agents/approver.md; echo; sed -n 185,190p plugins/factory/agents/approver.md; git diff --stat -- plugins/factory/agents/approver.md
Exit: 0
Output:
    The change folder in the prompt. Read `intent.md`, `spec.md` (Tier 2), `plan.md` when there is
    one (the builder's choice; a scaffold left unfilled is none), every `reviews/round-N/*.md` in order, and `notes.md`: its unticked `- [ ]` lines include what the last
    round still asked for, carried there because the rounds ran out. Read `decisions.md`, the ledger
    of the calls the agents raised for the person: a ticked line was decided by them (`→ decided:`),

    **ESCALATE** when a person needs to look before anything else happens: a Critical or High finding
    still open; a reviewer and the builder disagreeing over a round without resolution; the build
    departing from the spec in a way nothing in the folder explains; a requirement the reviewers couldn't
    find code or a test for; a blocking decision (never a `finding` line) in `decisions.md` still
    unticked; a default you

      a `(…)` note after one is ignored. A way back that takes steps ends its line with a colon and
      gives them as a list indented under it, each step on its own line; every indented line is shown
      and committed with the item. Start from `plan.md`'s Rollback where there is one, else from the
      paths actually touched and the reviews, always checked against those paths. It goes into the commit as `How to recover:`; a path with no item, or an item whose
      subject covers none of the paths, keeps the change out of the landing, for `/sdlc:ship`.
     plugins/factory/agents/approver.md | 10 +++++-----
     1 file changed, 5 insertions(+), 5 deletions(-)

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/approver.md"); t = p.read_text()
    pairs = [
    ('''The change folder in the prompt. Read `intent.md`, `spec.md` (Tier 2), `plan.md` when there is
    one (the builder's choice; a scaffold left unfilled is none), every `reviews/round-N/*.md` in order, and `notes.md`: its unticked `- [ ]` lines include what the last
    round still asked for, carried there because the rounds ran out.''',
    '''The change folder in the prompt. Read `intent.md`, `spec.md` (Tier 2), `plan.md` when there is
    one (the builder's choice; a scaffold left unfilled is none), every `reviews/round-N/*.md` in
    order, and `notes.md`: its unticked `- [ ]` lines include what the last round still asked for,
    carried there because the rounds ran out.'''),
    ('''still open; a reviewer and the builder disagreeing over a round without resolution; the build
    departing from the spec in a way nothing in the folder explains; a requirement the reviewers couldn't
    find code or a test for;''', '''still open; a reviewer and the builder disagreeing over a round without resolution; the build
    departing from the spec in a way nothing in the folder explains; a requirement the reviewers
    couldn't find code or a test for;'''),
    ('''  and committed with the item. Start from `plan.md`'s Rollback where there is one, else from the
      paths actually touched and the reviews, always checked against those paths. It goes into the commit as `How to recover:`; a path with no item, or an item whose
      subject covers none of the paths, keeps the change out of the landing, for `/sdlc:ship`.''',
    '''  and committed with the item. Start from `plan.md`'s Rollback where there is one, else from the
      paths actually touched and the reviews, always checked against those paths. It goes into the
      commit as `How to recover:`; a path with no item, or an item whose subject covers none of the
      paths, keeps the change out of the landing, for `/sdlc:ship`.'''),
    ]
    for o, n in pairs:
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    EOF
    git diff -U0 -- plugins/factory/agents | grep '^+' | awk 'length > 101'
Exit: 0
Output:
    +couldn't find code or a test for; a blocking decision (never a `finding` line) in `decisions.md` still
    +and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the work is uncommitted
    +`spec.md` and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the work is

### Call 108

Command:
    sed -n 48,53p plugins/factory/agents/approver.md; echo; sed -n 21,26p plugins/factory/agents/reviewer-code.md; echo; sed -n 18,24p plugins/factory/agents/reviewer-docs.md; echo; sed -n 20,24p plugins/factory/agents/arbiter.md
Exit: 0
Output:
    The change folder and round in the prompt. Read `intent.md`, `spec.md` (its numbered requirements)
    and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the work is uncommitted
    by design). Read the repo's policy doc for its invariants (`docs.policy` in `.sdlc/config.toml`,
    else `CLAUDE.md`, or `AGENTS.md` where that's the only one) and its review doc, if present, for
    the failure classes this repo adds to the passes below: those come first (`docs.review`, else
    `.sdlc/REVIEW.md`). A review doc that is a whole copy of the plugin's review guide holds its passes

    The change folder and round in the prompt, then `Docs:`, the docs you read (the base branch's
    `[docs] context` and `[docs] reviewed`, as files), and `Stale lines:`, each doc line that names a
    path the diff deletes or renames, which the script found and you judge. Read `intent.md`,
    `spec.md` and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the work is
    uncommitted by design). Read every doc the prompt names, plus any `CLAUDE.md` or `AGENTS.md` in
    a directory above a changed path.


    its role (`- C1: code: …`), and from the factory's script: `untouched` (changes on a path this
    change doesn't touch), `repeats` (changes an earlier round already answered) and `settled` (what
    those answers were). Read `intent.md`, `spec.md` (Tier 2) and `plan.md` when there is one, then the
    code each change names, and the diff (`git diff`, `git status`: the work is uncommitted by design).

### Call 109

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for o, n in pairs:
            assert t.count(o) == 1, (path, o)
            t = t.replace(o, n)
        p.write_text(t)
    edit("plugins/factory/agents/approver.md", [(
    '''departing from the spec in a way nothing in the folder explains; a requirement the reviewers
    couldn't find code or a test for; a blocking decision (never a `finding` line) in `decisions.md` still
    unticked; a default you''',
    '''departing from the spec in a way nothing in the folder explains; a requirement the reviewers
    couldn't find code or a test for; a blocking decision (never a `finding` line) in `decisions.md`
    still unticked; a default you''')])
    edit("plugins/factory/agents/reviewer-code.md", [(
    '''and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the work is uncommitted
    by design). Read the repo's policy doc''',
    '''and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the
    work is uncommitted by design). Read the repo's policy doc''')])
    edit("plugins/factory/agents/reviewer-docs.md", [(
    '''`spec.md` and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the work is
    uncommitted by design). Read every doc''',
    '''`spec.md` and `plan.md` when there is one, then the diff: `git diff` and `git status` in the
    worktree (the work is uncommitted by design). Read every doc''')])
    EOF
    git diff -U0 -- plugins/factory/agents | grep '^+' | awk 'length > 101'
Exit: 0
Output:
    +work is uncommitted by design). Read the repo's policy doc for its invariants (`docs.policy` in `.sdlc/config.toml`,
    +worktree (the work is uncommitted by design). Read every doc the prompt names, plus any `CLAUDE.md` or `AGENTS.md` in

### Call 110

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    def rewrap(path, start):
        p = Path(path); lines = p.read_text().split("\n")
        i = next(k for k, l in enumerate(lines) if l.startswith(start))
        j = i
        while j < len(lines) and lines[j].strip():
            j += 1
        para = " ".join(l.strip() for l in lines[i:j])
        new = textwrap.wrap(para, 100, break_long_words=False, break_on_hyphens=False)
        lines[i:j] = new
        p.write_text("\n".join(lines))
    rewrap("plugins/factory/agents/reviewer-code.md", "The change folder and round in the prompt. Read `intent.md`")
    rewrap("plugins/factory/agents/reviewer-docs.md", "The change folder and round in the prompt, then `Docs:`")
    EOF
    git diff -U0 -- plugins/factory/agents | grep '^+' | awk 'length > 101'; git diff -- plugins/factory/agents/reviewer-code.md plugins/factory/agents/reviewer-docs.md
Exit: 0
Output:
     round rebased it onto, never one against the base branch as it is now, which may hold commits
    diff --git a/plugins/factory/agents/reviewer-docs.md b/plugins/factory/agents/reviewer-docs.md
    index ec3f32b4..fc3436bb 100644
    --- a/plugins/factory/agents/reviewer-docs.md
    +++ b/plugins/factory/agents/reviewer-docs.md
    @@ -17,10 +17,10 @@ hand). You never commit, push, merge, switch branch or edit a file.

     The change folder and round in the prompt, then `Docs:`, the docs you read (the base branch's
     `[docs] context` and `[docs] reviewed`, as files), and `Stale lines:`, each doc line that names a
    -path the diff deletes or renames, which the script found and you judge. Read `intent.md`,
    -`spec.md` and `plan.md`, then the diff: `git diff` and `git status` in the worktree (the work is
    -uncommitted by design). Read every doc the prompt names, plus any `CLAUDE.md` or `AGENTS.md` in
    -a directory above a changed path.
    +path the diff deletes or renames, which the script found and you judge. Read `intent.md`, `spec.md`
    +and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the
    +work is uncommitted by design). Read every doc the prompt names, plus any `CLAUDE.md` or `AGENTS.md`
    +in a directory above a changed path.

     A landing round's change is committed: read the diff its prompt names, from the commit the round
     rebased it onto, never one against the base branch as it is now.

### Call 111

Command:
    sed -n 2255,2262p plugins/factory/scripts/factory.py; sed -n 2522,2529p plugins/factory/scripts/factory.py
Exit: 0
Output:
                f"rebuilds from round {restart['round']} with the approver's reasons"
            )
        elif upgraded:
            opening = (
                f"Write this spec and carry on {change}'s factory run as Tier 2: the builder, "
                f"resumed, rewrites plan.md against it and builds round {upgraded['round']}"
            )
        elif start.get("spec"):
                f"the builder rebuilds from round {restart['round']}."
            )
        elif upgraded:
            opening = (
                f"Yes writes this spec and carries on {change} as Tier 2: the builder rewrites "
                f"plan.md against it and builds round {upgraded['round']}."
            )
        elif start.get("spec"):

### Call 112

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for o, n in pairs:
            assert t.count(o) == 1, (path, o)
            t = t.replace(o, n)
        p.write_text(t)
    edit("plugins/factory/scripts/factory.py", [
    ('''            f"Write this spec and carry on {change}'s factory run as Tier 2: the builder, "
                f"resumed, rewrites plan.md against it and builds round {upgraded['round']}"''',
    '''            f"Write this spec and carry on {change}'s factory run as Tier 2: the builder, "
                f"resumed, builds round {upgraded['round']} to it"'''),
    ('''            f"Yes writes this spec and carries on {change} as Tier 2: the builder rewrites "
                f"plan.md against it and builds round {upgraded['round']}."''',
    '''            f"Yes writes this spec and carries on {change} as Tier 2: the builder builds "
                f"round {upgraded['round']} to it."'''),
    ])
    edit("plugins/factory/prompts/build.md", [
    ("Build it: plan.md first (Tier 2), then the code, test first.", "Build it, test first."),
    ("build round ${round} to answer it, plan.md first where the approach changes, then the code, test first.",
     "build round ${round} to answer it, test first."),
    ("Rewrite ${rel}/plan.md against it first, keeping what still holds of your plan so far, then build round ${round} to the spec, test first.",
     "Build round ${round} to the spec, test first."),
    ])
    EOF
    sed -n 1,30p plugins/factory/prompts/build.md
Exit: 0
Output:
    ## restart

    The approver escalated this change after round ${before}, and the person sent it back for another build: read ${rel}/${archive} and build round ${round} to answer it, test first.

    ## skip

    This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, any of ${skippable} whose review it doesn't need can be left out, one line each, `- SKIP REVIEW: <reviewer>: <why>`, the why sayin

    ## restart-words

    The person adds: ${words}

    ## upgraded

    ${decision} is decided in decisions.md: ${answer}. So this change is now Tier 2, upgraded before round ${round}, and ${rel}/spec.md is its approved spec. Build round ${round} to the spec, test first. Every other ticked line in decisions.md

    ## autopilot

    This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `-

### Call 113

Command:
    grep -n 'Build it, test first' plugins/factory/scripts/*.py; sed -n 482,495p tests/test_factory_depth.py; git grep -n 'rewrites plan\|plan.md against' -- tests | head
Exit: 0
Output:
    def test_the_build_question_carries_on_an_upgraded_run(tmp_path, capsys) -> None:
        root, folder = _tier1_run(tmp_path, config='[review]\nsensitive = ["src/auth/"]\n')
        _upgraded(root, folder)
        assert _question(root, capsys) == (
            f"Write this spec and carry on {NAME}'s factory run as Tier 2: the builder, resumed, "
            "rewrites plan.md against it and builds round 2, with no gate configured, code, security, "
            "test and behaviour review it in up to 3 more rounds (or code, test and behaviour in up "
            "to 2 rounds, less any of test and behaviour its builder's first report skips with a "
            "reason, plus one docs-only round when the last keeps only doc changes, when the "
            "diff touches no sensitive path), an arbiter weighs each round's "
            "findings, the approver decides, its acceptance checks run before stage: test when "
            "every command is on the read-only list, at most 29 more agent runs, agents in auto, all "
    tests/prompts/build-upgraded.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. D3 is decided in decisions.md: upgrade to Tier 2: drafts need a retention policy. So this change is now Tier 2, upgraded before round 2, and .
    tests/test_factory_depth.py:489:        "rewrites plan.md against it and builds round 2, with no gate configured, code, security, "

### Call 114

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for o, n in pairs:
            assert t.count(o) == 1, (path, o)
            t = t.replace(o, n)
        p.write_text(t)
    edit("tests/test_factory_depth.py", [(
    '''        f"Write this spec and carry on {NAME}'s factory run as Tier 2: the builder, resumed, "
            "rewrites plan.md against it and builds round 2, with no gate configured, code, security, "''',
    '''        f"Write this spec and carry on {NAME}'s factory run as Tier 2: the builder, resumed, "
            "builds round 2 to it, with no gate configured, code, security, "''')])
    edit("tests/test_factory_decisions.py", [(
    '''    assert "Tier 2" in prompt and "spec.md" in prompt and "plan.md" in prompt''',
    '''    assert "Tier 2" in prompt and "spec.md" in prompt and "plan.md" not in prompt''')])
    edit("tests/test_prompts.py", [('''    "Build it: plan.md first",''', '''    "Build it, test first.",''')])
    EOF
    git grep -n 'Yes writes this spec and carries on' -- tests | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 115

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k test_every_prompt_matches_its_recorded_copy 2>&1 | tail -2; git status --short tests/prompts
Exit: 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve-deleted]
    87 failed, 23 deselected in 1.20s
     M tests/prompts/build-autopilot.txt
     M tests/prompts/build-restart-reconsider-words.txt
     M tests/prompts/build-restart-reconsider.txt
     M tests/prompts/build-restart-words.txt
     M tests/prompts/build-restart.txt
     M tests/prompts/build-skip.txt
     M tests/prompts/build-upgraded.txt
     M tests/prompts/build.txt

### Call 116

Command:
    git diff --word-diff=plain tests/prompts | grep -E '\[-|\{\+' | cut -c1-300
Exit: 0
Output:
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Build [-it: plan.md first (Tier 2), then the code,-]{+it,+} test first.
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. The approver escalated this change after round 2, and the person sent it back for another build: read .sdlc/work/008-reopen-drafts/decision-1.md and build round 3 to answer it,[
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. The approver escalated this change after round 2, and the person sent it back for another build: read .sdlc/work/008-reopen-drafts/decision-1.md and build round 3 to answer it,[
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. The approver escalated this change after round 2, and the person sent it back for another build: read .sdlc/work/008-reopen-drafts/decision-1.md and build round 3 to answer it,[
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. The approver escalated this change after round 2, and the person sent it back for another build: read .sdlc/work/008-reopen-drafts/decision-1.md and build round 3 to answer it,[
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Build [-it: plan.md first (Tier 2), then the code,-]{+it,+} test first.
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. D3 is decided in decisions.md: upgrade to Tier 2: drafts need a retention policy. So this change is now Tier 2, upgraded before round 2, and .sdlc/work/008-reopen-drafts/spec.md
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Build [-it: plan.md first (Tier 2), then the code,-]{+it,+} test first.

### Call 117

Command:
    uv run --group dev pytest -q -n 4 tests/test_prompts.py tests/test_factory_depth.py tests/test_factory_decisions.py tests/test_archive.py -k 'prompt or upgrade or upgraded or spec or test_close_records_a_factory_tier_2' 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_a_prompt_file_that_doesnt_match_is_refused[unfilled-placeholder]
    FAILED tests/test_prompts.py::test_a_prompt_file_that_doesnt_match_is_refused[stray-$]
    2 failed, 157 passed in 6.46s

### Call 118

Command:
    grep -n 'def test_a_prompt_file_that_doesnt_match_is_refused' -B30 tests/test_prompts.py | grep -n 'plan\|first' 
Exit: 0
Output:
    11:804-    for artifact in ("spec.md", "plan.md"):
    24:817-        ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),
    27:820-        ("build", "Build it: plan.md", "Build it: $5 plan.md", "$"),

### Call 119

Command:
    sed -n 812,825p tests/test_prompts.py
Exit: 0
Output:
    @needs_files
    @pytest.mark.parametrize(
        "name, old, new, why",
        [
            ("build", "## upgraded\n", "## upgrade\n", "part upgrade"),
            ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),
            ("build", "build round ${round} to the spec", "build round ${rounds} to", "${rounds}"),
            ("common", "check ${ident}`", "check`", "${ident}"),
            ("build", "Build it: plan.md", "Build it: $5 plan.md", "$"),
        ],
        ids=["missing-part", "extra-part", "unfilled-placeholder", "unnamed-placeholder", "stray-$"],
    )
    def test_a_prompt_file_that_doesnt_match_is_refused(
        tmp_path, monkeypatch, capsys, name, old, new, why

### Call 120

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py"); t = p.read_text()
    for o, n in [
     ('''        ("build", "build round ${round} to the spec", "build round ${rounds} to", "${rounds}"),''',
      '''        ("build", "Build round ${round} to the spec", "Build round ${rounds} to", "${rounds}"),'''),
     ('''        ("build", "Build it: plan.md", "Build it: $5 plan.md", "$"),''',
      '''        ("build", "Build it, test first.", "Build it: $5, test first.", "$"),'''),
    ]:
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_prompts.py -k test_a_prompt_file_that_doesnt_match_is_refused 2>&1 | tail -1
Exit: 0
Output:
    5 passed, 105 deselected in 0.66s

### Call 121

Command:
    uv run --group dev pytest -q tests/test_archive.py tests/test_metrics.py -k 'test_close_records_a_factory_tier_2 or test_the_spec_trailer_records_the_plan' 2>&1 | grep -E '^E  .*(assert|plan)|passed|failed' | head -6
Exit: 0
Output:
    E       AssertionError: Sdlc-Spec: requirements=2 model=hand untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x109bd56b0>(' restarts_cited=0 plan=0')
    E        +    where <built-in method endswith of str object at 0x109bd56b0> = 'Sdlc-Spec: requirements=2 model=hand untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1'.endswith
    E        +      where 'Sdlc-Spec: requirements=2 model=hand untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1' = _spec_line(PosixPath('<tmp>/pytest-of-jafael
    E           AssertionError: assert 'plan=' not in 'Sdlc-Spec: ...=hand plan=0'

### Call 122

Command:
    uv run --group dev pytest -q tests/test_archive.py tests/test_metrics.py -k 'test_close_records_a_factory_tier_2 or test_the_spec_trailer_records_the_plan' 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 492 deselected in 1.13s

### Call 123

Command:
    sed -n 90,96p AGENTS.md; echo ----; sed -n 985,996p docs/REFERENCE.md; echo ----; sed -n 1164,1174p docs/REFERENCE.md; echo ----; sed -n 264,276p guide/process.md
Exit: 0
Output:
    your templates where they are missing (a file there already is kept), and refuses on the base
    branch, at any other stage, or for a change already at Tier 2. It is one-way: there is no
    downgrade. The factory runs it when the person's answer to a blocking decision starts `upgrade
    to Tier 2` (`plugins/factory/README.md`). Once a change
    lands, `/sdlc:close` takes its folder off `main` in a commit of its own, so `.sdlc/work/` never
    fills up with finished changes: the change's commit keeps them in history. `.sdlc/work/inbox.md` is
    ----

    ### Stage 3 — Build → plan mode

    No skill; plan mode already *is* this stage, and a skill would only compete with it. Start a
    session in plan mode, point it at `spec.md` (or the intent's Approach), interrogate the plan,
    approve it, save it as `plan.md`, advance `stage: build`, and implement. **Nothing is implemented
    without an accepted plan.** A Tier 2 change owes `plan.md` from `stage: build` on, and
    `sdlc.py vet` says so; for Tier 1 it's worth saving when the plan touches more than a couple of
    files. When the build departs from the plan, update `plan.md` in the same commit: a plan that no
    longer says what was built misleads the review that reads it.

    **The policy doc is the standing context**: under a page, checked into git. When Claude makes the same
    mistake twice, the correction goes into it; `/sdlc:ship`'s context pass is where that is weighed.

### Call 124

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for o, n in pairs:
            assert t.count(o) == 1, (path, o)
            t = t.replace(o, n)
        p.write_text(t)
    edit("AGENTS.md", [(
    '''**Tiers and stages.** Tier 0 gets no folder, Tier 1 an `intent.md`, Tier 2 `intent.md`, `spec.md`
    and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a
    change between them and each step's guard, and `STAGES`, `SPEC_REQUIRED_FROM` and
    `PLAN_REQUIRED_FROM` are read from it: with `TIER_ARTIFACTS`, they define what `vet` requires.''',
    '''**Tiers and stages.** Tier 0 gets no folder, Tier 1 an `intent.md`, Tier 2 `intent.md`, `spec.md`
    and `plan.md`, though a factory build's plan is its builder's choice: only a build by hand owes it
    (`owes_plan_by`, read by `run_records.plan_owed()`, by `built_by()`). `run_records.py`'s
    `STAGE_LIFECYCLE` declares the stages in order, what moves a change between them and each step's
    guard, and `STAGES`, `SPEC_REQUIRED_FROM` and `PLAN_REQUIRED_FROM` are read from it: with
    `TIER_ARTIFACTS`, they define what `vet` requires.''')])
    edit("docs/REFERENCE.md", [(
    '''  prompt line outside a fence, and at least one numbered requirement under `## Requirements`; its
      `plan.md` once its stage owes one (from `build`), and always at ship, written, but while the
      factory is still writing it.''',
    '''  prompt line outside a fence, and at least one numbered requirement under `## Requirements`; its
      `plan.md` once its stage owes one (from `build`), and always at ship, written, for a change built
      by hand. A factory build's plan is its builder's choice, owed by no stage: once a builder session
      is recorded (`runs/builder.sessions`), a missing or unfilled plan is no gap, and `status` and the
      board leave an unfilled one out.'''), (
    '''it sets `tier: 2` and `stage: plan` by editing those lines, scaffolds `spec.md` and `plan.md` from
    your templates where they are missing (a file there already is kept), and refuses on the base''',
    '''it sets `tier: 2` and `stage: plan` by editing those lines, scaffolds `spec.md` alone from your
    template where it is missing (a `spec.md` or `plan.md` there already is kept), and refuses on the base''')])
    edit("guide/process.md", [(
    '''without an accepted plan.** A Tier 2 change owes `plan.md` from `stage: build` on, and
    `sdlc.py vet` says so; for Tier 1 it's worth saving when the plan touches more than a couple of
    files.''',
    '''without an accepted plan.** A Tier 2 change built this way owes `plan.md` from `stage: build` on,
    and `sdlc.py vet` says so; for Tier 1 it's worth saving when the plan touches more than a couple of
    files. A change the factory builds is the exception: its plan is its builder's choice.''')])
    EOF
    sed -n 1164,1172p docs/REFERENCE.md | awk 'length > 100'
Exit: 0
Output:
    template where it is missing (a `spec.md` or `plan.md` there already is kept), and refuses on the base

### Call 125

Command:
    sed -n 115,124p plugins/factory/README.md; echo ----; grep -n "accepted by approving\|nobody reads it first\|plan.md" plugins/factory/README.md | head -20; echo ----; sed -n 846,858p plugins/factory/README.md; echo ---; sed -n 40,50p plugins/factory/skills/build/SKILL.md; echo ---; sed -n 115,126p skills/status/SKILL.md
Exit: 0
Output:
    Stages 2 to 4 of the change loop, run by the factory's agents. One approval starts a change; after
    that it runs without the person until it reaches a decision of theirs, runs out of rounds, or hits a
    problem. The builder's `plan.md` is accepted by approving this run: nobody reads it first.

    **This session is the supervisor.** It is the person's own session, usually a long-running one in
    the main checkout, and each `/sdlc-factory:build NNN` adds one change to it. It never builds,
    reviews or edits code: every agent runs as a session of its own in the change's worktree, started
    ---
    theme, a line says so and names `/sdlc:idea --themes`, which proposes them all behind one approval:
    mention it when `(no theme)` is most of the list. The lines below say which milestone has
    nothing left in its groups, and which `After:` lines can never be met (`⚠`).

    **The `~` markers in the artifact column are load-bearing.** `sdlc.py new --tier 2` scaffolds
    `spec.md` and `plan.md` from the plugin's templates, so a change whose spec and plan are still
    empty forms would otherwise be indistinguishable from a written one. `status` marks each unwritten
    artifact — `intent plan~ spec~`. Treat a `~` artifact as absent. `vet --strict` stays quiet about
    these at `stage: plan` deliberately (a tool whose own `new` produced something that instantly failed
    its own check would teach you to ignore the check), so `status` is the only place they surface —
    don't re-derive them by grepping for template placeholders, which invites a second threshold that
    disagrees with the tool's.

### Call 126

Command:
    sed -n 398,408p plugins/factory/README.md; grep -n 'Tier 2' skills/status/SKILL.md | head
Exit: 0
Output:
      entries. It files nothing: `/sdlc:bug <report>` files the ones you pick. To run it regularly,
      put `/sdlc-factory:review` on a `/schedule` routine: it still stops at its approval.

    The agents never commit, push or merge, and the run stops if `HEAD` moves; only the landing
    commits, through `sdlc`'s own ship, and pushes, through its close. **Under the factory,
    the builder's `plan.md` is accepted by your approval of the run**, not read by you in plan mode
    first. That is the trade this layer makes; the reviewers check the build against the plan and the
    spec.

    ## Rounds that converge

    155:| Stage | Tier 1 next action | Tier 2 next action |
    182:- **Unresolved open questions on a Tier 2 at `stage: plan`** — that is exactly what `/sdlc:spec` is
    185:- **Stub artifacts** — a Tier 2 whose `spec.md` or `plan.md` carries a `~`. Say "scaffolded, not

### Call 127

Command:
    sed -n 150,165p skills/status/SKILL.md; sed -n 183,190p skills/status/SKILL.md
Exit: 0
Output:
    | Stage | Tier 1 next action | Tier 2 next action |
    |---|---|---|
    | `plan` | Build it — plan mode, then implement | `/sdlc:spec NNN` — resolve the open questions first (even if a stub `spec.md` already exists) |
    | `design` | *(shouldn't occur — Tier 1 skips design)* | Plan mode against `spec.md`, save as `plan.md`, set `stage: build` |
    | `build` | Implement, then `/sdlc:ship NNN` | Implement, then `/sdlc:ship NNN` |
    | `test` | `/sdlc:ship NNN` | `/sdlc:ship NNN` |
    | `ship` | `/sdlc:ship NNN` | `/sdlc:ship NNN` |
    | `shipped` / `dropped` | Nothing — it's closed | Nothing — it's closed |

    **Required artifacts by tier** — a change missing one of these is stalled, whatever its stage says:

      for, so it strengthens the recommendation. On a Tier 1 they're informational; Tier 1 ships with
      them open.
    - **Stub artifacts** — a Tier 2 whose `spec.md` or `plan.md` carries a `~`. Say "scaffolded, not
      written", never "has a spec".

    ## Step 3 — Report

    Compact. The status output has already been printed to the human; do not re-list every change line

### Call 128

Command:
    sed -n 165,175p skills/status/SKILL.md
Exit: 0
Output:
    | Tier | Needs | If something's missing |
    |---|---|---|
    | 0 | nothing — no folder at all | — |
    | 1 | `intent.md` (its **Approach** section stands in for spec and plan) | Fill in the Approach section |
    | 2 | `intent.md` + `spec.md` + `plan.md` | `/sdlc:spec NNN` for the spec; plan mode for the plan |

    `sdlc.py vet --strict` is the authority on mismatches. If it exits non-zero, its problems outrank
    everything in this table: they lead WHERE THINGS STAND, and fixing them is the first step.

    **Flags worth calling out**, each in its item's own words, in this order:

### Call 129

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for o, n in pairs:
            assert t.count(o) == 1, (path, o)
            t = t.replace(o, n)
        p.write_text(t)
    edit("plugins/factory/README.md", [
    ('''- **The artifacts.** The agents write the same `spec.md`, `plan.md` and code a person would, in
      the same folder, and `sdlc.py vet` vets them the same way.''',
    '''- **The artifacts.** The agents write the same `spec.md` and code a person would, in the same
      folder, and `sdlc.py vet` vets them the same way. A `plan.md` is the builder's choice: once a
      builder session is recorded, `vet`, ship and the landing owe none, and the reviewers and the
      approver read it when there is one.'''),
    ('''commits, through `sdlc`'s own ship, and pushes, through its close. **Under the factory,
    the builder's `plan.md` is accepted by your approval of the run**, not read by you in plan mode
    first. That is the trade this layer makes; the reviewers check the build against the plan and the
    spec.''',
    '''commits, through `sdlc`'s own ship, and pushes, through its close. **Under the factory, no plan
    is read by you in plan mode first**: the builder writes a `plan.md` only if it helps, and your
    approval of the run accepts it unseen. That is the trade this layer makes; the reviewers check the
    build against the spec, and against the plan when there is one.'''),
    ('''  plan` and scaffold `spec.md` and `plan.md` where they are missing, keeping a plan the builder
      wrote.''', '''  plan` and scaffold `spec.md` where it is missing, keeping a plan the builder wrote and
      scaffolding none.'''),
    ('''  does, before anything builds on it. The builder that raised it is then resumed for round P,
      rewrites `plan.md` against the approved spec, and builds to it.''',
    '''  does, before anything builds on it. The builder that raised it is then resumed for round P and
      builds to the approved spec.'''),
    ('''| `builder` | writes `plan.md` and the code, test first, in slices; reworks | yes |''',
    '''| `builder` | writes the code, test first, in slices, and a `plan.md` if it helps; reworks | yes |'''),
    ])
    edit("plugins/factory/skills/build/SKILL.md", [(
    '''problem. The builder's `plan.md` is accepted by approving this run: nobody reads it first.''',
    '''problem. A `plan.md` is the builder's choice, and approving this run accepts it unseen.''')])
    edit("skills/status/SKILL.md", [(
    '''| 2 | `intent.md` + `spec.md` + `plan.md` | `/sdlc:spec NNN` for the spec; plan mode for the plan |''',
    '''| 2 | `intent.md` + `spec.md` + `plan.md`, but a factory build owes no plan (its builder's choice) | `/sdlc:spec NNN` for the spec; plan mode for the plan |''')])
    EOF
    grep -n 'Overlaps\|^- \*\*`plan.md`\|stage: build`\*\*\|`Tier 2`\*\*' docs/FEATURES.md | head
Exit: 0
Output:
    14:``Overlaps: `<kind>:<name>` (<state>)``, comma-separated, the kind `cli`, `flag`, `tool`,
    82:- **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (unevaluated). Specified: `guide/process.md`. Depends on: `change`.
    83:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated). Specified: `plugins/factory/README.md`. Depends on: `chan
    98:- **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `findings.md`, and commits the change with its folder. Overlaps: `command:code-review` (unevaluated), `command:ship` (unevaluated), `command:steward` (unevaluated)
    99:- **`/sdlc:close`**: lands a shipped change on the base branch, mirrors it to the tracker, removes its folder in a `Close` commit with its measured trailers, and cleans up. Overlaps: `command:ship` (unevaluated), `command:steward` (uneva
    119:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers chec
    121:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the base branch, `.claude/worktrees/spik
    123:- **`/sdlc-factory:land`**: lands a batch of ready changes as one train: each shipped and closed in order, the gate run at the tip. Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `plugins/factory/ski
    124:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's s
    133:- **`stage: build`**: the code is being written, to `plan.md` for a Tier 2. Specified: `guide/process.md`. Depends on: `plan.md`.

### Call 130

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md"); t = p.read_text()
    pairs = [
    ("- **`stage: build`**: the code is being written, to `plan.md` for a Tier 2. Specified:",
     "- **`stage: build`**: the code is being written, to `plan.md` for a Tier 2 built by hand. Specified:"),
    ("- **`Tier 2`**: substantial: `intent.md`, `spec.md` and `plan.md`, for anything",
     "- **`Tier 2`**: substantial: `intent.md`, `spec.md` and `plan.md` (a factory build's plan its builder's choice), for anything"),
    ("- **`plan.md`**: a Tier 2's files, work order, tests and rollback, written after reading the code. Specified:",
     "- **`plan.md`**: a Tier 2's files, work order, tests and rollback, written after reading the code: owed by a build by hand, the builder's choice under the factory. Specified:"),
    ]
    for o, n in pairs:
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    EOF
    git diff --stat
Exit: 0
Output:
     tests/prompts/build-restart-reconsider-words.txt |   2 +-
     tests/prompts/build-restart-reconsider.txt       |   2 +-
     tests/prompts/build-restart-words.txt            |   2 +-
     tests/prompts/build-restart.txt                  |   2 +-
     tests/prompts/build-skip.txt                     |   2 +-
     tests/prompts/build-upgraded.txt                 |   2 +-
     tests/prompts/build.txt                          |   2 +-
     tests/test_archive.py                            |  27 +++-
     tests/test_board.py                              |  18 +++
     tests/test_factory_decisions.py                  |   9 +-
     tests/test_factory_depth.py                      |   2 +-
     tests/test_land.py                               |  34 +++++
     tests/test_metrics.py                            |  15 +++
     tests/test_modules.py                            |   4 +-
     tests/test_output_checks.py                      | 123 +++++++++++++++---
     tests/test_prompts.py                            |   6 +-
     tests/test_run_records.py                        |  17 +++
     tests/test_sdlc.py                               | 152 ++++++-----------------
     tests/test_stage_lifecycle.py                    |   3 +-
     42 files changed, 448 insertions(+), 333 deletions(-)

### Call 131

Command:
    git diff -U0 -- AGENTS.md docs guide plugins/factory/README.md plugins/factory/skills skills | grep '^+[^+]' | awk 'length > 101' | grep -v FEATURES; git grep -n -i -e 'spec and plan scaffolded' -e 'scaffolds `spec.md` and `plan.md`' -e 'rewrites `\?plan' -e 'first_build' -e 'upgraded_build' -e 'while the factory is still writing' -e 'plan.md first' -- ':!tests/prompts' ':!.sdlc/work' | head -20
Exit: 0
Output:
    +- **`stage: build`**: the code is being written, to `plan.md` for a Tier 2 built by hand. Specified: `guide/process.md`. Depends on: `plan.md`.
    +- **`Tier 2`**: substantial: `intent.md`, `spec.md` and `plan.md` (a factory build's plan its builder's choice), for anything a live consumer or an invariant is near. Specified: `guide/process.md`. Depends on: `intent.md`, `spec.md`, `plan
    +- **`plan.md`**: a Tier 2's files, work order, tests and rollback, written after reading the code: owed by a build by hand, the builder's choice under the factory. Specified: `templates/plan.md`. Depends on: `spec.md`.
    +files. A change the factory builds is the exception: its plan is its builder's choice. When the build departs from the plan, update `plan.md` in the same commit: a plan that no
    +  scaffolding none. `verdicts` then names `spec`: the spec-writer drafts it, told the upgrade and that the
    +| 2 | `intent.md` + `spec.md` + `plan.md`, but a factory build owes no plan (its builder's choice) | `/sdlc:spec NNN` for the spec; plan mode for the plan |
    tests/test_board.py:1107:def test_a_first_build_runs_from_its_builder_session(repo) -> None:
    tests/test_factory_decisions.py:1897:def test_the_upgraded_build_resumes_the_builder_into_round_p(tmp_path, capsys, claude) -> None:
    tests/test_factory_depth.py:1256:def test_the_first_build_prompt_names_what_may_be_skipped(tmp_path, capsys, monkeypatch):
    tests/test_metrics.py:626:        user(0, "Build it: plan.md first (Tier 2), then the code, test first."),
    tests/test_modules.py:2150:    "factory_first_build", "factory_upgraded_build", "factory_newest_round", "factory_reasons",

### Call 132

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    def rewrap(path, start, indent=""):
        p = Path(path); lines = p.read_text().split("\n")
        i = next(k for k, l in enumerate(lines) if l.startswith(start))
        j = i + 1
        while j < len(lines) and lines[j].strip() and not lines[j].lstrip().startswith("- **") and (not indent or lines[j].startswith(indent)):
            j += 1
        first = lines[i]
        lead = first[: len(first) - len(first.lstrip())]
        para = " ".join(l.strip() for l in lines[i:j])
        new = textwrap.wrap(para, 100, initial_indent=lead, subsequent_indent=indent,
                            break_long_words=False, break_on_hyphens=False)
        lines[i:j] = new
        p.write_text("\n".join(lines))
    rewrap("guide/process.md", "No skill; plan mode already *is* this stage")
    rewrap("plugins/factory/README.md", "- **A Tier 1 that needs a spec is upgraded, once.**", indent="  ")
    EOF
    git diff -- guide/process.md plugins/factory/README.md | sed -n 1,200p | grep -A40 'Stage 3\|upgraded, once' | head -60
Exit: 0
Output:
    index 29d16b03..3446e33e 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -116,8 +116,10 @@ What stays deterministic, and the person's, is manual mode's:

     - **The stages.** `factory.py` refuses a step the change's tier and `stage:` don't allow, and
       moves `stage:` only as far as `test`: `shipped` is `sdlc.py ship`'s alone.
    -- **The artifacts.** The agents write the same `spec.md`, `plan.md` and code a person would, in
    -  the same folder, and `sdlc.py vet` vets them the same way.
    +- **The artifacts.** The agents write the same `spec.md` and code a person would, in the same
    +  folder, and `sdlc.py vet` vets them the same way. A `plan.md` is the builder's choice: once a
    +  builder session is recorded, `vet`, ship and the landing owe none, and the reviewers and the
    +  approver read it when there is one.
     - **The depth of review.** It comes from the diff against the base branch's `[review] sensitive`,
       read by the script, never judged by an agent, so a change can't lighten its own review.
     - **The approvals.** The supervisor starts nothing before its one WAIT (the spec and the run; a
    @@ -399,10 +401,10 @@ itself, so neither ever dirties a checkout.
       put `/sdlc-factory:review` on a `/schedule` routine: it still stops at its approval.

     The agents never commit, push or merge, and the run stops if `HEAD` moves; only the landing

### Call 133

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("guide/process.md"); t = p.read_text()
    old = t[t.index("No skill; plan mode already *is* this stage"): t.index("misleads the review that reads it.\n") + len("misleads the review that reads it.\n")]
    new = """No skill; plan mode already *is* this stage, and a skill would only compete with it. Start a
    session in plan mode, point it at `spec.md` (or the intent's Approach), interrogate the plan,
    approve it, save it as `plan.md`, advance `stage: build`, and implement. **Nothing is implemented
    without an accepted plan.** A Tier 2 change built this way owes `plan.md` from `stage: build` on,
    and `sdlc.py vet` says so; for Tier 1 it's worth saving when the plan touches more than a couple of
    files. A change the factory builds is the exception: its plan is its builder's choice. When the
    build departs from the plan, update `plan.md` in the same commit: a plan that no longer says what
    was built misleads the review that reads it.
    """
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    git diff -- guide/process.md; grep -n 'def \|flat\|split()' tests/test_playbook.py | head -12
Exit: 0
Output:
     approve it, save it as `plan.md`, advance `stage: build`, and implement. **Nothing is implemented
    -without an accepted plan.** A Tier 2 change owes `plan.md` from `stage: build` on, and
    -`sdlc.py vet` says so; for Tier 1 it's worth saving when the plan touches more than a couple of
    -files. When the build departs from the plan, update `plan.md` in the same commit: a plan that no
    -longer says what was built misleads the review that reads it.
    +without an accepted plan.** A Tier 2 change built this way owes `plan.md` from `stage: build` on,
    +and `sdlc.py vet` says so; for Tier 1 it's worth saving when the plan touches more than a couple of
    +files. A change the factory builds is the exception: its plan is its builder's choice. When the
    +build departs from the plan, update `plan.md` in the same commit: a plan that no longer says what
    +was built misleads the review that reads it.

     **The policy doc is the standing context**: under a page, checked into git. When Claude makes the same
     mistake twice, the correction goes into it; `/sdlc:ship`'s context pass is where that is weighed.
    205:def _doc() -> str:
    213:def test_the_doc_captures_the_prescription(play: str, prescription: str, phrases: list[str]):
    219:def test_every_play_is_accounted_for() -> None:
    225:def test_every_scope_out_says_why() -> None:
    229:def test_the_doc_names_its_source_and_all_six_stages() -> None:
    237:def test_the_doc_describes_three_loops() -> None:
    257:def test_a_dropped_prescription_fails(tmp_path: Path, monkeypatch) -> None:

### Call 134

Command:
    sed -n 205,212p tests/test_playbook.py; git diff -- plugins/factory/README.md | grep -A14 'upgraded, once'
Exit: 0
Output:
    def _doc() -> str:
        """The doc with its line breaks folded, so a phrase can wrap without failing the match."""
        return re.sub(r"\s+", " ", DOC.read_text(encoding="utf-8"))


    @pytest.mark.parametrize(
        "play, prescription, phrases", PRESCRIPTIONS, ids=[p[1][:60] for p in PRESCRIPTIONS]
    )

### Call 135

Command:
    grep -n 'upgraded, once' -A14 plugins/factory/README.md
Exit: 0
Output:
    849:- **A Tier 1 that needs a spec is upgraded, once.** When the builder finds a Tier 1 change bigger
    850-  than its Approach, it raises a blocking decision offering `upgrade to Tier 2`. If your answer
    851-  starts with those words, `verdicts` names `upgrade`, and `factory.py upgrade` writes
    852-  `build/round-<P>.upgraded.md` and has `sdlc`'s own `sdlc.py upgrade` set `tier: 2` and `stage:
    853-  plan` and scaffold `spec.md` where it is missing, keeping a plan the builder wrote and scaffolding
    854-  none. `verdicts` then names `spec`: the spec-writer drafts it, told the upgrade and that the build
    855-  so far is in the worktree, and the run asks you to approve it as its WAIT's question does, before
    856-  anything builds on it. The builder that raised it is then resumed for round P and builds to the
    857-  approved spec. Round P is gated, reviewed against the spec and decided like any, its round limit
    858-  counted from P. Nothing is moved by hand. A change is upgraded once and never back, and `fresh`
    859-  holds an upgraded run where it is.
    860-- **Shown, not said.** Every builder report and resolver report ends with `## Evidence`: each
    861-  command its claims rest on, cited as `$ <command>`. The agent never copies an exit or output:
    862-  after each run, `agent` writes every shell call the session ran, from its own stream, into the
    863-  reply's evidence record (`build/round-<N>.evidence.md` and its kin), credentials redacted and

### Call 136

Command:
    uv run --quiet --script scripts/sdlc.py record 2>&1 | tail -3; uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -5; git status --short .sdlc
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 2.2.0, 3 doc(s))
            ]
          }
        }
      }
    }
     M .sdlc/setup.json
    ?? .sdlc/work/597-plan-is-the-builders-choice/

### Call 137

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print({k:(v if not isinstance(v,(dict,list)) else len(v)) for k,v in d.items()})"; git diff .sdlc/setup.json | head -20
Exit: 0
Output:
    {'base': 'manifest', 'version': 2, 'breaking': 0, 'refresh': 0, 'report': 0, 'docs': 3}
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 8bc113ac..a24b6d1e 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -67,7 +67,7 @@
         "process": {
           "path": ".sdlc/SDLC.md",
           "layout": "answers",
    -      "guide": "sha256:ff32fb8356905236"
    +      "guide": "sha256:3f6de04372c65b58"
         },
         "review": {
           "path": ".sdlc/REVIEW.md",

### Call 138

Command:
    uv run --quiet --script scripts/sdlc.py accept 597 2>&1 | tail -15
Exit: 0
Output:
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "13d6dfd69116efbac1efba8ac14c39789e885ecd",
      "problems": [],
      "warnings": []
    }

### Call 139

Command:
    uv run --quiet --script scripts/sdlc.py accept 597 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['passed']) for c in d['checks']]"
Exit: 0
Output:
    The plan's build-time exceptions are gone True
    The builder's plan is its choice True
    Agents read plan.md as optional True
    The docs say the plan is the factory builder's choice True

### Call 140

Command:
    git show HEAD:plugins/factory/agents/builder.md | awk '/^## First:/{s=1;next} /^## /{s=0} s' | wc -w; awk '/^## First:/{s=1;next} /^## /{s=0} s' plugins/factory/agents/builder.md | wc -w; for f in AGENTS.md docs/REFERENCE.md guide/process.md; do git show HEAD:$f | tr -s '[:space:]' ' ' | grep -c "builder.s choice"; done
Exit: 1
Output:
         216
         169
    0
    0
    0

### Call 141

Command:
    git grep -n -e 'spec and plan scaffolded' -e 'restarts_cited' -e 'owes_plan' -- docs README.md plugins/factory/README.md AGENTS.md guide skills plugins/factory/skills scripts/*.py | grep -v '^scripts/metrics.py\|^scripts/run_records.py' | head -20
Exit: 0
Output:
    AGENTS.md:93:(`owes_plan_by`, read by `run_records.plan_owed()`, by `built_by()`). `run_records.py`'s
    docs/REFERENCE.md:3566:restarts=<n> restarts_cited=<n>`, read from the change's branch alone, so a change measured from
    docs/REFERENCE.md:3585:`D<n>` or an id the spec doesn't hold never counts); `restarts` and `restarts_cited` the restarts,
    scripts/retro.py:1761:    ("escalated", "escalations_cited"), ("restarted", "restarts_cited"),
    scripts/retro.py:1842:                1 for r in rows if failed(r, "untestable", "escalations_cited", "restarts_cited")
    scripts/sdlc.py:188:PLAN_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_plan"]

### Call 142

Command:
    sed -n 3560,3595p docs/REFERENCE.md
Exit: 0
Output:
    against that blob (0 when it is the same blob); a blob `git gc` has since pruned leaves the drift
    fields out.
    `revisions` is the person's `(person, revise)` lines before the draft's yes. `drift` is the lines
    added and removed between the approved `runs/spec-draft.md` (a hand spec's `spec_hash:` blob) and
    the landed `spec.md`, and
    `drift_reqs` the requirements added, removed or reworded, named in `drift_ids`. `untestable` is the
    distinct requirements the builder reports marked `UNTESTABLE`; `escalations` the run's
    `DECISION: ESCALATE`s, current and archived, and `escalations_cited` those whose reasons or
    *Reconsider the approach* section name one of the spec's requirement ids as a whole word (a ledger
    `D<n>` or an id the spec doesn't hold never counts); `restarts` and `restarts_cited` the restarts,
    and those whose archived decision cited one. A field that can't be known is left out, never 0.
    Numbers, model words and `R<n>` ids only. When building it fails, the line is left out and
    `Sdlc-Coverage` gains ` spec=failed`; the close still lands.

    The machine the change ran on goes on a line of its own, on every `Close` commit of a change that
    isn't dropped, built by the factory or by hand, last of the lines measuring writes: `Sdlc-Machine:
    cores=<n> mem_gb=<n> arch=<word> class=<8 hex>`. `cores` is the machine's logical cores, `mem_gb`
    its whole GiB of physical memory and `arch` one word (`arm64`, `x86_64`); `class` is the first 8
    hex digits of the SHA-256 of the cores, the memory rounded to the nearest power of two and the
    arch, so two readings of one machine agree and the class says no more than the line does. It

### Call 143

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    pairs = [
    ('''drift_reqs=<n> drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n>
    restarts=<n> restarts_cited=<n>`, read from the change's branch alone,''',
    '''drift_reqs=<n> drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n>
    restarts=<n> restarts_cited=<n> plan=<0|1>`, read from the change's branch alone,'''),
    ('''and those whose archived decision cited one. A field that can't be known is left out, never 0.''',
    '''and those whose archived decision cited one. `plan` is 1 when the branch's `plan.md` is written
    (not the template) and 0 otherwise, so a factory build that landed without one shows; a line
    closed before it was recorded has none, which reads as unrecorded. A field that can't be known
    is left out, never 0.'''),
    ]
    for o, n in pairs:
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    EOF
    git grep -n 'Sdlc-Spec' -- docs/FEATURES.md docs/PROCESS.md plugins/factory/README.md | head -5
Exit: 0
Output:
    docs/FEATURES.md:218:- **`Sdlc-Spec`**: where a Tier 2 spec failed: its requirement count, the spec-writer's model, revisions before the yes, drift after it, and the untestable requirements, escalations and restarts that cite one. Specified

### Call 144

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md"); t = p.read_text()
    o = "and the untestable requirements, escalations and restarts that cite one. Specified: `scripts/metrics.py`."
    n = "the untestable requirements, escalations and restarts that cite one, and whether a written `plan.md` landed. Specified: `scripts/metrics.py`."
    assert t.count(o) == 1
    t = t.replace(o, n)
    p.write_text(t)
    EOF
    grep -n 'Sdlc-Spec' docs/FEATURES.md
Exit: 0
Output:
    218:- **`Sdlc-Spec`**: where a Tier 2 spec failed: its requirement count, the spec-writer's model, revisions before the yes, drift after it, the untestable requirements, escalations and restarts that cite one, and whether a written `plan.md

### Call 145

Command:
    grep -n "What sdlc reads and writes" plugins/factory/README.md; grep -n 'builder.sessions' plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Output:
    1972:### What sdlc reads and writes of the factory's
    plugins/factory/README.md:1262:agent's session and under autopilot) records it, and only that run's new builder sessions start on
    plugins/factory/README.md:1380:                                by factory.py fable alone, vouched; its new builder sessions run
    docs/REFERENCE.md:993:  is recorded (`runs/builder.sessions`), a missing or unfilled plan is no gap, and `status` and the

### Call 146

Command:
    sed -n 1972,2030p plugins/factory/README.md
Exit: 0
Output:
      (`deploys_of()`, 463), and for `status`'s Train section, each change's state in it
      (`run_records.train_members()`), a live one's step read from its `runs/land-step.md`
      (`train_of()`, 524); and the train log in the git common dir (`TRAIN_LOG`), for close's split
      of `ready_wait` by cause (`_ready_split()`, 308).
    - **The supervisor ledger in the git common dir** (`SUPERVISOR_LEDGER`), for `status`'s and the
      board's *Your instructions* (`instructions()`, 434).
    - **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
      `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
      `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`).
    - **A seed group's private folder**, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards
      (`seed_drafts()`).
    - **The design notes**, at `run_records.py`'s two paths. The ones kept when a seed is filed,
      `.sdlc/reports/notes/<id>.md` in the main checkout, are core's: the factory's `seed` reads them
      and its `open-seed` removes them. With the register on GitHub issues they are a comment on the
      seed's issue instead, which `seed` reads through `sdlc.py entries --notes` and nothing removes.
      A change's, `.sdlc/reports/notes.md` in its worktree, are written by `open-seed` or by core's
      `take-notes`, read by the spec-writer, and put back by core's `drop` for each seed the register
      still holds (on GitHub issues, its issue still holds them, so none is put back). The factory's
      `spike --end` appends its section to the filed ones, never rewriting what is there.
    - **A change's spike rows**, `runs/spike.jsonl` on its branch, which close reads through

### Call 147

Command:
    sed -n 1983,1992p plugins/factory/README.md
Exit: 0
Output:
    - **The files a run leaves in a change's folder**, among them `runs/ready-waits.jsonl`'s
      `precheck` rows and its handback row, which close reads from the branch for `wait_handed`
      (`run_records.handbacks()`, 518), `runs/builder.sessions`, whose presence makes a Tier 2's
      `plan.md` its builder's choice (`run_records.built_by()`, 597), and, for the hand gate, the base
      branch's
      `[machine] slots` (never `gate_jobs`, which is no longer read: `[machine] slots` replaces it) and
      the machine slots' lock files (`_machine_at()`, `_hand_slot()`).
    - **The base branch's `factory.toml`**, for setup's drift of the keys the factory is dropping or
      has dropped (`FACTORY_KEYS`, `_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of
      `key_line()`, pinned).

### Call 148

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
         |
    3789 |     `updated:` edited in place by `stamp_shipped`'s rule, every other byte of `intent.md` kept,
    3790 |     and `spec.md` scaffolded from the template `new` uses, only where missing: a `spec.md` or a
    3791 |     `plan.md` there already is `kept`, never written over, and no `plan.md` is scaffolded. Refused, writing nothing, on the base
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3792 |     branch, for an id this checkout's branch doesn't name, a change already at Tier 2, or one at
    3793 |     any stage but `plan` or `build`. The factory runs it, through `factory.py upgrade`, once the
         |

    E501 Line too long (102 > 100)
       --> tests/test_land.py:738:101
        |
    737 | @needs_uv
    738 | @pytest.mark.parametrize("plan", [None, "---\nid: 001\nkind: plan\n---\n\n## Work order\n\n1. Do.\n"])
        |                                                                                                     ^^
    739 | def test_a_factory_tier_2_lands_with_no_plan_or_with_the_one_it_wrote(
    740 |     tmp_path, capsys, plan
        |

    Found 2 errors.

### Call 149

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); t = p.read_text()
    o = '''    and `spec.md` scaffolded from the template `new` uses, only where missing: a `spec.md` or a
        `plan.md` there already is `kept`, never written over, and no `plan.md` is scaffolded. Refused, writing nothing, on the base
        branch, for an id this checkout's branch doesn't name, a change already at Tier 2, or one at
        any stage but `plan` or `build`.'''
    n = '''    and `spec.md` scaffolded from the template `new` uses, only where missing: a `spec.md` or a
        `plan.md` there already is `kept`, never written over, and no `plan.md` is scaffolded (597).
        Refused, writing nothing, on the base branch, for an id this checkout's branch doesn't name,
        a change already at Tier 2, or one at any stage but `plan` or `build`.'''
    assert t.count(o) == 1; t = t.replace(o, n); p.write_text(t)
    p = Path("tests/test_land.py"); t = p.read_text()
    o = '''SPEC_597 = (
        "---\\nid: 001\\nkind: spec\\n---\\n\\n# 001 — Planless · spec\\n\\n## Requirements\\n\\n"
        "R1. The README's first line says so, and `test_readme` fails without it.\\n"
    )


    @needs_uv
    @pytest.mark.parametrize("plan", [None, "---\\nid: 001\\nkind: plan\\n---\\n\\n## Work order\\n\\n1. Do.\\n"])'''
    n = '''SPEC_597 = (
        "---\\nid: 001\\nkind: spec\\n---\\n\\n# 001 — Planless · spec\\n\\n## Requirements\\n\\n"
        "R1. The README's first line says so, and `test_readme` fails without it.\\n"
    )
    PLAN_597 = "---\\nid: 001\\nkind: plan\\n---\\n\\n## Work order\\n\\n1. Do.\\n"


    @needs_uv
    @pytest.mark.parametrize("plan", [None, PLAN_597])'''
    assert t.count(o) == 1, "land"; t = t.replace(o, n); p.write_text(t)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (134 > 100)
        --> scripts/sdlc.py:3793:101
         |
    3791 | … over, and no `plan.md` is scaffolded (597).
    3792 | …r an id this checkout's branch doesn't name,
    3793 | …but `plan` or `build`. The factory runs it, through `factory.py upgrade`, once the
         |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3794 | …it is one-way, and there is no downgrade."""
    3795 | …
         |

    Found 1 error.

### Call 150

Command:
    sed -n 3786,3795p scripts/sdlc.py
Exit: 0
Output:
    def cmd_upgrade(root: Path, ident: str) -> int:
        """Upgrade a Tier 1 change to Tier 2 in its own checkout: `tier: 2`, `stage: plan` and
        `updated:` edited in place by `stamp_shipped`'s rule, every other byte of `intent.md` kept,
        and `spec.md` scaffolded from the template `new` uses, only where missing: a `spec.md` or a
        `plan.md` there already is `kept`, never written over, and no `plan.md` is scaffolded (597).
        Refused, writing nothing, on the base branch, for an id this checkout's branch doesn't name,
        a change already at Tier 2, or one at any stage but `plan` or `build`. The factory runs it, through `factory.py upgrade`, once the
        person's answer to a blocking decision says so; it is one-way, and there is no downgrade."""
        home = main_root(root)

### Call 151

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    498 files already formatted

### Call 152

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/597-plan-is-the-builders-choice/plan.md"); t = p.read_text()
    pairs = [
    ('''  `unfilled_text()` factored out of `is_unfilled()`; `shown_artifacts()` (new) leaves out a
      template plan a build doesn't owe, used by `analyze()`; `UPGRADE_SCAFFOLDS = ("spec.md",)`, with
      `cmd_upgrade()` still reporting a `plan.md` already there as `kept`.''',
    '''  `unfilled_text()` factored out of `is_unfilled()`; `shown_artifacts()` (new) leaves out a
      template plan a build doesn't owe, used by `analyze()`; `UPGRADE_SCAFFOLDS = ("spec.md",)`, with
      `cmd_upgrade()` still reporting a `plan.md` already there as `kept`, and its help line.'''),
    ('''- `plugins/factory/prompts/build.md`, `plugins/factory/scripts/factory.py` (two upgrade messages),
      `tests/prompts/*.txt` re-recorded.''',
    '''- `plugins/factory/prompts/build.md`, `plugins/factory/scripts/factory.py` (two upgrade messages
      and `cmd_upgrade()`'s docstring), `tests/prompts/*.txt` re-recorded.'''),
    ('''- Docs: `AGENTS.md`, `docs/REFERENCE.md`, `guide/process.md` (then `sdlc.py record`),
      `plugins/factory/README.md`, `plugins/factory/skills/build/SKILL.md`, `skills/status/SKILL.md`,
      `docs/FEATURES.md`.''',
    '''- Docs: `AGENTS.md`, `docs/REFERENCE.md` (with `Sdlc-Spec`'s `plan=`), `guide/process.md` (then
      `sdlc.py record`), `plugins/factory/README.md` (with *What sdlc reads and writes of the
      factory's*), `plugins/factory/skills/build/SKILL.md`, `skills/status/SKILL.md`,
      `docs/FEATURES.md` (with `Sdlc-Spec`'s line).'''),
    ('''- Tests: `tests/test_run_records.py` or its existing home, `tests/test_output_checks.py`,
      `tests/test_stage_lifecycle.py`, `tests/test_sdlc.py` (the live-build cases removed, the upgrade
      and status tests), `tests/test_modules.py`, `tests/test_board.py`, `tests/test_land.py`,
      `tests/test_metrics.py`, `tests/test_archive.py`.''',
    '''- Tests: `tests/test_run_records.py`, `tests/test_output_checks.py`,
      `tests/test_stage_lifecycle.py` (`plan_owed()` among the stage readers), `tests/lifecycles.py`
      (`owes_plan_by` a key that is no guard), `tests/test_sdlc.py` (the live-build cases removed, the
      upgrade and status tests), `tests/test_modules.py`, `tests/test_board.py`, `tests/test_land.py`,
      `tests/test_metrics.py`, `tests/test_archive.py` (close's lines gain `plan=1`),
      `tests/test_prompts.py`, `tests/test_factory_depth.py`, `tests/test_factory_decisions.py`.'''),
    ]
    for o, n in pairs:
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 153

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 597 2>&1 | tail -30
Exit: 0
Output:
    remote-gate-time 5.525 tests/test_patch_lifecycle.py
    remote-gate-time 29.672 tests/test_proposal_lifecycle.py
    remote-gate-time 3.138 tests/test_push.py
    remote-gate-time 1.162 tests/test_readiness.py
    remote-gate-time 0.878 tests/test_records_ledger.py
    remote-gate-time 3.591 tests/test_register_edits.py
    remote-gate-time 4.351 tests/test_registry.py
    remote-gate-time 15.431 tests/test_release_lifecycle.py
    remote-gate-time 3.922 tests/test_release_units.py
    remote-gate-time 8.440 tests/test_resolve.py
    remote-gate-time 104.517 tests/test_retro.py
    remote-gate-time 20.645 tests/test_sdlc.py
    remote-gate-time 0.867 tests/test_ship_ledger.py
    remote-gate-time 24.635 tests/test_stage_lifecycle.py
    remote-gate-time 5.592 tests/test_supervisor.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_skills.py::test_the_factory_s_agents_read_a_review_doc_as_additions_to_the_guide - AssertionError: reviewer-code
    FAILED tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history - AssertionError: assert [{'name': '00... 'hand', ...}] == [{'name': '00... 'hand', ...}]
    Remote gate red (red at gate (1): pytest, gate (4): pytest): run 51946337974

### Call 154

Command:
    grep -n 'def test_the_factory_s_agents_read_a_review_doc_as_additions_to_the_guide' -A22 tests/test_skills.py; grep -n 'def test_spec_view_reads_a_hand_specs_drift_from_history' -A30 tests/test_retro.py | grep -n 'assert\|==' 
Exit: 0
Output:
    584-        assert "review guide" in text, agent
    585-
    586-
    587-def test_intent_asks_with_a_number_the_tool_just_gave() -> None:
    588-    """The draft for one change showed a number another session's worktree had already taken."""
    589-    text = (ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8")
    590-    step4 = text.split("## Step 4")[1].split("## Step 5")[0]
    591-    assert "sdlc.py next" in step4
    592-    assert "if still free when created" in step4
    593-
    594-
    595-def test_spec_and_a_tier_one_intent_start_plan_mode_after_their_wait() -> None:
    596-    """Typing "plan" after the yes was a stop in every change: the WAIT names plan mode, and the
    597-    step after it enters it. Entering approves nothing; plan mode's own exit is the plan's gate."""
    598-    for name in ("spec", "intent"):
    599-        skill = frontmatter.load(ROOT / "skills" / name / "SKILL.md")
    600-        assert "EnterPlanMode" in skill["allowed-tools"], name
    601-        wait, after = skill.content.split("WAIT", 1)[1].split("## Step 5", 1)
    22:4636-        if name == "004-built":
    26:4640-    assert rows == [

### Call 155

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/reviewer-code.md"); t = p.read_text()
    o = '''and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the
    work is uncommitted by design). Read the repo's policy doc for its invariants (`docs.policy` in
    `.sdlc/config.toml`, else `CLAUDE.md`, or `AGENTS.md` where that's the only one) and its review doc,
    if present, for the failure classes this repo adds to the passes below: those come first
    (`docs.review`, else `.sdlc/REVIEW.md`). A review doc that is a whole copy of the plugin's review
    guide holds its passes too; one that holds only the repo's answers holds just what it adds, the
    passes being these.'''
    n = '''and `plan.md` when there is one, then the diff: `git diff` and `git status` in the worktree (the
    work is uncommitted by design). Read the repo's policy doc for its invariants (`docs.policy` in
    `.sdlc/config.toml`, else `CLAUDE.md`, or `AGENTS.md` where that's the only one) and its review
    doc, if present, for the failure classes this repo adds to the passes below: those come first
    (`docs.review`, else `.sdlc/REVIEW.md`). A review doc that is a whole copy of the plugin's
    review guide holds its passes too; one that holds only the repo's answers holds just what it
    adds, the passes being these.'''
    assert t.count(o) == 1; t = t.replace(o, n); p.write_text(t)
    EOF
    sed -n 4600,4660p tests/test_retro.py
Exit: 0
Output:
            {"name": "001-drifted", "source": "history", "requirements": 2, "model": "hand",
             "drift": 2, "drift_reqs": 1, "drift_ids": "R1"},
            {"name": "002-same", "source": "history", "requirements": 2, "model": "hand",
             "drift": 0, "drift_reqs": 0},
            {"name": "003-unmarked", "source": "history", "requirements": 2, "model": "hand"},
            {"name": "004-built", "source": "history", "requirements": 2, "model": "hand",
             "drift": 2, "drift_reqs": 1, "drift_ids": "R1", "untestable": 0, "escalations": 0,
             "escalations_cited": 0, "restarts": 0, "restarts_cited": 0},
        ]  # fmt: skip


    def _spec_trailer(**fields) -> str:
        return "Sdlc-Spec: " + " ".join(f"{k}={v}" for k, v in fields.items())


    FAILED_EVERYWHERE = {
        "requirements": 12, "model": "model-a", "revisions": 0, "drift": 6, "drift_reqs": 1,
        "drift_ids": "R2", "untestable": 1, "escalations": 2, "escalations_cited": 1, "restarts": 1,
        "restarts_cited": 1,
    }  # fmt: skip

### Call 156

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py"); t = p.read_text()
    o = '''    `spec_hash:` keeps `requirements` and `model` alone; one the factory built (D1) gets its
        drift beside the run's own fields."""'''
    n = '''    `spec_hash:` keeps `requirements` and `model` alone; one the factory built (D1) gets its
        drift beside the run's own fields. Each landed with no `plan.md`, so `plan` is 0 (597 R13)."""'''
    assert t.count(o) == 1; t = t.replace(o, n)
    o = '''        {"name": "001-drifted", "source": "history", "requirements": 2, "model": "hand",
             "drift": 2, "drift_reqs": 1, "drift_ids": "R1"},
            {"name": "002-same", "source": "history", "requirements": 2, "model": "hand",
             "drift": 0, "drift_reqs": 0},
            {"name": "003-unmarked", "source": "history", "requirements": 2, "model": "hand"},
            {"name": "004-built", "source": "history", "requirements": 2, "model": "hand",
             "drift": 2, "drift_reqs": 1, "drift_ids": "R1", "untestable": 0, "escalations": 0,
             "escalations_cited": 0, "restarts": 0, "restarts_cited": 0},'''
    n = '''        {"name": "001-drifted", "source": "history", "requirements": 2, "model": "hand",
             "drift": 2, "drift_reqs": 1, "drift_ids": "R1", "plan": 0},
            {"name": "002-same", "source": "history", "requirements": 2, "model": "hand",
             "drift": 0, "drift_reqs": 0, "plan": 0},
            {"name": "003-unmarked", "source": "history", "requirements": 2, "model": "hand",
             "plan": 0},
            {"name": "004-built", "source": "history", "requirements": 2, "model": "hand",
             "drift": 2, "drift_reqs": 1, "drift_ids": "R1", "untestable": 0, "escalations": 0,
             "escalations_cited": 0, "restarts": 0, "restarts_cited": 0, "plan": 0},'''
    assert t.count(o) == 1; t = t.replace(o, n)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history tests/test_skills.py::test_the_factory_s_agents_read_a_review_doc_as_additions_to_the_guide 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 1.32s

### Call 157

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history 2>&1 | grep -E '^E  .*assert|passed|failed' | head -3
Exit: 0
Output:
    E       AssertionError: assert [{'name': '00... 'hand', ...}] == [{'name': '00... 'hand', ...}]
    1 failed in 1.46s

### Call 158

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/597-plan-is-the-builders-choice/plan.md"); t = p.read_text()
    o = "- R13: `test_the_spec_trailer_records_the_plan`, and a close test in `tests/test_archive.py`."
    n = ("- R13: `test_the_spec_trailer_records_the_plan`, a close test in `tests/test_archive.py`, and\n"
         "  `tests/test_retro.py`'s history reading, which now expects `plan: 0`.")
    assert t.count(o) == 1; t = t.replace(o, n); p.write_text(t)
    p = Path(".sdlc/work/597-plan-is-the-builders-choice/plan.md")
    t = p.read_text()
    o = "  `tests/test_prompts.py`, `tests/test_factory_depth.py`, `tests/test_factory_decisions.py`."
    n = ("  `tests/test_prompts.py`, `tests/test_factory_depth.py`, `tests/test_factory_decisions.py`,\n"
         "  `tests/test_retro.py` (the history path's `plan: 0`).")
    assert t.count(o) == 1; t = t.replace(o, n); p.write_text(t)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script scripts/sdlc.py accept 597 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'])"
Exit: 0
Output:
    All checks passed!
    499 files already formatted
    True
    [This command modified 1 file you've previously read: .sdlc/work/597-plan-is-the-builders-choice/plan.md. Call Read before editing.]

### Call 159

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 597 2>&1 | tail -6
Exit: 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 160

Command:
    uv run --quiet --script <home>/projects-partial 2>/dev/null; git status --short | head -50
Exit: 0
Output:
     M tests/prompts/build-restart-reconsider.txt
     M tests/prompts/build-restart-words.txt
     M tests/prompts/build-restart.txt
     M tests/prompts/build-skip.txt
     M tests/prompts/build-upgraded.txt
     M tests/prompts/build.txt
     M tests/test_archive.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_factory_depth.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_output_checks.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_run_records.py
     M tests/test_sdlc.py
     M tests/test_stage_lifecycle.py
    ?? .sdlc/work/597-plan-is-the-builders-choice/

### Call 161

Command:
    uv run --group dev pytest -q -n 4 tests/test_run_records.py tests/test_output_checks.py tests/test_sdlc.py tests/test_stage_lifecycle.py tests/test_board.py tests/test_metrics.py tests/test_prompts.py tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history tests/test_skills.py::test_the_factory_s_agents_read_a_review_doc_as_additions_to_the_guide tests/test_land.py::test_a_factory_tier_2_lands_with_no_plan_or_with_the_one_it_wrote tests/test_archive.py::test_close_writes_the_spec_line tests/test_archive.py::test_close_records_a_factory_tier_2_that_landed_with_no_plan tests/test_factory_decisions.py::test_upgrade_writes_the_record_then_the_tier tests/test_factory_decisions.py::test_the_upgraded_build_resumes_the_builder_into_round_p tests/test_factory_depth.py::test_the_build_question_carries_on_an_upgraded_run
Exit: 0
Output:
    ........................................................................ [ 22%]
    ..................................................................s...s. [ 26%]
    s.....sss..s.......sssssssss..s..ss.........ss.....s.........ss......... [ 30%]
    .....ss......sssssssss..s................sssss.ss..s......sss..s.....sss [ 35%]
    ..s....sss..s...sss..s..sss..s..ss...s..s............................... [ 39%]
    ........................................................................ [ 44%]
    ........................................................................ [ 48%]
    .sss.........ss..................................ss..................... [ 53%]
    ........................................................................ [ 57%]
    ........................................................................ [ 61%]
    ........................................................s.sssssssss..s.. [ 66%]
    .......................s................................................ [ 70%]
    ........................................................................ [ 75%]
    ........................................................................ [ 79%]
    ........................................................................ [ 84%]
    ........................................................................ [ 88%]
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    ...........................................                              [100%]
    1540 passed, 87 skipped in 76.86s (0:01:16)

### Call 162

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 163

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    499 files already formatted

### Call 164

Command:
    uv run --quiet --script scripts/sdlc.py accept 597
Exit: 0
Output:
        },
        {
          "name": "The docs say the plan is the factory builder's choice",
          "command": "has() { tr -s '[:space:]' ' ' < \"$1\" | grep -q \"$2\"; }\nhas AGENTS.md 'a factory build.s plan is its builder.s choice: only a build by hand owes it' &&\n! has docs/REFERENCE.md 'but while the factory is still writing i
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "13d6dfd69116efbac1efba8ac14c39789e885ecd",
      "problems": [],
      "warnings": []
    }

### Call 165

Command:
    ! git grep -n -e 'first_build' -e 'upgraded_build' -e 'while the factory is still writing' -e 'rewrites plan.md' -- scripts plugins docs guide skills AGENTS.md README.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 166

Command:
    ! git grep -n -e 'first_build' -e 'upgraded_build' -e 'while the factory is still writing' -e 'rewrites plan.md' -- scripts plugins docs guide skills AGENTS.md README.md
Exit: 0
Output:
    (Bash completed with no output)

