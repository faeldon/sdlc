# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ebf5479-04f6-4a12-87d9-d8f25caa200f
Task: build

### Call 1

Command:
    cd .sdlc/work/552-cut-supervisor-prose && ls -R . && cat intent.md spec.md; cat plan.md notes.md decisions.md entries.md 2>/dev/null; git status --short; git log --oneline -5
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
    c94c4dee Close 550-evidence-citations-by-what-ran
    26742d96 The evidence check matches a citation by what ran, not by how it is worded
    6ccce588 File 2026-12-24-17, 2026-12-24-18, 2026-12-24-19, 2026-12-24-20, 2026-12-24-21, 2026-12-24-22, 2026-12-24-23, 2026-12-24-24; Retire 2026-12-23-10, 2026-12-23-11
    ace80718 Retire 2026-12-24-16
    3749eacf Retire 2026-12-24-15

### Call 2

Command:
    ls plugins/factory plugins/factory/* | head -120; wc plugins/factory/skills/*/*.md plugins/factory/prompts/*.md; echo $SDLC_CPUS
Exit: 0
Output:
    (eval):1: no matches found: plugins/factory/*
    (eval):1: no matches found: plugins/factory/skills/*/*.md
    1

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose && wc -c plugins/factory/skills/build/*.md plugins/factory/prompts/*.md && cat plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
        1035 plugins/factory/prompts/decided.md
         442 plugins/factory/prompts/fix.md
         403 plugins/factory/prompts/land-arbitrate.md
        1218 plugins/factory/prompts/land-checks.md
         797 plugins/factory/prompts/land-review.md
        4098 plugins/factory/prompts/mend.md
       12509 plugins/factory/prompts/orienting.md
         692 plugins/factory/prompts/patch-review.md
        1188 plugins/factory/prompts/patch.md
         688 plugins/factory/prompts/reask.md
         671 plugins/factory/prompts/resolve.md
        1669 plugins/factory/prompts/review.md
         764 plugins/factory/prompts/rework.md
        3149 plugins/factory/prompts/spec.md
        1328 plugins/factory/prompts/train-resolve.md
      137859 total
    ---
    name: build
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose && cat plugins/factory/prompts/orienting.md
Exit: 0
Output:
    recorded is the instruct skill's (`/sdlc-factory:instruct`, `skills/instruct/SKILL.md`), which the
    supervisor follows in place when the person gives one in plain words. At each update the supervisor
    follows the how-to-check words to say where the instruction stands. They may name any command or
    file, outside the repo included. Nothing guards what it runs or reads: the repo's own scripts
    refuse what they should, every command still runs behind the session's permissions, and the
    person allows a write outside the repo.

    ### Claude Code's own features

    The supervisor reuses what Claude Code already has rather than building its own. `/goal` may hold
    a bounded stretch the person sets ("until 010 lands"), and a self-paced `/loop` may be a fallback
    heartbeat between events: both optional, both the person's to start, never the supervisor's.
    Claude Code's task list is not used: it is off on current models, and it isn't a record the next
    session can read. The update is plain markdown in the reply.

    ### After a summary

    A context summary cuts the skills' text, and this file's with it. After one, the factory's hook
    (`instruct --hook`) prints this file whole, then the open instructions, so no `Read` of it is
    needed; then read the state afresh, as *What to read* says, before saying where anything stands.

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose && grep -rnE "orienting|skills/build|BUILD_SKILL|\"build\"" tests/*.py | cut -c1-200 | head -150; ls evals 2>/dev/null; grep -rn "orienting" --include=*.md --include=*.py --include=*.json . | grep -v '^./tests\|^./.sdlc/work' | cut -c1-260
Exit: 0
Output:
    tests/test_factory_agent.py:2471:    target = folder / "build" / "round-1.md"
    tests/test_factory_agent.py:2472:    ev.write_evidence_record(root, folder, target, "s-b", "build", calls)
    tests/test_factory_agent.py:2494:    ev.write_evidence_record(root, folder, target, "s-b", "build", [])
    tests/test_factory_agent.py:2620:    root = _change(tmp_path / "x", stage="build")
    tests/test_evidence_record.py:36:    case = Case(tmp_path / "build", monkeypatch)
    tests/test_evidence_record.py:240:    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    tests/test_evidence_record.py:242:    record = folder / "build" / "round-1.evidence.md"
    tests/test_evidence_record.py:254:        root, folder, folder / "build" / "round-1.md", "s-2", "fix", calls
    close
    fixtures
    idea
    intent
    intent-product
    scaffold.sh
    setup
    ship
    ship-behaviour
    ship-open-finding
    spec
    (eval):1: no matches found: --include=*.md

### Call 6

Command:
    cd plugins/factory/skills/build; for f in answers hold park patch-round; do echo "=== $f"; cat $f.md; done
Exit: 0
Output:
    - `fix`: the builder, resumed on its red gate, `agent <NNN> --task patch-fix`; at most two fixes,
      and a third red gate stops the round.
    - `review`: each role in `missing`, the run's full depth, all together in the background,
      `agent <NNN> --task patch-review --role <role>`, each reading the round's diff alone. A review is
      due only on a `[review] sensitive` path or past `review_lines` lines added and removed (0:
      always). No arbiter runs: a `CHANGES` stops the round, and the next patch round is offered them
      as kept lines.
    - `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
    - `done` or `stop`: record its end, then report it (Step 4):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record
    ```

    `done` writes `build/patch-<k>.done.md`, saying whether it was reviewed, and its snapshot; `stop`
    writes `build/patch-<k>.stop.md` with its why. Neither starts an approver or touches
    `decision.md`, `spec.md` or the stage. Report `NNN-slug: patch round <k> done, ready to land` or
    the stop's why and `/sdlc-factory:build NNN` as the way on; a round no review read stays an
    `unreviewed` signal at the landing, and a change a train put back takes the round's paths into its
    landing commit when it lands again. Autopilot never opens or steps a patch round.

### Call 7

Command:
    cd plugins/factory/skills/build; for f in rerun seed words; do echo "=== $f"; cat $f.md; done
Exit: 0
Output:
    until we've read 430's design*, *land 430 alone first*, *refactor the deploy handling*), it is an
    instruction: a line of the supervisor ledger, in the git common dir, where it outlives this
    session's context. So is a word on a line already there: its rank, its name, how to check it, or
    that it is done.

    The instruct skill holds the rules for recording one, and nothing here repeats them. `Read`
    `${CLAUDE_PLUGIN_ROOT}/skills/instruct/SKILL.md` whole and follow it in place, from its Step 0,
    its question included: never send the person off to type the command, and never record a line, or
    a change to one, that they haven't seen as it will be recorded and said yes to. Where it has a hold
    or a direction recorded first, record it here, by this skill's own rules: `hold.md`, or *Words for a
    running change*, above.

    Read the open lines, ranked first, with:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    ```

    A `stale` line, written before ranks, names a `lands:` change that was dropped: ask the person
    whether to close it, as that skill asks.

### Call 8

Command:
    git grep -n "orienting" -- ':!.sdlc/work' ':!.sdlc/retros' | cut -c1-260; git grep -nE "skills/build|BUILD_SKILL|factory-build|FACTORY_BUDGETS|sdlc-factory:build\"" -- tests | cut -c1-220
Exit: 0
Output:
    SKILL.md:104:**Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
    SKILL.md:105:(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; git grep -n "orienting" -- ':!.sdlc/work' ':!.sdlc/retros' ':!plugins/factory/skills/build' | cut -c1-300; echo ----; git grep -nE "skills/build|\"skills\" / \"build\"|FACTORY_BUDGETS|sdlc-factory:build\"|skill_text|_skill\(|side_files" -- tests | cut -c1-200
Exit: 0
Output:
    tests/test_skills.py:2818:    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    tests/test_skills.py:2827:    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    tests/test_skills.py:2848:    skill = (FACTORY / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_skills.py:2965:        assert "Origin: self" not in _skill_text(ROOT / "skills" / skill / "SKILL.md"), skill
    tests/test_skills.py:2977:    text = " ".join(_skill_text(ROOT / "skills" / "triage" / "SKILL.md").split())
    tests/test_skills.py:3007:        for path in [skill, *_side_files(skill)]:
    tests/test_skills.py:3013:    own = _block_commands(_skill_text(BY_ID["sdlc-factory:autopilot"]))
    tests/test_skills.py:3021:    owner = {"--task reask": "sdlc-factory:build", "--task land-reask": "sdlc-factory:land"}
    tests/test_skills.py:3024:        text = "".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])
    tests/test_skills.py:3029:    build = _skill_text(BY_ID["sdlc-factory:build"])
    tests/test_skills.py:3120:    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    tests/test_skills.py:3141:        BY_ID["sdlc-factory:build"],
    tests/test_skills.py:3153:    build = frontmatter.load(BY_ID["sdlc-factory:build"])["description"]
    tests/test_skills.py:3355:        text = _skill_text(skill)
    tests/test_skills.py:3359:    words = (BY_ID["sdlc-factory:build"].parent / "words.md").read_text(encoding="utf-8")
    tests/test_stage_lifecycle.py:137:    skill = ROOT / "plugins" / "factory" / "skills" / "build"
    tests/test_surface.py:158:    assert {"sdlc-factory:build", "factory.py:land", "factory.py:check"} <= listed
    tests/test_surface.py:161:    assert "sdlc-factory:build" in {i["name"] for i in _surface(root)["items"]}
    tests/test_surface.py:467:    assert _item(s, "skill", "sdlc-factory:build")["state"] == "unused"
    tests/test_surface.py:549:    for name in ("sdlc:spec", "sdlc-factory:build"):

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; git grep -nE '"build"' -- tests/test_skills.py tests/test_supervisor.py tests/test_prompts.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_parking.py tests/test_patch_round.py tests/test_nudges.py | cut -c1-220; git grep -lE 'SKILL\.md|(words|seed|rerun|hold|park|answers|patch-round)\.md"' -- tests
Exit: 0
Output:
    tests/test_evals.py
    tests/test_factory_decisions.py
    tests/test_factory_docs.py
    tests/test_factory_loop.py
    tests/test_factory_seed.py
    tests/test_feature_map.py
    tests/test_findings.py
    tests/test_harness.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_output_checks.py
    tests/test_preflight.py
    tests/test_retro.py
    tests/test_risk.py
    tests/test_skills.py
    tests/test_surface.py

### Call 11

Command:
    sed -n 1,60p tests/test_skills.py; sed -n 330,420p tests/test_skills.py; sed -n 520,600p tests/test_skills.py; sed -n 1535,1660p tests/test_skills.py
Exit: 0
Output:
        step6 = text.split("## Step 6", 1)[1].split("## Step 7", 1)[0]
        assert "--add <path>" in step6 and "--leave <path>" in step6
        for said in ("stages everything else the checkout has uncommitted",
                     "stages every path the checkout has uncommitted"):  # fmt: skip
            assert said not in text, said


    def test_the_rule_matcher_can_fail() -> None:
        rule = _rule_regex("Bash(git diff *)")
        assert rule.match("git diff") and rule.match("git diff --stat HEAD")
        assert not rule.match("git difftool") and not rule.match("git commit -m x")


    def test_manifest_names_the_plugin_and_its_license() -> None:
        data = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        assert data["name"] == "sdlc", "the manifest name is what namespaces every skill"
        assert re.fullmatch(r"\d+\.\d+\.\d+", data["version"])
        # MIT, and the LICENSE file at the root says so in full.
        assert data["license"] == "MIT"
        assert (ROOT / "LICENSE").read_text(encoding="utf-8").startswith("MIT License")

### Call 12

Command:
    sed -n 1910,2110p tests/test_skills.py; sed -n 2315,2475p tests/test_skills.py
Exit: 0
Output:
                assert phrase not in flat, f"{rel}: {phrase}"
        decide = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "carried to the landing" in decide
        # 507 R5: the stops a run mends moved from AGENTS.md to the factory README's Mechanism.
        readme = (FACTORY / "README.md").read_text(encoding="utf-8")
        mechanism = " ".join(readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0].split())
        assert "a READY decision that leaves an open default it may not carry to the landing" in (
            mechanism
        )


    STOP_NIT = (
        "A nit that says a later run would stop on it (a reply a mend can't fix, or a refusal a later "
        "step would hit) is never minor: it is carried to `notes.md`, at least as a seed."
    )


    def test_a_nit_that_predicts_a_stop_is_never_minor() -> None:
        """423: the approver and the arbiter say, in the same words, that a nit predicting a stopped
        run is carried to `notes.md`; the approver never files it as a nit or drops it."""

### Call 13

Command:
    sed -n 2795,2900p tests/test_skills.py; sed -n 2995,3175p tests/test_skills.py; sed -n 3345,3380p tests/test_skills.py
Exit: 0
Output:
        assert "When another open line holds the new rank, say which" in change.split(" ## ", 1)[0]


    def test_only_the_instruct_skill_says_how_an_instruction_is_recorded() -> None:
        """531 R10: no other skill, side files included, runs `instruct` but to list, or names a file
        it reads; build's *Words about the queue* has the skill read whole and followed in place."""
        form = re.compile(r"instruct --(?!list\b)[a-z]+")
        for name, skill in BY_ID.items():
            if name == INSTRUCT:
                continue
            text = _skill_text(skill)
            assert set(_instruct_calls(text)) <= {"--list"}, name
            assert not form.search(text), name
            assert not re.search(r"\binstruction[a-z-]*\.md\b", text), name
        words = (BY_ID["sdlc-factory:build"].parent / "words.md").read_text(encoding="utf-8")
        part = words.split("\n## Words about the queue\n", 1)[1].split("\n## ", 1)[0]
        flat = " ".join(part.split())
        assert "`Read` `${CLAUDE_PLUGIN_ROOT}/skills/instruct/SKILL.md` whole" in flat
        assert "follow it in place, from its Step 0" in flat
        assert _instruct_calls(part) == ["--list"]

### Call 14

Command:
    sed -n 340,365p tests/test_factory_docs.py; sed -n 420,620p tests/test_factory_docs.py; sed -n 650,680p tests/test_factory_loop.py; sed -n 2065,2100p tests/test_factory_loop.py
Exit: 0
Output:
    def _approved_once(root: Path, decision: str) -> Path:
        """Round 1 built and reviewed clean, and the approver's `decision` on it."""
        _round(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(decision, encoding="utf-8")
        return folder


    def test_an_escalate_with_no_reason_it_reads_is_a_stop(tmp_path, capsys) -> None:
        """246 R12: an ESCALATE whose only reason sits where no reader looks is a stop, `NO_REASON`,
        the approver's to mend once a round; with that mend spent, the way is `reask` (264), never
        `done`."""
        root = _change(tmp_path)
        folder = _approved_once(
            root, "DECISION: ESCALATE\n\nThe page reads oddly.\n\n> - ESCALATED: look: at 390px\n"
        )
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        assert factory.NO_REASON in out["problems"], out["problems"]

### Call 15

Command:
    sed -n 1425,1530p tests/test_factory_seed.py; sed -n 1020,1060p tests/test_holding.py; sed -n 1305,1350p tests/test_holding.py; sed -n 1505,1530p tests/test_holding.py; sed -n 2640,2700p tests/test_factory_decisions.py; sed -n 125,165p tests/test_stage_lifecycle.py
Exit: 0
Output:
        for start, walk in walks:
            _put(root, start)
            for to in walk:
                for _ in range(2):
                    code, out = _out(capsys, factory.cmd_stage, _tree(root), "008", to)
                    assert (code, _stage(root)) == (0, to), (start, walk, out)


    def test_ship_refuses_a_dropped_change(tmp_path, capsys, made) -> None:
        """R16: a dropped change is never stamped shipped: refused before the first write, naming the
        close that records it."""
        root = lifecycles.copy_repo(made[1], tmp_path / "host")
        folder = _put(root, "dropped")
        before, index = _files(folder), _git(_tree(root), "status", "--porcelain")
        assert sdlc.cmd_ship(_tree(root), "008") == 1
        assert "/sdlc:close 008" in capsys.readouterr().err
        assert _files(folder) == before and _git(_tree(root), "status", "--porcelain") == index


    # ---------------------------------------------------------------- the moves (R12, R14)

### Call 16

Command:
    sed -n 60,330p tests/test_skills.py
Exit: 0
Output:
        assert _preview_holds(name), f"{name}: its WAIT never says what its preview holds"
        assert (
            'A preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", '
            'or "… <k> more lines, shown above" when no file holds them yet.'
        ) in flat, name
        assert "right after what the preview holds" in flat, name


    # What each WAIT's preview names, by a word or two of R9's table (210), or, where a script renders
    # it, that script's output (R8), so a skill can't word its own.
    PREVIEW_NAMES = {
        "sdlc:idea": [
            "the entry exactly as it will be appended",
            "design notes",
            "retirement",
            "retag",
            "--themes",
        ],
        "sdlc:bug": [
            "the entry exactly as it will be appended",

### Call 17

Command:
    sed -n 420,520p tests/test_skills.py; sed -n 1490,1535p tests/test_skills.py; git grep -n "orienting" tests/test_prompts.py tests/test_supervisor.py; grep -n "Order of picks\|order of picks\|Landing now\|orienting" -r plugins/factory/skills plugins/factory/README.md docs/FEATURES.md skills AGENTS.md
Exit: 0
Output:
    @pytest.mark.parametrize("skill", SKILLS, ids=_id)
    tests/test_prompts.py:728:    assert "orienting" in factory.SESSION_PROMPTS
    tests/test_supervisor.py:691:def test_the_hook_prints_orienting_and_is_silent_in_an_agents_session(
    tests/test_supervisor.py:695:    `orienting.md` in the running plugin, then the file's text whole, then the open lines in rank
    tests/test_supervisor.py:701:    path = factory.PROMPTS_DIR / "orienting.md"
    tests/test_supervisor.py:734:            (folder / "orienting.md").write_bytes(body)
    tests/test_supervisor.py:736:        gone = (folder / "orienting.md").as_posix()
    plugins/factory/skills/land/SKILL.md:67:wait, and the update after the train ends, are the factory's `prompts/orienting.md`
    plugins/factory/skills/land/SKILL.md:68:(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing; the
    plugins/factory/skills/build/SKILL.md:104:**Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
    plugins/factory/skills/build/SKILL.md:105:(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context
    plugins/factory/README.md:977:**The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
    plugins/factory/README.md:1061:session starts. One file is the session's own, never sent: `orienting.md`, the supervisor's
    docs/FEATURES.md:86:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: what to read, the order of picks, one change or several, landing now or w
    skills/status/factory.md:4:> factory's changes need. `SKILL.md`'s Step 3 keeps the layout and the order of picks; this fills
    skills/status/factory.md:33:## Landing now, or waiting
    skills/status/SKILL.md:137:the steps from Step 3's order of picks: unpushed work, a `priority high` line, a due release, retro,
    skills/status/SKILL.md:230:**The order of picks** sets the steps' order. Take every pick that applies, not only the first: one
    AGENTS.md:424:`prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`). The eval and the

### Call 18

Command:
    sed -n 965,1000p plugins/factory/README.md; sed -n 1055,1068p plugins/factory/README.md; sed -n 84,88p docs/FEATURES.md; cat skills/status/factory.md; grep -n "Step 3" -A70 skills/status/SKILL.md | head -130; sed -n 55,80p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    from the supervisor ledger in the git common dir, ranked first: each line's `id`, `words`, its
    `rank` (1 at the top; none for a standing instruction), its how-to-check words (`check`) and the
    change numbers and seed ids it `names`. Run it again after a context summary, and before a step on
    a change or seed a line names, then act on what it shows: a line naming a change in the batch is
    shown with that change in Step 1, in the person's words. It records and never acts: a line that
    should stop a run does it through a hold. Whether to land now or
    wait, and the update after the train ends, are the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing; the
    factory's hook prints it after a context summary.

    `config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal
    lands without asking, `batch`, the most changes one landing takes, and `land.moves`, the most times
    a train follows the base branch moving under it before it stops. `sdlc-path` is the `sdlc.py`
    the landing runs; a refusal there (no `sdlc` installed, or another version) is a stop: say it.
    `train` says whether a train is **under way** (`under_way`): one is, when an earlier run
    of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
    changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it
    (`resume.md`); a second train is refused while one is under way. A reading with `running: true` is
    a loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` answering only
    `refusals` (as where `[git] land` is `"pr"`) is a stop too: say each. Otherwise it lists the changes `ready` would, in its order (a change after what it

### Call 19

Command:
    grep -n "WAYS\b\|WAYS_WHY" plugins/factory/scripts/*.py scripts/run_records.py | head; cat .sdlc/work/552-cut-supervisor-prose/runs/spec-questions.md; git merge-base HEAD main; git rev-parse HEAD; grep -n "READ_ONLY\|read-only list\|def .*read_only" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    - **Is a skills' case run before and after?** There is none to run. The intent says cases in `evals/` drive the build skill, but none does: `tests/test_evals.py` pins that a change to it calls for no case. The evidence is the existing tests
    - **Has 550 landed?** Its change is already in this worktree's base: `tests/test_skills.py` cites it.

    **Left for you**

    - **Is it fine to lose *One change or several*?** It says when to split work before filing a seed, and it is written nowhere else. I cut it as steering. Keeping it as one line would fit the budget, but R9 and R10 would need to change.
    - **Are new tests in the suite acceptable?** The intent says the tests pass unchanged in what they assert. I add three and lower one ceiling, and loosen nothing. The alternative is one-time checks, which wouldn't protect the guards from the

    **Worth knowing**

    - **The one-third cut is tight.** Step 2 and the frontmatter stay whole, so the rest shrinks by about 40%. If that can't be done without losing a guard, the builder stops and asks you.
    - **The base sizes come from the intent and the register.** I couldn't measure them here. I set the ceilings low enough to allow for rounding, and the builder records the exact figures.
    - **An open seed goes slightly stale.** 2026-12-23-21 (handback prints the landing facts) cites `orienting.md`'s *Landing now or waiting*, which this removes. The same advice is in `/sdlc:status`'s `factory.md`, so the seed still makes sens
    - **Design notes:** every decision in them is taken, as a requirement or under Alternatives rejected. They don't disagree with the intent and name no file I couldn't read.
    - **Nits:** none were offered, so none are taken in.
    c94c4dee61767cdb9587839debd86ea5ade43c61
    c94c4dee61767cdb9587839debd86ea5ade43c61
    2255:        "checks run before stage: test when every command is on the read-only list, "
    10080:        # since the yes, every changed command on the read-only list, and no current judgement.
    11241:    changed ones both the read-only list and the approver cleared; and autopilot before its

### Call 20

Command:
    grep -rn "SDLC_BASE" plugins/factory/scripts/*.py scripts/*.py plugins/factory/README.md docs/REFERENCE.md | cut -c1-240; grep -n "def .*unattended\|def read_only\|def .*readonly\|UNATTENDED\|READ_ONLY_" plugins/factory/scripts/*.py | head; git log --oneline -3 -- plugins/factory/agents/builder.md; git show HEAD~1 --stat | head -5
Exit: 0
Output:
    docs/REFERENCE.md:1643:raise the limit. Every check `accept` runs is told `SDLC_BASE`, the
    docs/REFERENCE.md:1647:variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
    plugins/factory/scripts/landing.py:2079:# `git` only with `READ_ONLY_GIT`'s subcommands as its very next word, never with an option that
    plugins/factory/scripts/landing.py:2080:# writes a file or runs a program (`READ_ONLY_GIT_REFUSED`). Everything else stops the train.
    plugins/factory/scripts/landing.py:2081:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    plugins/factory/scripts/landing.py:2083:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    plugins/factory/scripts/landing.py:2084:READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    plugins/factory/scripts/landing.py:2110:READ_ONLY_REFUSED = frozenset(">`$\\(){}<")
    plugins/factory/scripts/landing.py:2116:    or why it can't be: a character `READ_ONLY_REFUSED` names outside single quotes, a lone `&`,
    plugins/factory/scripts/landing.py:2123:        elif ch in READ_ONLY_REFUSED or (ch == "&" and text[i : i + 2] != "&&"):
    plugins/factory/scripts/landing.py:2161:def read_only_command(text: str, checkout: Path) -> str | None:
    plugins/factory/scripts/landing.py:2164:    one of `READ_ONLY_PROGRAMS`, named bare, with no `VAR=value` before it; `git` takes one of
    26742d96 The evidence check matches a citation by what ran, not by how it is worded
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    617d5e96 Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer
    commit 26742d968b44a489024fe4a57bccf20709dc4e11
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Thu Dec 24 21:31:03 2026 +0800

        The evidence check matches a citation by what ran, not by how it is worded

### Call 21

Command:
    sed -n 8105,8150p plugins/factory/scripts/factory.py; sed -n 1,40p .sdlc/PRODUCT.md; git config --get core.hooksPath; ls .sdlc/work
Exit: 0
Output:
    - **The saddle, not the steering.** Keep what controls what the model may do: the person's yes at
      each stage that writes, the named pushes, the records ledger, risk read from the base branch.
      Remove what dictates how it thinks or organises its work.
    - **Facts and tools over instructions.** Where a model keeps missing a step, give it the facts or a
      tool that makes the step plain, not more prose telling it to take it.
    - **Claude Code's own first.** Where a built-in covers the job, use it: background sessions and
      `claude agents`, messages between sessions, worktrees, plan mode. Keep a script only where it is
      a guard: a refusal, a vouched record, a permission.
    - **Delete before adding.** Each new model is a prompt to remove scaffolding. A change that adds a
      prescription says why a fact, a tool or a built-in wouldn't do.

    ## Outcomes

    - O1. **First closed change.** A repo that has never seen the plugin gets from `/sdlc:setup` to its
      first closed change without editing anything the plugin wrote. Measured by:
      `tests/test_adoption.py` passing, and issues filed against setup, `new` or close per release
    - O2. **Nothing lost.** No host loses a change's work or gets one number twice. Measured by: issues
    552-cut-supervisor-prose
    inbox.md

### Call 22

Command:
    sed -n 2070,2240p plugins/factory/scripts/landing.py; sed -n 4300,4345p scripts/sdlc.py; sed -n 1970,1995p scripts/sdlc.py; sed -n 1630,1660p docs/REFERENCE.md
Exit: 0
Output:
    factory's record, `build/land-accept.md`, then says `Verdict: FAIL` with a `Timed out: <name>
    (<n>s)` line under it, and a train that meets one as stacked stops, asking you to run it again or
    raise the limit. Every check `accept` runs is told `SDLC_BASE`, the
    commit the change's own work sits on: its merge base with the base branch, or, while a landing
    train has it stacked, the commit below its own, which the factory passes as
    `accept --base <commit>` (refused unless it is an ancestor of `HEAD`). With no base found the
    variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
    whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the
    landing's question) and runs as before. `/sdlc:ship` lists them after the gate, shows each
    command, then runs `accept`, which no skill and no setup allow rule ever pre-approves: an agent may
    have written them, so a person sees them and answers the prompt. A factory build differs: its
    `precheck` runs a change's acceptance checks under the build's yes, only when every command is on the
    read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`). Checks
    that passed there, on the build as it stands, are no risk signal at the landing, so they alone
    never keep a batch from approving itself; the train still runs them again as stacked. A failing
    check stops ship like a failing gate. The file reaches history and the change's issue with the folder; a check that can't
    run (looking at a rendered page) is written in `notes.md` instead.

    Ship's review writes what it found to `.sdlc/work/NNN-slug/findings.md`, after every run, one
    that stops on an Important finding included: the one file, besides bringing the branch up to date,

### Call 23

Command:
    cat > /tmp/sizes552.py <<'E'
    import importlib.util,sys,re
    from pathlib import Path
    s=importlib.util.spec_from_file_location("s","scripts/sdlc.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    b=Path("plugins/factory/skills/build")
    t=(b/"SKILL.md").read_text()
    parts=re.split(r"(?m)^(?=## )",t)
    for p in parts: print(len(p.encode()),p.splitlines()[0][:50])
    seen=[]
    for f in [b/"SKILL.md",*sorted(p for p in b.glob("*.md") if p.name!="SKILL.md")]:
        for c in m.bash_commands(f.read_text()):
            c=c.split("factory.py ",1)[1]
            if c not in seen: seen.append(c); print(f.name,"|",c)
    E
    uv run --group dev python /tmp/sizes552.py
Exit: 0
Output:
    hold.md | hold <NNN> --on <hold.on>
    hold.md | hold <NNN> --wait
    park.md | park <NNN> --clear
    park.md | park <NNN> --wait
    patch-round.md | patch <NNN> --words <R1>
    patch-round.md | patch-verdicts <NNN>
    patch-round.md | patch-verdicts <NNN> --record
    rerun.md | start <NNN> --for build --model fable
    rerun.md | fable <NNN>
    rerun.md | restart <NNN> --words <R1>
    rerun.md | agent <NNN> --task reask --role <a role in reask>
    seed.md | seed <id> [<id> …]
    seed.md | agent <id> --task spec
    seed.md | start <id> --for build
    seed.md | seed <id> --discard
    seed.md | open-seed <id>
    words.md | tell <NNN> --to direction
    words.md | tell <NNN> --to direction --clarified
    words.md | tell <NNN> --to <D>
    words.md | instruct --list

### Call 24

Command:
    cat > /tmp/plan_body.py <<'E'
    from pathlib import Path
    p=Path(".sdlc/work/552-cut-supervisor-prose/plan.md")
    t=p.read_text()
    head=t.split("> Produced by")[0]
    body='''> Written by the factory's builder after reading the code; the reviewers check the build against it.

    ## Files to change

    - `plugins/factory/prompts/orienting.md`: rewritten to the spec's four parts, at most 6,000 bytes
      (12,509 at the base).
    - `plugins/factory/skills/build/SKILL.md`: the overview and Steps 0, 1, 3 and 4 cut in place. The
      frontmatter and Step 2 aren't touched.
    - `plugins/factory/skills/build/{answers,hold,park,patch-round,rerun,seed,words}.md`: cut in place.
    - `tests/test_skills.py`: three new tests and one changed line, the `FACTORY_BUDGETS` one.
    - `plugins/factory/README.md`, *The supervisor keeps you oriented*, and `docs/FEATURES.md`, the
      `orienting` entry: say what the file now holds.
    - `.sdlc/work/552-cut-supervisor-prose/checks.md` (new): the five acceptance checks.

    Reused: `_block_commands()` (`sdlc.bash_commands`), `_side_files()`, `BY_ID` and `FACTORY` in
    `tests/test_skills.py`.

    What the existing tests pin in the build skill, found by reading them, and so kept beside the spec's
    tables: the raw text of the `[ui]` summary and `docs`'s "which joins on its own" line (they match
    unjoined text), the `factory.*` keys, `behind`, `undo` and `held` in Step 1, a bullet for each step
    `loop_state()` names, the `→ superseded by D<m>` line, `/sdlc-factory:land` named before
    `/sdlc:ship`, `worktree_setup` only after the WAIT, and the phrases `tests/test_holding.py`,
    `tests/test_factory_docs.py` and `tests/test_factory_seed.py` look for in the side files.

    ## Work order

    1. **The nets.** `test_the_build_skill_keeps_its_guards` (R4, R6) and
       `test_the_build_skill_runs_the_same_commands` (R5), written from the base's text and green on it
       before anything is cut. Then the budgets test and the lowered `SKILL.md` ceiling, red on it.
    2. **`orienting.md`**, then the two docs that describe it.
    3. **`SKILL.md`**, section by section, Step 2 left alone.
    4. **The side files**, one at a time.
    5. **The ceilings and `checks.md`.** `FACTORY_BUDGETS`'s build entry is set to the size reached,
       rounded up to 500, and the sizes go in the new test's docstring.

    After each file: the spec's list of test files, by name.

    ## Tests

    - R1, R2: `test_the_supervisor_s_prose_stays_under_its_budgets`.
    - R3: `test_the_factory_build_and_land_skills_stay_under_their_budgets`, its ceiling lowered.
    - R4, R6: `test_the_build_skill_keeps_its_guards`.
    - R5: `test_the_build_skill_runs_the_same_commands`.
    - R7: the gate, and the `checks.md` section *Tests only tightened*.
    - R8: `checks.md`, *Orienting keeps its reads and its pointer*.
    - R9: `checks.md`, *Orienting's weighing is gone*.
    - R10: `checks.md`, *The docs say what orienting holds*.
    - R11: `checks.md`, *Prose alone*.

    *Tests only tightened* and *Prose alone* compare with `"$SDLC_BASE"`, not the `--merge-base main`
    the spec's Verification names: the merge base takes in the change below once a train stacks this
    one, so the check could fail as stacked. The cost is that `precheck` holds the checks for the landing
    instead of running them, since `$` is off the read-only list.

    ## Rollback

    `git revert <sha>` covers all of it: prose, one test file and two docs. Nothing is written outside
    the repo. A session already running keeps the text it read until it reads the skill again.
    '''
    p.write_text(head+body)
    E
    python3 /tmp/plan_body.py; head -14 .sdlc/work/552-cut-supervisor-prose/plan.md
    cat > /tmp/newtests.txt <<'E'


    # 552 R1, R2: the most bytes the supervisor's own prompt, and the build skill's files together, take.
    ORIENTING_BUDGET = 6_000
    BUILD_SKILL_BUDGET = 62_500


    def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:
        """552 R1, R2: every supervisor session reads `orienting.md`, printed whole after each context
        summary, and the build skill with the side files its run needs, so neither regrows unseen. At
        the fork point `orienting.md` was 12,509 bytes and the build skill's eight files 96,029; the
        cut left ORIENT_NEW and BUILD_NEW."""
        orienting = (FACTORY / "prompts" / "orienting.md").stat().st_size
        assert orienting <= ORIENTING_BUDGET, f"orienting.md is {orienting} bytes"
        skill = BY_ID["sdlc-factory:build"]
        size = sum(p.stat().st_size for p in [skill, *_side_files(skill)])
        assert size <= BUILD_SKILL_BUDGET, f"the build skill's files are {size} bytes"


    # 552 R4, R6: the build skill's guards, each in the file that holds it, and the opening words of
    # the condition in `SKILL.md` that reads each side file. A cut that needs one of these changed asks
    # the person first.
    BUILD_GUARDS = {
        "SKILL.md": [
            # the overview
            "It never builds, reviews or edits code",
            "The supervisor never lands or ships anything",
            "No agent commits, pushes or merges, and a change stops if its `HEAD` moves",
            # Steps 0 and 1
            "If there are refusals, show them and stop.",
            "If `fresh` refuses, show its refusal and stop.",
            "It is a write before this skill's WAIT, by a named exception",
            "never stashes, merges the base or forces",
            "it is the `--head` every `verdicts` is given",
            "an ignored file that decides nothing",
            # Step 2
            "then asks the same dialog again from the same `start` output",
            "It writes nothing and approves nothing.",
            "never read `on Fable` as direction words",
            "is the hold, never a `yes, <words>` direction",
            "Do nothing more for this change until the person says yes.",
            "Approval is for this run only.",
            "Words never go in a command line",
            "It is the one write before this WAIT, by a named exception",
            # Step 3
            "Do what its `next` says, and nothing else",
            "never two changes' in one dialog",
            "Never answer a decision yourself, and never tick one the person didn't answer.",
            "never patch a verdict in, and never reset a commit",
            "Never write the evidence or the verdict yourself",
            "a second mend in a round is refused",
            "This run never does: report it and leave it.",
            "Never write, edit or delete `runs/stopped.md` yourself",
            "Never run `factory.py accept` here",
            # Step 4 and Out of scope
            "Never start either yourself.",
            "Editing a review, verification or decision an agent returned, or writing one when an "
            "agent didn't.",
            # the conditions that read the side files
            "When the person gives words for a change at `stage: build` that answer no question asked",
            "Given register ids rather than a change",
            "With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, "
            "`reask` or `fable`",
            "Once `start` gives `patch`",
            "Once `start` gives a `hold`, or a `released` that isn't null",
            "Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`",
            "When the person's answer to a `decide` question needs clarifying",
        ],
        "answers.md": [
            "Only the person's answer upgrades a change",
            "Only the person's answer moves a requirement",
            "Only the person's answer adds a requirement",
            "Only the person's answer changes or drops a requirement",
            "you never edit `spec.md` yourself",
            "Nothing builds on the spec before that yes.",
        ],
        "hold.md": [
            "nothing builds on a spec the person hasn't read",
            "start no agent yet",
            "a no leaves nothing approved",
        ],
        "park.md": ["Start no agent and run no gate"],
        "patch-round.md": [
            "a plain yes builds nothing",
            "words never go on the command line, only their id",
        ],
        "rerun.md": [
            "Never pass the flag unasked, and never under autopilot.",
            "A plain `yes` runs no `fable`",
            "Never run a reask `start` didn't show.",
            "The words never go on the command line, only their id.",
        ],
        "seed.md": [
            "The path makes no worktree, branch, issue, commit or number before the yes",
            "never work the numbers out yourself",
            "each deciding nothing",
            "show the refusal and stop",
        ],
        "words.md": [
            "Never put the words on a command line, never record words they neither gave nor approved "
            "as shown, and never add your own reading of them unasked",
            "A dismissed or empty answer records nothing",
            "that they haven't seen as it will be recorded and said yes to",
        ],
    }


    def test_the_build_skill_keeps_its_guards() -> None:
        """552 R4, R6: a cut to the build skill keeps each guard in its file, in the same words, and
        each side file read on the same condition."""
        skill = BY_ID["sdlc-factory:build"]
        assert set(BUILD_GUARDS) == {p.name for p in [skill, *_side_files(skill)]}
        gone = []
        for name, guards in BUILD_GUARDS.items():
            text = " ".join((skill.parent / name).read_text(encoding="utf-8").split())
            gone += [f"{name}: {words}" for words in guards if words not in text]
        assert not gone, gone


    # 552 R5: every `factory.py` command in the build skill's bash blocks, side files included.
    BUILD_COMMANDS = {
    E
    uv run --group dev python /tmp/sizes552.py | sed -n 's/^[A-Za-z-]*\.md | \(.*\)$/    "\1",/p' >> /tmp/newtests.txt
    cat >> /tmp/newtests.txt <<'E'
    }


    def test_the_build_skill_runs_the_same_commands() -> None:
        """552 R5: a cut to the build skill's prose drops no command it runs and adds none."""
        commands = _block_commands(_skill_text(BY_ID["sdlc-factory:build"]))
        script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        assert [c for c in commands if not c.startswith(script)] == []
        ran = {c.removeprefix(script) for c in commands}
        assert ran == BUILD_COMMANDS, ran ^ BUILD_COMMANDS
    E
    cat > /tmp/ins.py <<'E'
    from pathlib import Path
    p=Path("tests/test_skills.py");t=p.read_text()
    anchor="\n\ndef test_ship_skill_names_untracked_and_add"
    assert t.count(anchor)==1
    p.write_text(t.replace(anchor,Path("/tmp/newtests.txt").read_text().rstrip("\n")+"\n"+anchor))
    E
    python3 /tmp/ins.py
    uv run --group dev ruff format tests/test_skills.py; uv run --group dev ruff check tests/test_skills.py
    uv run --group dev pytest -q tests/test_skills.py -k "keeps_its_guards or same_commands or stays_under_its_budgets" 2>&1 | tail -30; git diff --stat; git diff tests | grep '^-'
Exit: 0
Output:
    _____________ test_the_supervisor_s_prose_stays_under_its_budgets ______________

        def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:
            """552 R1, R2: every supervisor session reads `orienting.md`, printed whole after each context
            summary, and the build skill with the side files its run needs, so neither regrows unseen. At
            the fork point `orienting.md` was 12,509 bytes and the build skill's eight files 96,029; the
            cut left ORIENT_NEW and BUILD_NEW."""
            orienting = (FACTORY / "prompts" / "orienting.md").stat().st_size
    >       assert orienting <= ORIENTING_BUDGET, f"orienting.md is {orienting} bytes"
    E       AssertionError: orienting.md is 12509 bytes
    E       assert 12509 <= 6000

    tests/test_skills.py:1643: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets
    1 failed, 2 passed, 615 deselected in 5.25s
     tests/test_skills.py | 185 +++++++++++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 185 insertions(+)
    --- a/tests/test_skills.py
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 25

Command:
    cat > plugins/factory/prompts/orienting.md <<'E'
    # Keeping the person oriented

    > The supervisor's own prompt: `factory.py` never sends it to an agent, and nothing here starts,
    > stops or approves a step. Read it at the session's first build or landing. After a context summary
    > the factory's hook prints it whole, then the open instructions, so no `Read` of it is needed.

    ## The goal

    The person always knows where the work stands and what is next for them, from what the scripts
    print and never from this session's memory.

    ## The reads

    Before each update, and all afresh after a context summary:

    - `sdlc.py status`: the changes, what needs the person, what is next up, the machine, a deploy owed.
    - `factory.py sweep`: what stalled, and the steps whose process is gone.
    - `factory.py train`: a train under way and its step.
    - `factory.py instruct --list`: the person's open instructions, ranked first.

    Then follow each instruction's own how-to-check words, which say what shows where it stands. The
    supervisor may run or read what they name, outside the repo included, behind the session's
    permissions; `/sdlc:status` only quotes them.

    ## The update

    Give it after a turn that did work: an agent, gate, check or train ended, something was filed,
    decided or answered, or the person asked. Never by polling or on a timer. When nothing changed since
    the last one, it is one line: "Nothing needs you; 010's reviewers still running."

    Its layout is `/sdlc:status`'s report, in the `sdlc` plugin that `factory.py sdlc-path` finds (the
    plugin's root is the folder above the `scripts/` it names): Step 3 of `skills/status/SKILL.md`, and
    `skills/status/factory.md` beside it. Read both at the session's first update, and again after a
    context summary. They hold the order of picks, and *Landing now, or waiting*, which says whether a
    ready change lands now or waits for others.

    ## What only this session knows

    - A background task this session started is an item too, in progress until it ends, blocked once it
      waits or stalls.
    - A design conversation waiting on the person's word is one of their next steps. What it settles is
      written to the seed's `notes.md`, or proposed through `/sdlc:idea`, as soon as it is settled, so a
      context summary can't lose it.
    - A ranked instruction orders the items within a pick, and never lifts one to a higher pick.
    - Anything read outside the scripts says where and when it was read.
    - A command only the person can run carries `!` before it, as they'd type it.
    - A version note or the `■ Setup` line is said once a session.
    E
    wc -c plugins/factory/prompts/orienting.md
    cat > /tmp/docs.py <<'E'
    from pathlib import Path
    p=Path("plugins/factory/README.md");t=p.read_text()
    old='''session reads, not one `factory.py` hands an agent: the build and land skills name it, and it says
    how the supervisor reads where things stand (`status`, `sweep`, `train`, `instruct --list` and each
    instruction's how-to-check words), picks what comes next, weighs one change or several before a
    seed or an intent and landing now or waiting, and gives
    you an update after every turn that did work, in the layout of `/sdlc:status`'s report, which
    defines it: your ranked instructions, where things stand, and what's next for you. A context summary cuts a skill's text, so the one hook in
    '''
    new='''session reads, not one `factory.py` hands an agent: the build and land skills name it. It holds the
    supervisor's goal, the reads that start each update (`status`, `sweep`, `train`, `instruct --list`
    and each instruction's how-to-check words), when to give one, and the few facts only the session
    knows, such as a background task it started. You get an update after every turn that did work, in the
    layout of `/sdlc:status`'s report, which defines it and the order of picks: your ranked
    instructions, where things stand, and what's next for you. A context summary cuts a skill's text, so the one hook in
    '''
    assert old in t; p.write_text(t.replace(old,new))
    p=Path("docs/FEATURES.md");t=p.read_text()
    old="what to read, the order of picks, one change or several, landing now or waiting, and the update after every turn that did work, in the layout of `/sdlc:status`'s report."
    new="its goal, the reads that start each update, the update after every turn that did work, in the layout of `/sdlc:status`'s report, which holds the order of picks, and the facts only the session knows."
    assert old in t; p.write_text(t.replace(old,new))
    E
    python3 /tmp/docs.py; git diff docs plugins/factory/README.md | head -50; sed -n 60,76p .sdlc/DIRECTION.md; sed -n 2935,2946p docs/REFERENCE.md
Exit: 0
Output:
    - **Code:** code grew from 63,187 to 70,360 lines and tests from 108,092 to 128,293.
      `scripts/closing.py` more than doubled, 1,844 to 4,374, with landing and releasing through a pull
      request; `sdlc.py` grew 1,071 lines to 15,433. `docs/REFERENCE.md` was touched by 20 changes and
      `landing.py` by 16 within two days.
    - **Prose:** the build skill is the largest at 12,744 tokens, with 11,062 more in its seven side
      files, and `orienting.md` is printed whole after every summary.
    - **Nits:** 7 open, 5 of them robustness, none older than a day.
    - **Users:** nine host repos on this machine were read; they closed 3 changes this window, 2
      `check` and `name` and `clarified_from`, which the text prints as `clarified from:`), the board in
      a panel of the same name above the Machine strip, a `details` row a line, each read through
      `scripts/run_records.py`, the one reader of a run's records, which both scripts load, the factory
      through `sdlc_path()`, and never written; an old `lands:` line whose change was dropped is
      `stale`. The ledger records and never
      acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
      one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
      context summary: it prints `prompts/orienting.md` whole, then the open lines, into the
      session's context, writes nothing, and prints nothing inside an agent's session.
    - **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
      line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write
      one, and `decisions` files each once by its text (a `- FINDING: none.` line, or an empty one,

### Call 26

Command:
    cat > /tmp/skill_parts.py <<'PY'
    import re
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    import subprocess
    t = subprocess.run(["git","show",f"HEAD:{p}"],capture_output=True,encoding="utf-8",check=True).stdout
    RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'
    def cut(a, b): return t[t.index(a):t.index(b)]
    front = t[:t.index("# Factory build — the supervisor")]
    step2 = cut("## Step 2 — WAIT", "## Step 3 — Run it")

    overview = '''# Factory build — the supervisor runs a change's agents

    Stages 2 to 4 of the change loop, run by the factory's agents. One approval starts a change; after
    that it runs without the person until it reaches a decision of theirs, runs out of rounds, or hits a
    problem. The builder's `plan.md` is accepted by approving this run: nobody reads it first.

    **This session is the supervisor.** It is the person's own session, usually a long-running one in
    the main checkout, and each `/sdlc-factory:build NNN` adds one change to it. It never builds,
    reviews or edits code: every agent runs as a session of its own in the change's worktree, started
    by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
    folder. So the supervisor never waits on an agent: it replies in the turn the person asked
    (`070: spec-writer started`), takes their next request, and picks each change up again when its
    agent's command exits. Every message and question names the change it is about.

    **It ends before anything is committed.** Each change stays uncommitted in its worktree at
    `stage: test`, and the person lands it with `/sdlc-factory:land NNN`, from the main checkout, in the
    order they choose; `/sdlc:ship`, from the change's worktree, is only for a change land refuses
    (an irreversible path with no `- RECOVER:` line in `decision.md`). The supervisor never lands or
    ships anything. No agent commits, pushes or merges, and a change stops if its
    `HEAD` moves.

    **This skill's side files.** What only some runs need lives in files beside this one,
    `${CLAUDE_PLUGIN_ROOT}/skills/build/<file>`, each named below with the condition that reads it. When
    a condition holds, `Read` that file whole before the step it names: what it says is part of this
    skill, as binding as what is written here. A file read before a context summary is read again when
    its condition holds after the summary.

    **What the person said about the queue is in the repo, not this session's memory.** After a
    context summary, and before a step on a change or seed, read the open lines with `instruct --list`,
    and act on what they say: a hold through `hold`, never through the ledger itself.

    **When the person gives words for a change at `stage: build` that answer no question asked, answers
    a finding, or says something about the queue (an instruction, its rank, name or check, or that it is
    done),** read `words.md`: it says how each is recorded.

    **Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context
    summary the factory's hook prints it. Give the update it describes after every turn that did work.

    **Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow
    it in place of Steps 0 and 1: it says what runs before Step 2's question, and how Step 3 opens the
    change after its yes.

    '''

    step0 = f'''## Step 0 — The change and the run (mechanical, no confirmation needed)

    **With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, `reask`
    or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step 0 to Step
    3.

    ```bash
    {RUN} config && \\
    {RUN} start <NNN> --for build
    ```

    Every command about a change runs in its worktree, which `factory.py` finds from the main checkout.
    The two print the run's shape: `.sdlc/factory.toml`'s reviewers and rounds at the full depth
    (`factory.reviewers`, `factory.rounds`) and the light one (`factory.light`, with `start`'s
    `light.reviewers` this change's own), each role's model (`factory.models`), and the base
    branch's `[ui]` (`ui`: `serve`, `shoot`, `paths` and `fixture`). The diff sets the depth after the
    first build, and `verdicts` says which. On a diff that touches `[ui]`'s paths, `ui` and `ux` join; so
    does `docs`, which joins on its own, whatever the reviewer lists say, when the diff could make a doc
    false.

    **If there are refusals, show them and stop.** Show each of `start`'s `warnings`, one line each.
    `start` writes only what the change closes, in the records ledger, and a hold's spent yes
    (`hold.md`).

    **Once `start` gives `patch`,** a change at `stage: test` whose decision stands, or at
    `stage: shipped` that a train put back, read `patch-round.md`: it says how the patch round is shown,
    asked and run.

    **What the change waits on.** Show each of `start`'s `waits_on` with its measure, as the question
    and preview word it. Only a `depends_on` wait, or a path git couldn't read, holds the change and
    puts the hold first (`hold.first`). An overlap, in the same code or not, holds nothing: the landing
    train absorbs it.

    **Once `start` gives a `hold`, or a `released` that isn't null, or when the person answers
    `hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its release mean, and
    what runs on its answer.

    **Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or
    `verdicts` names `parked` or a `stop` whose `way` is `parked`,** read `park.md`: it says how a park
    is waited on, cleared and reported.

    With no refusals, bring the change up to date before any agent reads it:

    ```bash
    {RUN} fresh <NNN>
    ```

    It is a write before this skill's WAIT, by a named exception to confirm-before-writing, as ship's
    `base` is: it moves only the change's own branch, never stashes, merges the base or forces, and
    prints the command that undoes it. A conflict git can't settle is refused, naming its files: the
    person resolves it with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before
    the run's yes. **If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not
    `start`'s: it is the `--head` every `verdicts` is given, and a run stops when `HEAD` moves.

    '''

    step1 = f'''## Step 1 — Show it

    **What the person sees first is the change itself, then the run.** Every time this step shows
    the run, open with the change's own words, quoted from its `intent.md`, never summarised or
    shortened: its `# ` title, then its `## Problem` and `## Outcome` sections as written, and for a
    Tier 1 its `## Approach` too, which is the spec its builder builds to. With a `restart` or
    `upgraded`, show the title alone, since the approver's reasons or the spec draft that follow say
    what it is for.

    **The design notes.** When the change was designed in discussion with the person beyond what its
    intent says, `Write` the notes to `start`'s `notes.path` after `fresh` and before the spec-writer
    starts, in prose: the decisions and why, the options turned down and why, examples, and the person's
    words where they matter, under a heading and `> From a discussion with the person on <today's
    date>.`. Show them in the same turn, each part named by its source line. With `notes.exists`, show
    the ones there, add what was discussed since after them, never in their place, and correct them only
    as the person says. Writing them before this skill's WAIT is a named exception to
    confirm-before-writing, as the `decisions.md` revise line is: an ignored file that decides nothing.
    A change with nothing discussed has none.

    With `spec` true, first draft the spec, in the background:

    ```bash
    {RUN} agent <NNN> --task spec
    ```

    Say `NNN-slug: spec-writer started`, and end the turn. When it exits, read its JSON's two files:
    `to`, the draft (`runs/spec-draft.md`), and `questions` (`runs/spec-questions.md`, null when it gave
    none). Check the draft against `intent.md` before showing it: every `<...>` prompt replaced,
    requirements numbered and each checkable, a **Contracts touched** line for each invariant the change
    comes near, and no requirement whose only check is one only a person runs (a paid run, a deploy, a
    manual pass, "review checks it", or what the process doc's *Checks only a person runs* lists): that
    check belongs in **Verification**. If one of those four is missing, send it back once, to the same
    spec-writer, and say so if the second draft still lacks it:

    ```bash
    {RUN} agent <NNN> --task spec --recheck
    ```

    `spec.md` is not written yet: the draft is only in `runs/`, an uncommitted run record.

    Then show, after the change's own words: the spec draft and its questions, when there is one, with
    the path and line count of the `notes` its writer was given; and what `fresh` did, its state,
    `from` → `head` and its `undo`, or, when it `held`, that the run resumes `<behind>` (`behind`)
    commits behind `<base>`. The run itself is `start`'s `preview` and `details`, in its words. Say that
    it writes the code and this change's folder, and commits nothing.

    '''

    step3 = f'''## Step 3 — Run it

    **Before the run's first step**, in this order: after a yes that named Fable, record it as
    `rerun.md` says; on the hold's answer, take only the steps `hold.md` gives; for a seed, open the
    change as `seed.md` says. With a `restart`, `rerun.md` says what runs in place of `write-spec` and
    `stage`; after the yes on a rerun whose `start` gave `reask`, or a `parked` with `expired` true,
    `rerun.md` or `park.md` says what runs before step 2.

    With a spec draft, copy it into `spec.md` and advance the change:

    ```bash
    {RUN} write-spec <NNN> && \\
    {RUN} stage <NNN> design && \\
    {RUN} stage <NNN> build
    ```

    A refusal stops the change, reported. Then strike the open questions the spec resolved in
    `intent.md` with `Edit` (`- ~~Question?~~ Resolved: ...`). Without a spec draft, run only the last
    `stage`.

    Run every `agent`, `gate` and `precheck` call below with `run_in_background`; when it exits, read
    its JSON and take the next step for that change. A `note` in it is said to the person once, and stops
    nothing. A `problem` or a refusal is a stop, reported for that change alone.

    **After a context summary, and before answering "what's next",** read the sweep: an exit you
    were woken for may have been summarised away, and nothing else would take its step.

    ```bash
    {RUN} sweep
    ```

    For each change it lists `stalled: true`, read `verdicts` for it (step 2), and take the step
    `verdicts` names; leave the others as they are.

    1. **Build.**

       ```bash
       {RUN} agent <NNN> --task build
       ```

       **After every builder report,** from this step or a later one, snapshot what its build left, `<N>`
       being that report's round, so the next round's reviewers read what the rework changed:

       ```bash
       {RUN} snapshot <NNN> --round <N>
       ```
    2. **Ask the script what's next**, after every step from here on: gather the decisions raised so
       far into the ledger, then read the loop's state.

       ```bash
       {RUN} decisions <NNN> && \\
       {RUN} verdicts <NNN> --head <head> --record
       ```

       Do what its `next` says, and nothing else; `factory.py agent` refuses a step it doesn't name.

       **Findings.** A finding stops nothing and asks nothing. Tell the person each of the reading's
       `findings` the first time a reading lists it, naming the change, who raised it and its words,
       without stopping the run or asking a question. When the person answers one, `words.md` says how
       it is recorded.

       - **`build`**: the round has no builder report yet, a restart's or an upgrade's included: go back
         to step 1.
       - **`gate`**: start no reviewer until `verdicts` says `review`.

         ```bash
         {RUN} gate <NNN>
         ```

       - **`parked`**: the change is parked: start no agent and run no gate; `park.md` says the rest.
       - **`fix`**: the gate is red on the round's build; the builder is sent its record.

         ```bash
         {RUN} agent <NNN> --task fix
         ```

       - **`decide`**: a blocking decision is waiting (`pending`). Ask the person with
         `AskUserQuestion`, one question per pending decision (up to four at once, all of one change:
         never two changes' in one dialog): the change's
         `NNN-slug` first, then the question as the agent put it, the options it gave, its
         recommendation first and marked as such, and who raised it in which round. Record each answer
         by `Edit`ing its line in `decisions.md` from `- [ ] D1 (...)` to `- [x] D1 (...)`, with
         ` → decided: <their answer>` at the end, and ` @ <version>` after it when they gave the
         version of something kept outside the repo they approved (never one you offer or guess). Then
         the builder carries on with it:

         ```bash
         {RUN} agent <NNN> --task decided --decision <D1>
         ```

         Never answer a decision yourself, and never tick one the person didn't answer.

         **When the person's answer to a `decide` question needs clarifying, or is or starts with
         `upgrade to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or
         `drop R<n>`, when they answer once the reading holds a `decision`, or when `verdicts` names
         `move`, `amend`, `rewrite`, `upgrade` or `spec`,** read `answers.md`: it says how each is
         recorded and what runs.

       - **`direct`**: the builder has a direction or an answer of the person's it hasn't followed:
         never ask the person that one again.

         ```bash
         {RUN} agent <NNN> --task direct
         ```

       - **`move`**, on the person's answer: `answers.md` says what runs.
       - **`amend`**, on the person's answer: `answers.md` says what runs.
       - **`rewrite`**, on the person's answer: `answers.md` says what runs.
       - **`upgrade`**, on the person's answer: `answers.md` says what runs.
       - **`spec`**: an upgraded change owes its spec: `answers.md` says what runs.
       - **`review`**: start every reviewer in `missing` **in one message**, so they run in parallel,
         and take no next step for the change until each has replied, in
         `reviews/round-<round>/<role>.md`:

         ```bash
         {RUN} agent <NNN> --task review --role <role>
         ```

       - **`arbitrate`**: `sdlc-factory:arbiter` weighs each change the reviewers asked for, into the
         round's `verified.md`. Never patch its reply.

         ```bash
         {RUN} agent <NNN> --task arbitrate
         ```

       - **`rework`**: the builder is told to `Address every KEPT line` of `verified.md`.

         ```bash
         {RUN} agent <NNN> --task rework
         ```

       - **`approve`**: first carry what's unresolved into `notes.md`, for the landing to dispose of,
         then run the approver, who writes `decision.md`. After rounds that ran out (`exhausted`), only
         an ESCALATE with a `## Reconsider the approach` section passes the next call. The person's
         steps the builder named (`person`) stop nothing: the landing shows them.

         ```bash
         {RUN} carry <NNN> && \\
         {RUN} agent <NNN> --task approve
         ```

       - **`precheck`**: clear the change's acceptance checks, as the yes said, then ask the script
         again (step 2). A check that failed, timed out or was held stops nothing: the landing runs it.

         ```bash
         {RUN} precheck <NNN>
         ```

         Never run `factory.py accept` here: it is the landing's, and no rule of this skill grants it.
       - **`handback`**: hand it back, then ask the script again (step 2):

         ```bash
         {RUN} stage <NNN> test
         ```

       - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
       - **`stop`**: report its `problems` for the change, with the way on that `runs/stopped.md` words,
         and leave it at `stage: build`; the other changes run on. Whatever stopped it, never patch a
         verdict in, and never reset a commit. **A stop whose
         `way` is `mend` is the one kind this run can mend itself,** once for each role its `mend`
         names: a missing `## Evidence`, a cited command that doesn't hold, a reviewer's verdict lines
         that disagree, or another reply not in its shape. The agent is asked for the reply again:

         ```bash
         {RUN} agent <NNN> --task mend --role <a role in mend>
         ```

         Never write the evidence or the verdict yourself, and never move a verdict to the first line:
         a second mend in a round is refused. A stop whose `way` is `reask` needs a paid session, which
         only a rerun's yes approves (`rerun.md`). This run never does: report it and leave it.

         Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
         cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.

    '''

    step4 = f'''## Step 4 — Report it ready to land

    Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
    then what the person needs to land it:

    - the decision's first reason, the depth and rounds it took, and its acceptance checks as
      `precheck` left them;
    - the decisions they made during the run, and the defaults still assumed, by id, with what the build
      rests on (one marked `→ superseded by D<m>` is no assumption), which `/sdlc-factory:decide <NNN>`
      asks one at a time; the ones the approver settled apart, as its calls, never the person's;
    - what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and the
      `cost` that `stage <NNN> test` printed, an API-equivalent figure, not a bill.

    Say plainly that nothing is committed, and end with the next step: `/sdlc-factory:land <NNN>`, from
    the main checkout, an ESCALATE included; `/sdlc:ship <NNN>`, from the change's worktree, only for a
    change land refuses. Then go on with the other changes: this stops nothing.

    When the person asks what's ready, read it:

    ```bash
    {RUN} ready
    ```

    Show each change in its order, with its decision, its `cost`'s `usd` and the others it `overlaps`,
    and how to land them: `/sdlc-factory:land`, from the main checkout, takes them as one batch in this
    order; only one it refuses is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`.
    Never start either yourself.

    '''
    out = t[t.index("## Out of scope"):]
    new = front+overview+step0+step1+step2+step3+step4+out
    p.write_text(new)
    print(len(new.encode()), len(front.encode()), len(step2.encode()))
    for n,s in dict(o=overview,s0=step0,s1=step1,s3=step3,s4=step4).items(): print(n,len(s.encode()))
    print([l for l in new.splitlines() if len(l)>100 and not l.startswith(("description","argument","uv","  - '")) and "uv run" not in l])
    PY
    python3 /tmp/skill_parts.py
    T="tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_prompts.py tests/test_stage_lifecycle.py"
    uv run --group dev pytest -q $T -k "skill or docs or guard or budget or every or documented or supervisor or orient or line or hold_rule" 2>&1 | tail -15
Exit: 0
Output:
    31347 4070 7796
    o 2926
    s0 3051
    s1 2901
    s3 8735
    s4 1502
    ["first build, and `verdicts` says which. On a diff that touches `[ui]`'s paths, `ui` and `ux` join; so", '> `Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)`', 'me`), typed
    ERROR: file or directory not found: tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_prompts.py t


    no tests ran in 0.00s

### Call 27

Command:
    cat > /tmp/fix.py <<'PY'
    from pathlib import Path
    p=Path("/tmp/skill_parts.py");t=p.read_text()
    def r(a,b):
        global t
        assert t.count(a)==1,a; t=t.replace(a,b)
    r('''**Once `start` gives `patch`,** a change at `stage: test` whose decision stands, or at
    `stage: shipped` that a train put back, read `patch-round.md`: it says how the patch round is shown,
    asked and run.
    ''','''**Once `start` gives `patch`** (a change at `stage: test` whose decision stands, or one a train put
    back), read `patch-round.md`: it says how the patch round is shown, asked and run.
    ''')
    r('''branch's `[ui]` (`ui`: `serve`, `shoot`, `paths` and `fixture`). The diff sets the depth after the
    first build, and `verdicts` says which. On a diff that touches `[ui]`'s paths, `ui` and `ux` join; so
    does `docs`, which joins on its own, whatever the reviewer lists say, when the diff could make a doc
    false.
    ''','''branch's `[ui]` (`ui`: `serve`, `shoot`, `paths` and `fixture`). The diff sets the depth after the
    first build, and `verdicts` says which. On a diff that touches `[ui]`'s paths, `ui` and `ux` join;
    so does `docs`, which joins on its own, whatever the reviewer lists say, when the diff could make a
    doc false.
    ''')
    r('''its JSON and take the next step for that change. A `note` in it is said to the person once, and stops
    nothing. A `problem` or a refusal is a stop, reported for that change alone.
    ''','''its JSON and take the next step for that change. A `note` in it is said to the person once, and
    stops nothing. A `problem` or a refusal is a stop, reported for that change alone.
    ''')
    r('''   **After every builder report,** from this step or a later one, snapshot what its build left, `<N>`
       being that report's round, so the next round's reviewers read what the rework changed:
    ''','''   **After every builder report,** from this step or a later one, snapshot what its build left,
       `<N>` being that report's round, so the next round's reviewers read what the rework changed:
    ''')
    p.write_text(t)
    PY
    python3 /tmp/fix.py && python3 /tmp/skill_parts.py | head -1
    cat > /tmp/side.py <<'PY'
    from pathlib import Path
    import subprocess
    B="plugins/factory/skills/build/"
    RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'
    def base(n): return subprocess.run(["git","show",f"HEAD:{B}{n}"],capture_output=True,encoding="utf-8",check=True).stdout
    D={}
    D["answers.md"]=f'''# Build — answers that change the run

    Read when the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade
    to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or `drop R<n>`; when
    they answer once the reading holds a `decision`; or when `verdicts` names `move`, `amend`,
    `rewrite`, `upgrade` or `spec`. Each adds to the step of `SKILL.md`'s loop it names.

    ## Answers to `decide`

    **A typed answer that needs clarifying.** When it leans on what the builder can't see (as *A
    clarified text* in `words.md` says), offer a clarified text in a second `AskUserQuestion` dialog:
    **record the clarified text**, its `preview` the ticked line with ` → decided: <the clarified text>`
    and `  - CLARIFIED FROM: <their words>` last in the line's indented run; **record my own words**, its
    `preview` the ticked line alone. A typed correction is shown again first, and a dismissed or empty
    answer records nothing. On the clarified option, `Edit` the line that way. Never clarify an answer
    the script matches by its words (`done`, `not needed`, `upgrade to Tier 2`, `move R<n> to
    Verification`, `drop R<n>`, an option chosen).

    **An answer after the decision.** Once the reading holds a `decision` (at `precheck`,
    `handback` or `done`), write no answer into `decisions.md` and run no `decided`: nothing would gate
    or review that build. Tell the person that `/sdlc-factory:decide <NNN>` records the line after
    handback, and that an ESCALATE goes back to build with `/sdlc-factory:build <NNN>`.

    **The answers below** are chosen, or typed. Write each into its line starting with exactly the words
    shown, and run no `decided` for it: the next `verdicts` names its step. Each is the person's alone,
    never an agent's question or your reading of it, and you never edit `spec.md` yourself.

    - **An answer that upgrades the change** to Tier 2: `→ decided: upgrade to Tier 2: <their words, if
      any>`, with no `decided` for any other line answered in the same dialog either. Only the person's
      answer upgrades a change.
    - **An answer that moves a requirement** the factory can't check: `→ decided: move R<n> to
      Verification: <their words, if any>`. Only the person's answer moves a requirement.
    - **An answer that adds a requirement:** `→ decided: add a requirement: <the requirement, in their
      words or the option's>`. Only the person's answer adds a requirement. Clarify only the requirement
      after those words.
    - **An answer that changes or drops a requirement.** `→ decided: change R<n> to: <the requirement,
      in their words or the option's>` or `→ decided: drop R<n>: <their reason, if any>`: clarify only
      the words after `change R<n> to:`, and never a `drop R<n>`. Only the person's answer changes or
      drops a requirement.

    ## The steps they lead to

    The script makes the one fixed edit each names, and commits nothing. A refusal is a stop for the
    change, reported. `<D>` is the `decision` the reading gives.

    - **`move`**: `moving`'s requirement goes to the spec's Verification.

      ```bash
      {RUN} move <NNN> && {RUN} agent <NNN> --task decided --decision <D>
      ```

    - **`amend`**: `amending`'s answer becomes the spec's next requirement.

      ```bash
      {RUN} amend <NNN> && {RUN} agent <NNN> --task decided --decision <D>
      ```

    - **`rewrite`**: `rewriting`'s requirement takes the person's words, or is struck.

      ```bash
      {RUN} rewrite <NNN> && {RUN} agent <NNN> --task decided --decision <D>
      ```

    - **`upgrade`**: this Tier 1 change becomes a Tier 2, once: there is no downgrade.

      ```bash
      {RUN} upgrade <NNN>
      ```

    - **`spec`**: go back to Step 1: `start` reports `upgraded`, and the spec-writer drafts the spec.
      Ask Step 2's question, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
      when `written` is true. Nothing builds on the spec before that yes. Then come back to the loop.
    '''
    D["hold.md"]=f'''# Build — a hold and its release

    Read when `start` gives a `hold`, or a `released` that isn't null, or when the person answers
    `hold.answer` or `hold.plain`. Its Step 0 adds to `SKILL.md`'s *What the change waits on*; its Step
    3 is what runs on the hold's answer.

    ## Step 0 — the hold

    `hold.answer` approves the run, or a seed's spec draft (`hold.approves`), to start once `hold.on` has
    landed; `hold.plain` approves nothing and asks again then. `start`'s question words both, and
    `hold.first` says whether the hold comes first.

    **A hold whose yes approved the run.** `start` gives such a change `released`.

    **With `released.starts` true, ask no question:** that yes approved this run, and nothing changed
    since. Spend it, then bring the change up to date:

    ```bash
    {RUN} hold <NNN> --release && \\
    {RUN} fresh <NNN>
    ```

    If either refuses, show the refusal, naming the change, and stop: the next `/sdlc-factory:build NNN`
    asks. Otherwise, with `released.approves` `spec`, run Step 1's spec-writer, and show its draft and
    ask Step 2's question as always: nothing builds on a spec the person hasn't read. With `build`, say
    `NNN-slug: <the changes> landed; starting the run the hold approved`, show the change and the run as
    Step 1 does, and go to Step 3 as after a yes without a spec draft.

    **With `released.starts` false and `released.why` saying only `still waits on`,** its yes still
    stands. Ask no question; report `NNN-slug: still held until <numbers> land, then its run starts`, and
    wait for them as after `hold.answer`, below.

    **With `released.starts` false for any other reason,** show each of `released.why`, naming the
    change, then go on with `SKILL.md`'s Step 0, from `fresh`, and ask `start`'s question. `start` has
    spent the earlier yes (`released.voided`, its stamp), so say so: this answer is the one that counts,
    and a no leaves nothing approved.

    ## Step 3 — on the hold's answer

    **On the hold's answer** (`hold.answer`, chosen or typed, or `hold.plain`, typed), open and hold the
    change, and start no agent yet. For a seed, run `open-seed` first, as `seed.md` says. With a spec
    draft, run `write-spec` and `stage <NNN> design`, as `SKILL.md`'s Step 3 says, and never `stage
    <NNN> build`. For a seed asked with `hold_only`, run neither: its spec is drafted once the hold is
    released. Then, on `hold.answer`:

    ```bash
    {RUN} hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>
    ```

    or, on `hold.plain`:

    ```bash
    {RUN} hold <NNN> --on <hold.on>
    ```

    `--on` takes `hold.on`'s numbers joined by commas. On a refusal, show it, and run `start` again for
    the question as it now stands.

    After `hold.plain`, report `NNN-slug: held until <numbers> land`, and that `/sdlc:status` and the
    board name `/sdlc-factory:build NNN`, which asks again, once they have. That ends the run for
    this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run
    starts`, and that it starts by itself only while this session stays open; if it ends first,
    `/sdlc-factory:build NNN` starts the approved run, with no question, once they have landed. Then wait
    for them, with `run_in_background` and `timeout: 7200000` (a background command is otherwise stopped
    after ten minutes):

    ```bash
    {RUN} hold <NNN> --wait
    ```

    When it exits, read the `released` it prints first. When its `why` still says only `still waits on`,
    run `hold <NNN> --wait` again, the same way, with no Step 0, no `fresh` and no question. Otherwise
    run Step 0 again for this change.
    '''
    D["park.md"]=f'''# Build — a park

    Read when `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or
    `verdicts` names `parked` or a `stop` whose `way` is `parked`. A park is a wait for a resource the
    host's check, or the machine's memory, says is held: no failure, and no reply. Its step 2 is the
    loop's, in `SKILL.md`'s Step 3.

    **On a rerun whose `start` gave a `parked` with `expired` true,** clear that park after the yes and
    before the first `verdicts`, so the build is gated again rather than stopped on the old deadline:

    ```bash
    {RUN} park <NNN> --clear
    ```

    A refusal is reported, and the run goes on to step 2, which reads the park as it stands.

    **A gate that prints `BUSY`, or an `agent` that prints `parked`:** go back to step 2.

    - **`parked`**: say what is held and by whom (`resource`, `holder`). Start no agent and run no gate:
      wait for the retry, with `run_in_background`, then go back to step 2.

      ```bash
      {RUN} park <NNN> --wait
      ```

    **A stop whose `way` is `parked`** is a park past its deadline: report it, naming the resource and
    its holder, and leave it. The person frees the resource and reruns `/sdlc-factory:build NNN`.
    '''
    D["patch-round.md"]=f'''# Build — a patch round

    Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision stands. It says
    how the patch round is shown, asked and run.

    ## A patch round — what a built change doesn't follow yet

    The landing never edits code, so a patch round builds what the change doesn't follow yet: an answer
    that changed after its last build, a line a landing review kept, or a small change the person wants.
    The decision and the stage stay as they are.

    Show the change's title, then each answer, kept line and carried fix as `start`'s `preview` words
    it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:

    > `Approve, on the full terms show the details prints? (yes / yes, <words> / show the details / no)`

    With `patch.words_required` its answers are `(yes, <words> / show the details / no)`: a plain yes
    builds nothing. After a
    yes with words, write them at the end of `decisions.md` (`Write` it with a `# Decisions` heading
    first when it doesn't exist) as `- [x] R<n> (person, patch): <their words, as they gave them>`,
    `<n>` one past the highest `R` there, and pass `--words R<n>`; without words, leave it out. The
    words never go on the command line, only their id. Then open the round (skip this when
    `patch.running` says one is open):

    ```bash
    {RUN} patch <NNN> --words <R1>
    ```

    On a refusal, show it and stop. Then take the round's steps, each named by its reading's `next`:

    ```bash
    {RUN} patch-verdicts <NNN>
    ```

    - `build`: `agent <NNN> --task patch`, in the background.
    - `gate`: `gate <NNN> --patch`, in the background.
    - `fix`: `agent <NNN> --task patch-fix`, in the background.
    - `review`: each role in `missing`, all together in the background,
      `agent <NNN> --task patch-review --role <role>`. No arbiter runs: a `CHANGES` stops the round, and
      the next patch round is offered them as kept lines.
    - `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
    - `done` or `stop`: record its end, then report it:

    ```bash
    {RUN} patch-verdicts <NNN> --record
    ```

    Report `NNN-slug: patch round <k> done, ready to land`, with whether a review read it, or the stop's
    why and `/sdlc-factory:build NNN` as the way on. Autopilot never opens or steps a patch round.
    '''
    D["rerun.md"]=f'''# Build — a restart, an upgraded run, a reask and Fable

    Read when the arguments hold `--model fable`, or `start` gives a `restart`, `upgraded`, `reask` or
    `fable`. Each section adds to the step of `SKILL.md` it names; its step 2 is the loop's, in
    `SKILL.md`'s Step 3.

    ## Step 0

    **Fable, on the person's word alone.** With `--model fable` among the arguments, run `start` with
    it, in Step 0 and in a seed's Step S4 in `seed.md` (`start <id> --for build --model fable`):

    ```bash
    {RUN} start <NNN> --for build --model fable
    ```

    On a refusal, show it and stop. On a `restart`, `start` offers Fable without the flag too, for Step
    2's `yes, on Fable`. Never pass the flag unasked, and never under autopilot.

    A `restart` is a change whose decision was ESCALATE going back to the builder; `upgraded`, a Tier 1
    run the person's answer made a Tier 2 part way; a `reask`, one paid session for each role whose reply
    still can't be read.

    ## Step 1

    With `upgraded`, show first, naming the change: that it was upgraded to Tier 2 before round `round`
    on the person's answer to `decision` (`answer`, word for word), and that the draft specifies the
    whole change, the build so far included.

    With a `restart`, show first, naming the change: the decision's first reason, its `## Reconsider
    the approach` section word for word (or that it has none), and the decisions still assumed in its
    `decisions.md`, with the defaults the approver settled named apart as its calls, never as
    assumed: the person may want to answer one before the rebuild.

    ## Step 3

    **After a yes that named Fable** (a question asked with `--model fable`, or `yes, on Fable` on a
    restart), record it first, before `restart`, `write-spec`, `stage` or `hold`; for a seed, right
    after `open-seed`, with the change's number:

    ```bash
    {RUN} fable <NNN>
    ```

    On a refusal, show it and stop. A plain `yes` runs no `fable`, and the run's builder stays on its
    configured model.

    On an upgraded run whose `verdicts` said `written` true (a rerun after the spec was copied), run
    only the moves still owed: no `write-spec`, `stage design` only while the change is at `stage:
    plan`, then `stage build`.

    With a `restart`, run `restart` in place of `write-spec` and the `stage` moves. When the yes came
    with words, first write them at the end of `decisions.md` (`Write` it with a `# Decisions` heading
    first when it doesn't exist) as `- [x] R<n> (person, restart): <their words, as they gave them>`,
    `<n>` one past the highest `R` there, and pass `--words R<n>`; without words, leave `--words` out.
    The words never go on the command line, only their id.

    ```bash
    {RUN} restart <NNN> --words <R1>
    ```

    Then go to step 2.

    **On a rerun whose `start` gave `reask`,** the yes approved asking each of its `roles` afresh: after
    the yes and before step 2, run one for each role, in the background, all together, then go to step 2
    once each has exited:

    ```bash
    {RUN} agent <NNN> --task reask --role <a role in reask>
    ```

    A refusal or a `problem` is reported, and step 2 reads the run as it stands. Never run a reask
    `start` didn't show.
    '''
    for n,s in D.items():
        Path(B+n).write_text(s); print(n,len(base(n).encode()),len(s.encode()))
    PY
    python3 /tmp/side.py
    T=(tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_prompts.py tests/test_stage_lifecycle.py)
    uv run --group dev pytest -q $T -k "skill or docs or guard or budget or every or documented or supervisor or orient or line or hold_rule or build or no_move" 2>&1 | tail -15
Exit: 0
Output:
    answers.md 7830 4316
    hold.md 6360 3802
    park.md 2388 1291
    patch-round.md 4907 2446
    rerun.md 5912 3321
                "go straight to S4",
                "`draft the spec now` (offered when `hold_only`): run S3, then S4 again",
                "run `open-seed` and `hold` only, with no `write-spec` and no `stage`",
                "for a Tier 2 with a spec draft also send the spec-writer",
                "With `hold_only` there is no spec draft to revise",
            ):
    >           assert words in build, words
    E           AssertionError: run `open-seed` and `hold` only, with no `write-spec` and no `stage`
    E           assert 'run `open-seed` and `hold` only, with no `write-spec` and no `stage`' in "--- name: build description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier... runs in its own. - Editin

    tests/test_factory_seed.py:1784: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets
    FAILED tests/test_factory_seed.py::test_build_and_intent_write_the_after_wait
    2 failed, 1018 passed, 496 deselected in 85.29s (0:01:25)

### Call 28

Command:
    sed -n 1770,1800p tests/test_factory_seed.py; git grep -n "seed.md\|_as_run()\|skills.*build" tests/test_factory_seed.py tests/test_nits.py tests/test_land.py tests/test_autopilot.py tests/test_findings.py tests/test_host_cases.py tests/test_harness.py | head -20; sed -n 2470,2530p tests/test_factory_seed.py; tail -60 tests/test_factory_seed.py | head -60; grep -n "offered_nits\|notes_failed" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        files += [p for p in agents.glob("*.md") if p.name != "spec-writer.md"]
        assert agents / "builder.md" in files
        files += [p for p in (ROOT / "scripts").rglob("*.py") if p not in NOTES_CODE]
        files += [p for p in FACTORY_PY.parent.glob("*.py") if p not in NOTES_CODE]
        assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
        assert ROOT / "scripts" / "board.py" in files and ROOT / "scripts" / "retro.py" in files
        assert ROOT / "scripts" / "trackers" / "github.py" in files
        named = [p.name for p in files if NOTES_RE.search(p.read_text(encoding="utf-8"))]
        assert named == []
        for path, allowed in NOTES_CODE.items():
            users = _names_notes(path)
            assert users and users <= allowed, (path.name, users - allowed)
    12096:def offered_nits(
    12132:    """The spec prompt's `nits` part for `offered_nits()`, a space before it, each nit as
    12138:    nits, why = offered_nits(main, base, texts, exclude)
    12199:    `commands.worktree_setup` is named, never run. The register is never edited. Its `offered_nits`
    12200:    are the open nits on the paths the entries name, the group's own left out (`offered_nits()`,
    12297:    offered, why_offered = offered_nits(main, _base(main), [text], ids)
    12305:        offered_nits=offered, notes=_notes(notes, notes.relative_to(main).as_posix()),
    13076:            out["notes_failed"] = failed

### Call 29

Command:
    cat > /tmp/side2.py <<'PY'
    from pathlib import Path
    exec(Path("/tmp/side.py").read_text().split("D={}")[0])
    D={}
    D["seed.md"]=f'''# Build — a seed group

    Read when the arguments are one or more register ids (`YYYY-MM-DD-N`) rather than a change. Its
    first section takes the place of `SKILL.md`'s Steps 0 and 1; Step 2's question is `SKILL.md`'s, and
    its answers for a seed are *The seed's answers*, below; its last section opens the change at the
    start of Step 3.

    ## A seed — opened and built behind the one question

    The ids are one group, opened as one change. The first is its lead: `<folder>` below is
    `.sdlc/reports/seeds/<id>/`, which holds the whole group's drafts and ignores itself, and every
    command after `seed` takes the lead alone (`<id>`). The path makes no worktree, branch, issue,
    commit or number before the yes: `open-seed` does all of that after it. There is no `fresh`: the
    spec is drafted in the main checkout, on the base branch.

    **S1. Prepare it** (mechanical, no confirmation needed):

    ```bash
    {RUN} config && \\
    {RUN} seed <id> [<id> …]
    ```

    **If there are refusals, show them and stop.** Show each of `warnings`. The entries' text is in
    `<folder>/entry.md`.

    **S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read
    `<folder>/entry.md` and the code it names, the process doc's tier table (propose the tier, and say
    why in a sentence), and, with `outcomes`, the product doc, to propose `serves:`, `- **Moves O<n>:**`
    lines included. For a group, one Problem covers every entry.

    `Write` it to `<folder>/intent.md`, in the intent template's shape (`intent_template`): frontmatter
    with `id: NNN`, kept as it is until `new` claims a number, `slug:`, `tier:`, `stage: plan`,
    `depends_on:` (`seed`'s `depends_on`, as given, `[<n>, <m>]`, left empty for none: never work the
    numbers out yourself), `serves:` (only with a product doc), and `origin:`, `idea:` (bare for one,
    `[<a>, <b>]` for several, left empty for none), `closes:` and `fixes:` from `seed`'s fields; then
    `# NNN — <title>`, `## Problem`, `## Outcome`, `## Adds or removes` (what it adds, and whether
    removing something underneath would do instead), and for a Tier 1 `## Approach`, every section
    filled.

    With `nits`, a Tier 1's Approach holds a `Nits taken in: <id>, <id>.` line naming every one, and a
    Tier 2's Problem names each nit id. Beyond the group's, take in only those `seed`'s `offered_nits`
    names, on that same line: for a Tier 1, those of cost `S` or of the change's own theme whose path
    the change will edit; for a Tier 2, none, since the spec-writer is offered them.

    **The design notes.** `seed` starts `<folder>/notes.md` from the notes filed with the seeds: with
    `notes.exists`, `Read` it before drafting the intent. The line under each heading says whose word it
    is, a discussion with the person or a supervisor's reading, and stays as it is. When the seed was
    discussed with the person beyond what its entry and those notes say, add that before S3 and S4, in
    prose, under a heading and the line `> From a discussion with the person on <today's date>.`: the
    decisions and why, the options turned down and why, examples, and the person's words where they
    matter. The intent holds the conclusions; the notes hold what the spec-writer would otherwise never
    see. A seed with nothing filed and nothing discussed has none.

    **S3. For a Tier 2, draft the spec**, in the background, and end the turn
    (`<id>: spec-writer started`):

    ```bash
    {RUN} agent <id> --task spec
    ```

    When it exits, check the draft, in `<folder>/runs/`, as Step 1 does, with `--recheck` once.

    **A Tier 2 that waits skips S3.** When `seed`'s `depends_on` is non-empty and the group holds no
    nit, go straight to S4: its question offers the hold, and the spec is drafted when the hold is
    released, so it never goes stale behind the wait. A group with a nit runs S3 as usual.

    **S4. Ask for the run:**

    ```bash
    {RUN} start <id> --for build
    ```

    On refusals, show them and stop. Its one write is `<folder>/shown`, the hashes of what it showed:
    `open-seed` refuses when any changed after it. Then show, naming the seeds: the draft intent, its
    `serves:` and `origin:` lines each with where it came from in a comment
    (`serves: [O3]  # proposed from <id>: O3 (Few stops)`, `origin: self  # proposed from <id>` or
    `# inferred`); with `notes.exists`, the design notes whole, each part named by its own source line;
    for a Tier 2 with a spec draft, the draft and its questions. Say that the only spend so far is the
    spec-writer's run, or none with `hold_only`, and that nothing exists yet but the seed folder. Then
    ask Step 2's question.

    **The seed's answers.**

    - `edit the intent`: take the person's words, rewrite `<folder>/intent.md`, and for a Tier 2 with a
      spec draft also send the spec-writer the change, as a revision, with the words `the intent was
      edited: <their words>`; then run S4 again. It may correct `<folder>/notes.md` too, as the person
      says, and then the revision's words add `; the design notes were corrected: <what changed>`. With
      `hold_only` there is no spec draft to revise, and no spec-writer runs.
    - `revise a requirement`: as Step 2 says, with the line in `<folder>/decisions.md`.
    - `change the tier`: edit `tier:`, adding or removing the Approach; going to Tier 2 runs S3, going to
      Tier 1 leaves the spec draft unused; then S4 again.
    - `draft the spec now` (offered when `hold_only`): run S3, then S4 again.

    The draft `intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this
    session writes before the yes, all in the seed folder, each deciding nothing. **A no** (a dismissed
    dialog, a typed no, or `no` on a Tier 1) removes the seed folder and nothing else; the seed and the
    notes filed with it stay:

    ```bash
    {RUN} seed <id> --discard
    ```

    ## Step 3 — open the change

    **For a seed, first open the change** the yes approved, with `run_in_background`, since the repo's
    `commands.worktree_setup`, which it runs when the question named it, can take minutes:

    ```bash
    {RUN} open-seed <id>
    ```

    When it refuses, show the refusal and stop. Otherwise show the setup's result, and a failed one
    (`setup_ok` false) with its exit and output, then carry on; a failed `sync` and any `notes_failed`
    are reported, not a stop either. A stop part way is finished by running it again. From here the
    change is `<NNN>`, `change`'s number: carry on with `SKILL.md`'s Step 3, from its spec draft's
    `write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s
    `head` as every `verdicts`'s `--head`, and with the yes's words, if any, written into the change's
    `decisions.md` now.
    '''
    D["words.md"]=f'''# Build — the person's words

    Read when the person gives words for a change at `stage: build` that answer no question asked,
    answers a finding, or says something about the queue (an instruction, its rank, name or check, or
    that it is done).

    ## Words for a running change

    When the person gives words for a change at `stage: build` that answer no question you asked
    them (*keep the screen in this change, build it in mock mode*), they are a direction. `Write`
    them, as they gave them, on one line, to that change's `.sdlc/work/NNN-slug/runs/tell.md`, then
    have the script write them into its ledger, as `- [x] R<n> (person, direction): <their words>`:

    ```bash
    {RUN} tell <NNN> --to direction
    ```

    Never `Edit` `decisions.md` for a direction. Say back which change the words are for, the `words`
    the script reports it wrote, exactly, and that they reach its builder at its next step. When their
    words don't name the change and more than one is building, ask which first. Never put the words on a
    command line, never record words they neither gave nor approved as shown, and never add your own
    reading of them unasked. A refusal from `tell` is reported. At `stage: test` write none: point them
    to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.

    **A clarified text.** The builder reads a direction with none of your context. When the person's
    words lean on what it can't see (a rendering shown in chat, an earlier `R<n>` they change without
    naming it, a "this" or "the tighter version" nothing in `decisions.md` points to), offer a
    clarified text in their place; otherwise record their words as given. The clarified text stands
    alone: it names the `R<n>` or requirement it replaces or builds on, and says what a rendering it
    refers to looks like. Ask in an `AskUserQuestion` dialog whose options record either text, each
    with the exact lines it records as its `preview`:

    - **record the clarified text**: `- [x] R<n> (person, direction): <the clarified text>`, then
      `  - CLARIFIED FROM: <their words>` under it;
    - **record my own words**: the plain line.

    A typed answer is a correction: show the corrected text in a new dialog of the same shape, and
    record nothing until a record option is chosen. A dismissed or empty answer records nothing; say
    so. On the clarified option, `Write` the approved text to `runs/tell.md` and their words, as they
    gave them, on one line, to `.sdlc/work/NNN-slug/runs/tell-from.md`, then run:

    ```bash
    {RUN} tell <NNN> --to direction --clarified
    ```

    Say back the `words` and `clarified_from` it reports, exactly.

    ## A finding's answer

    When the person answers a finding while the change is at `stage: build`, `Write` their words, as
    they gave them, to `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:

    ```bash
    {RUN} tell <NNN> --to <D>
    ```

    Show the person the `words` it reports it wrote, exactly. An answer that needs a sentence of context
    to stand alone gets *A clarified text*, above: its options preview the ticked line, with
    `  - CLARIFIED FROM: <their words>` last in the finding's indented lines, and it is recorded with
    `tell <NNN> --to <D> --clarified`.

    ## Words about the queue

    When the person tells you something about the queue rather than one running change (*hold 431
    until we've read 430's design*, *land 430 alone first*), it is an instruction: a line of the
    supervisor ledger, which outlives this session's context. So is a word on a line already there: its
    rank, its name, how to check it, or that it is done.

    `Read` `${{CLAUDE_PLUGIN_ROOT}}/skills/instruct/SKILL.md` whole and follow it in place, from its Step
    0, its question included: never send the person off to type the command, and never record a line, or
    a change to one, that they haven't seen as it will be recorded and said yes to. Where it has a hold
    or a direction recorded first, record it here, by this skill's own rules: `hold.md`, or *Words for a
    running change*, above.

    Read the open lines, ranked first, with:

    ```bash
    {RUN} instruct --list
    ```

    A `stale` line names a `lands:` change that was dropped: ask the person whether to close it, as that
    skill asks.
    '''
    for n,s in D.items():
        Path(B+n).write_text(s); print(n,len(base(n).encode()),len(s.encode()))
    p=Path(B+"hold.md");t=p.read_text()
    a='''<NNN> build`. For a seed asked with `hold_only`, run neither: its spec is drafted once the hold is
    released. Then, on `hold.answer`:'''
    assert a in t
    p.write_text(t.replace(a,'''<NNN> build`. For a seed asked with `hold_only`, run `open-seed` and `hold` only, with no
    `write-spec` and no `stage`: its spec is drafted once the hold is released. Then, on `hold.answer`:'''))
    PY
    python3 /tmp/side2.py; wc -c plugins/factory/skills/build/*.md
    T=(tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_prompts.py tests/test_stage_lifecycle.py)
    uv run --group dev pytest -q $T -k "skill or docs or guard or budget or every or documented or supervisor or orient or line or hold_rule or build or no_move" 2>&1 | tail -15
Exit: 0
Output:
        3321 plugins/factory/skills/build/rerun.md
        6895 plugins/factory/skills/build/seed.md
       31327 plugins/factory/skills/build/SKILL.md
        4355 plugins/factory/skills/build/words.md
       57810 total
    ........................................................................ [ 14%]
    ........................................................................ [ 21%]
    ........................................................................ [ 28%]
    ........................................................................ [ 35%]
    ........................................................................ [ 42%]
    ........................................................................ [ 49%]
    ........................................................................ [ 56%]
    ........................................................................ [ 63%]
    ........................................................................ [ 70%]
    ........................................................................ [ 77%]
    ........................................................................ [ 84%]
    ........................................................................ [ 91%]
    ........................................................................ [ 98%]
    ............                                                             [100%]
    1020 passed, 496 deselected in 84.84s (0:01:24)

### Call 30

Command:
    git grep -nE "The depth is set by the diff|UI reviewers join on|gate is the script's|A busy gate|Where every builder report goes|Under the factory, the plan|order of picks|One change or several|Landing now or waiting|Noise to filter|Status is one input|Counted and read|Standing instructions" -- ':!.sdlc/work' ':!.sdlc/retros' ':!CHANGELOG.md' | cut -c1-220; git grep -nE "build skill('s)? (says|names|reads|keeps|[*])|build skill" -- docs AGENTS.md plugins/factory/README.md plugins/factory/skills/autopilot plugins/factory/skills/instruct plugins/factory/skills/decide plugins/factory/skills/land plugins/factory/scripts plugins/factory/prompts | cut -c1-260; git grep -n "508\b" -- docs AGENTS.md | cut -c1-200
Exit: 0
Output:
    plugins/factory/prompts/orienting.md:34:context summary. They hold the order of picks, and *Landing now, or waiting*, which says whether a
    skills/status/SKILL.md:137:the steps from Step 3's order of picks: unpushed work, a `priority high` line, a due release, retro,
    skills/status/SKILL.md:230:**The order of picks** sets the steps' order. Take every pick that applies, not only the first: one
    skills/status/factory.md:4:> factory's changes need. `SKILL.md`'s Step 3 keeps the layout and the order of picks; this fills
    tests/test_factory_agent.py:712:    """140 R9: every reviewer and the arbiter is told the gate is the script's, where its record
    AGENTS.md:141:is those two, run through `sdlc.py` by its build skill before the spec-writer drafts, and
    docs/FEATURES.md:91:- **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `precheck` is running
    plugins/factory/README.md:1471:gate; two more a round with `[ui]` set), and the build skill shows the number before you approve
    plugins/factory/README.md:1488:subprocess of `factory.py`: `verdicts`' next step, through the same commands the build skill runs
    plugins/factory/README.md:1659:(`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a
    plugins/factory/scripts/factory.py:7389:# Where the build skill puts the person's words for `tell`, with `Write`: never on a command line.
    plugins/factory/scripts/factory.py:7979:# person's yes to the build skill's question (`start`'s `patch`, R9): the builder resumed on the
    plugins/factory/scripts/factory.py:7990:# The person's words for a patch round, written by the build skill after the yes (R10).
    plugins/factory/scripts/factory.py:9520:    the README's *Decisions* and the build skill's `decide` step say."""
    plugins/factory/scripts/factory.py:10797:    `verdicts` for it, as the build skill's Step 0 does."""
    plugins/factory/scripts/holding.py:11:type the hold. The full rule is `waits_on()`'s docstring, where the build skill and the factory
    plugins/factory/scripts/holding.py:734:    `start`'s `released`, the reading the build skill acts on, or `released: null` when the
    plugins/factory/scripts/patch_round.py:4:by the person's yes to the build skill's question: `start` offers it (`patch_offer()`, its question
    plugins/factory/scripts/patch_round.py:256:    """The build skill's question for a patch round (R9), worded by the script."""
    plugins/factory/skills/instruct/SKILL.md:88:This skill runs none of them. In a session running the build skill, that skill records the hold or

### Call 31

Command:
    git diff plugins/factory/skills/build/SKILL.md | grep '^+' | cut -c2- | head -330 | tail -230 >/dev/null; git diff --stat; sed -n 42,215p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    > `⚠ No gate configured: nothing checks a build before its reviewers read it.`
    > `Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)`

    `start`'s `details` are the full terms the yes approves, whether or not the person opens them:
    the long question, worded by the script as before, up to its answers. Its fullest form without a
    spec draft, each clause there only when the base branch's config names what it says (a
    `[commands] check`, `[review] sensitive` paths, a `[ui]` with `serve`, `shoot` and `paths`):

    > `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
    > runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    > <rounds> rounds (or <light reviewers> in up to <light rounds>, plus one docs-only round when the
    > last keeps only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui
    > paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each round's findings, the
    > approver decides, its acceptance checks run before stage: test when every command is on the
    > read-only list, at most <max_runs> agent runs, agents in <mode>, all left uncommitted at stage:
    > test?`

    With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
    requirement` too; with a `restart`, it sends the change back and names the archive and the round.
    For a seed group it opens the change first, every id, its tier, what it serves and where it came

### Call 32

Command:
    sed -n 1462,1476p plugins/factory/README.md; grep -n "^def build_preview\|^def build_question\|^def build_short\|^def ask_fields\|max_runs" plugins/factory/scripts/factory.py | head -40; awk '/^def build_preview/{f=1} f{print} /^def /&&f&&!/build_preview/{exit}' plugins/factory/scripts/factory.py | head -110
Exit: 0
Output:
            lines.append(
                f"Restart: decision.md kept as {restart['archive']}; the builder rebuilds from round "
                f"{restart['round']}"
            )
        if reask := start.get(REASK):
            lines += [
                f"Reask: {who}, round {reask['round']}: one fresh session, a paid run"
                for who in reask_roles(reask)
            ]
        if upgraded := start.get("upgraded"):
            lines.append(
                f"Upgraded: before round {upgraded['round']}, on {upgraded['decision']}: "
                f"{upgraded['answer']}"
            )
            lines += (spec or "").splitlines()
        cut = _preview_cut("\n".join(lines), None)
        return f"{cut}\n{note}" if note else cut


    def on_fable(start: dict) -> list[str]:

### Call 33

Command:
    sed -n 10780,10800p plugins/factory/scripts/factory.py; grep -n "Before the slow gate\|\"written\"\|words_required\|\"running\"" plugins/factory/scripts/factory.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/run_state.py | head -20; cat plugins/factory/skills/build/hold.md | sed -n 1,50p; sed -n 290,480p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
         Never write the evidence or the verdict yourself, and never move a verdict to the first line:
         a second mend in a round is refused. A stop whose `way` is `reask` needs a paid session, which
         only a rerun's yes approves (`rerun.md`). This run never does: report it and leave it.

         Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
         cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.

    ## Step 4 — Report it ready to land

    Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
    then what the person needs to land it:

    - the decision's first reason, the depth and rounds it took, and its acceptance checks as
      `precheck` left them;
    - the decisions they made during the run, and the defaults still assumed, by id, with what the build
      rests on (one marked `→ superseded by D<m>` is no assumption), which `/sdlc-factory:decide <NNN>`
      asks one at a time; the ones the approver settled apart, as its calls, never the person's;
    - what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and the
      `cost` that `stage <NNN> test` printed, an API-equivalent figure, not a bill.

### Call 34

Command:
    cat > /tmp/f2.py <<'PY'
    from pathlib import Path
    def sub(f,a,b):
        p=Path(f);t=p.read_text();assert t.count(a)==1,(f,a);p.write_text(t.replace(a,b))
    S="plugins/factory/skills/build/SKILL.md"
    sub(S,'''commits behind `<base>`. The run itself is `start`'s `preview` and `details`, in its words. Say that
    it writes the code and this change's folder, and commits nothing.
    ''','''commits behind `<base>`. Then the run, as `start`'s `preview` prints it. Say that it writes the code
    and this change's folder, and commits nothing.
    ''')
    sub(S,'''then run the approver, who writes `decision.md`. After rounds that ran out (`exhausted`), only
         an ESCALATE with a `## Reconsider the approach` section passes the next call. The person's
         steps the builder named (`person`) stop nothing: the landing shows them.
    ''','''then run the approver, whose reply is `decision.md`. With `exhausted` true, only an ESCALATE
         with a `## Reconsider the approach` section passes the next call. The person's steps the
         builder named (`person`) stop nothing: the landing shows them.
    ''')
    sub("plugins/factory/README.md",'''instructions, where things stand, and what's next for you. A context summary cuts a skill's text, so the one hook in
    the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's start after a summary
    (the `compact` matcher): it prints the file whole,''','''instructions, where things stand, and what's next for you. A context summary cuts a skill's text, so
    the one hook in the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's
    start after a summary (the `compact` matcher): it prints the file whole,''')
    import subprocess
    b=Path("plugins/factory/skills/build"); size=sum(p.stat().st_size for p in b.glob("*.md")); sk=(b/"SKILL.md").stat().st_size
    ori=Path("plugins/factory/prompts/orienting.md").stat().st_size
    print(size,sk,ori)
    T="tests/test_skills.py"
    sub(T,"    cut left ORIENT_NEW and BUILD_NEW.\"\"\"",f"    cut left {ori:,} and {size:,}.\"\"\"")
    sub(T,"# 552 R1, R2: the most bytes the supervisor's own prompt, and the build skill's files together, take.","# 552 R1, R2: the most bytes `orienting.md`, and the build skill's eight files together, may take.")
    sub(T,'"sdlc-factory:build": 51_000,',f'"sdlc-factory:build": {-(-sk//500)*500:_},')
    PY
    python3 /tmp/f2.py; git diff tests | grep '^-'; uv run --group dev ruff check . ; uv run --group dev ruff format --check .
    cat > .sdlc/work/552-cut-supervisor-prose/checks.md <<'E'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## Tests only tightened

    R7: no test file but `tests/test_skills.py` is touched, and no line of it is removed but the
    `FACTORY_BUDGETS` one. Only an edit to this change's own tests could fail it.

    ```sh
    test -n "$SDLC_BASE" || exit 1
    git diff --name-only "$SDLC_BASE" -- tests | grep -vx tests/test_skills.py | grep -c . | grep -qx 0 || exit 1
    git ls-files --others --exclude-standard -- tests | grep -c . | grep -qx 0 || exit 1
    git diff -U0 "$SDLC_BASE" -- tests/test_skills.py | grep '^-' | grep -v '^--- ' | grep -v '^-FACTORY_BUDGETS = ' | grep -c . | grep -qx 0
    ```

    ## Orienting keeps its reads and its pointer

    R8: the four reads that start an update, and the layout's two files found through `sdlc-path`. The
    file is prose, so only a rewrite could drop one.

    ```sh
    f=plugins/factory/prompts/orienting.md
    for words in 'sdlc.py status' 'factory.py sweep' 'factory.py train' 'factory.py instruct --list' \
      'factory.py sdlc-path' 'skills/status/SKILL.md' 'skills/status/factory.md'; do
      grep -qF "$words" "$f" || { echo "gone: $words"; exit 1; }
    done
    ```

    ## Orienting's weighing is gone

    R9: none of the six sections is back. Only a revert would bring one.

    ```sh
    f=plugins/factory/prompts/orienting.md
    test -f "$f" || exit 1
    grep -cE '^#+ (The order of picks|One change or several|Landing now or waiting|Noise to filter|Status is one input|Claude Code.s own features)' "$f" | grep -qx 0
    ```

    ## The docs say what orienting holds

    R10: neither doc says the file weighs one change or several, and each still describes it. The lines
    are joined first, so a rewrap can't hide the words.

    ```sh
    for f in plugins/factory/README.md docs/FEATURES.md; do
      tr -s '[:space:]' ' ' < "$f" | grep -cF 'one change or several' | grep -qx 0 || { echo "$f"; exit 1; }
      grep -qF 'prompts/orienting.md' "$f" || exit 1
    done
    ```

    ## Prose alone

    R11: no script, and neither the status skill nor the land skill, is touched.

    ```sh
    test -n "$SDLC_BASE" || exit 1
    git diff --quiet "$SDLC_BASE" -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land || exit 1
    git ls-files --others --exclude-standard -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land | grep -c . | grep -qx 0
    ```
    E
    uv run --quiet --script scripts/sdlc.py checks 552 | tail -8; uv run --quiet --script scripts/sdlc.py accept 552 | grep -E '"(name|passed|exit|output)"|problems'
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
          "passed": true,
          "output": ""
          "name": "Orienting's weighing is gone",
          "exit": 0,
          "passed": true,
          "output": ""
          "name": "The docs say what orienting holds",
          "exit": 0,
          "passed": true,
          "output": ""
          "name": "Prose alone",
          "exit": 0,
          "passed": true,
          "output": ""
      "passed": true,
      "problems": [],
    ........................................................................ [ 93%]
    ..........................................                               [100%]
    618 passed in 18.56s
    [This command modified 2 files you've previously read: tests/test_skills.py, plugins/factory/skills/build/SKILL.md. Call Read before editing.]

### Call 35

Command:
    cat > /tmp/f3.py <<'PY'
    from pathlib import Path
    p=Path("tests/test_skills.py");t=p.read_text()
    a="# 508 R8: each ceiling in bytes, the size the split left rounded up to the next 500.\n"
    assert t.count(a)==1
    p.write_text(t.replace(a,a+"# 552 R3: build's came down from 51,000 when its prose was cut to 31,294 bytes.\n"))
    PY
    python3 /tmp/f3.py
    W=$PWD; D=$(mktemp -d)/copy; rsync -a --exclude .git --exclude .venv ./ $D/
    cat > /tmp/breaks.py <<'PY'
    import subprocess,sys
    from pathlib import Path
    W,D=Path(sys.argv[1]),Path(sys.argv[2])
    B="plugins/factory/skills/build/"
    def base(f): return subprocess.run(["git","-C",W,"show",f"HEAD:{f}"],capture_output=True,encoding="utf-8",check=True).stdout
    def go(what,f,new,test):
        p=D/f; old=p.read_text(); assert new(old)!=old,what
        p.write_text(new(old))
        r=subprocess.run([W/".venv/bin/python","-m","pytest","-q","-p","no:cacheprovider","tests/test_skills.py::"+test],cwd=D,capture_output=True,text=True)
        e=[l[:170] for l in r.stdout.splitlines() if l.startswith("E  ")][:1]
        p.write_text(old)
        g=subprocess.run([W/".venv/bin/python","-m","pytest","-q","-p","no:cacheprovider","tests/test_skills.py::"+test],cwd=D,capture_output=True,text=True)
        print(what,"| broken exit",r.returncode,e,"| restored exit",g.returncode)
    BUD="test_the_supervisor_s_prose_stays_under_its_budgets"
    G="test_the_build_skill_keeps_its_guards"; C="test_the_build_skill_runs_the_same_commands"
    O="plugins/factory/prompts/orienting.md"
    go("R1",O,lambda t:base(O),BUD)
    go("R2",B+"seed.md",lambda t:base(B+"seed.md"),BUD)
    go("R3",B+"SKILL.md",lambda t:base(B+"SKILL.md"),"test_the_factory_build_and_land_skills_stay_under_their_budgets")
    go("R4",B+"rerun.md",lambda t:t.replace("Never run a reask\n`start` didn't show.",""),G)
    go("R5",B+"SKILL.md",lambda t:t.replace("factory.py snapshot <NNN> --round <N>\n","factory.py snapshot <NNN>\n"),C)
    go("R6",B+"SKILL.md",lambda t:t.replace("**Once `start` gives `patch`**","**When it is needed**"),G)
    PY
    uv run --group dev python /tmp/breaks.py $W $D; git status --short
Exit: 0
Output:
    R1 | broken exit 4 ["E   subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/tmp.NqOEGsfg0v/copy', 'ls-files', '--cached', '--other"] | restored exit 4
    R2 | broken exit 4 ["E   subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/tmp.NqOEGsfg0v/copy', 'ls-files', '--cached', '--other"] | restored exit 4
    R3 | broken exit 4 ["E   subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/tmp.NqOEGsfg0v/copy', 'ls-files', '--cached', '--other"] | restored exit 4
    R4 | broken exit 4 ["E   subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/tmp.NqOEGsfg0v/copy', 'ls-files', '--cached', '--other"] | restored exit 4
    R5 | broken exit 4 ["E   subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/tmp.NqOEGsfg0v/copy', 'ls-files', '--cached', '--other"] | restored exit 4
    R6 | broken exit 4 ["E   subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/tmp.NqOEGsfg0v/copy', 'ls-files', '--cached', '--other"] | restored exit 4
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/build/hold.md
     M plugins/factory/skills/build/park.md
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/build/rerun.md
     M plugins/factory/skills/build/seed.md
     M plugins/factory/skills/build/words.md
     M tests/test_skills.py
    ?? .sdlc/work/552-cut-supervisor-prose/

### Call 36

Command:
    D=$(ls -d <tmp>/tmp.NqOEGsfg0v/copy); git -C $D init -q && uv run --group dev python /tmp/breaks.py $PWD $D
Exit: 0
Output:
    R1 | broken exit 1 ['E       AssertionError: orienting.md is 12509 bytes'] | restored exit 0
    R2 | broken exit 1 ["E       AssertionError: the build skill's files are 62879 bytes"] | restored exit 0
    R3 | broken exit 1 ["E           AssertionError: sdlc-factory:build's SKILL.md is 50976 bytes, past its 31500"] | restored exit 0
    R4 | broken exit 1 ['E       AssertionError: ["rerun.md: Never run a reask `start` didn\'t show."]'] | restored exit 0
    R5 | broken exit 1 ["E       AssertionError: {'snapshot <NNN>', 'snapshot <NNN> --round <N>'}"] | restored exit 0
    R6 | broken exit 1 ["E       AssertionError: ['SKILL.md: Once `start` gives `patch`']"] | restored exit 0

### Call 37

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 552 2>&1 | tail -40
Exit: 0
Output:
    ....................................................                     [100%]
    =================================== FAILURES ===================================
    _________________________ test_every_key_has_a_reader __________________________
    [gw6] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose/.venv/bin/python

        def test_every_key_has_a_reader() -> None:
            """Each key the config holds is read by some command or skill: one the scan can't find would
            read as unused, a retire candidate, while the code still reads it."""
            readers = sdlc.retro._key_readers(True)
            keys = {f"{s}.{k}" for s, ks in sdlc.CONFIG_KEYS.items() for k in ks} - set(sdlc.RETIRED_KEYS)
    >       assert sorted(k for k in keys if not readers.get(k)) == []
    E       AssertionError: assert ['commands.round_check'] == []
    E
    E         Left contains one more item: 'commands.round_check'
    E         Use -v to get more diff

    tests/test_surface.py:417: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_surface.py::test_every_key_has_a_reader - AssertionError: a...
    1 failed, 9086 passed, 109 skipped in 681.99s (0:11:21)

### Call 38

Command:
    grep -n "def _key_readers" -A45 scripts/retro.py | head -70
    cat > /tmp/f4.py <<'PY'
    from pathlib import Path
    p=Path("plugins/factory/skills/build/SKILL.md");t=p.read_text()
    a="   - **`gate`**: start no reviewer until `verdicts` says `review`.\n"
    assert t.count(a)==1
    p.write_text(t.replace(a,"   - **`gate`**: the base branch's `commands.round_check`, else its `commands.check`, runs on the\n     build. Start no reviewer until `verdicts` says `review`.\n"))
    PY
    python3 /tmp/f4.py; wc -c plugins/factory/skills/build/SKILL.md; cat plugins/factory/skills/build/*.md | wc -c
    uv run --group dev pytest -q tests/test_surface.py tests/test_skills.py tests/test_feature_map.py 2>&1 | tail -4
Exit: 0
Output:
    4348-        for path in sorted(folder.glob("*.md")):
    4349-            for key in named.findall(path.read_text(encoding="utf-8")):
    4350-                found.setdefault(key, set()).add(("skill", skill))
    4351-    _READERS[cache] = found, read_on
    4352-    return _READERS[cache]
    4353-
    4354-
    4355-def _keys_set(home: Path, ref: str | None) -> set[str] | None:
    4356-    """The `section.key`s the config at `ref` sets itself, read raw, never merged over the
    4357-    defaults; None with no ref to read."""
    4358-    if not ref:
    4359-        return None
    4360-    text = sdlc._git(home, "show", f"{ref}:{sdlc.HOST_DIR}/config.toml")
    4361-    try:
       31387 plugins/factory/skills/build/SKILL.md
       57870
    ........................................................................ [ 86%]
    ........................................................................ [ 96%]
    .....................                                                    [100%]
    669 passed in 28.92s

### Call 39

Command:
    cat > /tmp/f5.py <<'PY'
    from pathlib import Path
    def sub(f,a,b):
        p=Path(f);t=p.read_text();assert t.count(a)==1,(f,a);p.write_text(t.replace(a,b))
    T="tests/test_skills.py"
    sub(T,"cut left 2,521 and 57,777.","cut left 2,521 and 57,870.")
    sub(T,"cut to 31,294 bytes.","cut to 31,387 bytes.")
    P=".sdlc/work/552-cut-supervisor-prose/plan.md"
    sub(P,"  (12,509 at the base).","  (12,509 at the base). Built: 2,521.")
    sub(P,"cut in place. The\n  frontmatter and Step 2 aren't touched.","cut in place. The\n  frontmatter and Step 2 aren't touched. Built: 31,387 bytes, from 50,976; the eight files together\n  57,870, from 96,029.")
    sub(P,"- `tests/test_skills.py`: three new tests and one changed line, the `FACTORY_BUDGETS` one.","- `tests/test_skills.py`: three new tests and one changed line, the `FACTORY_BUDGETS` one (31,500).")
    sub(P,"look for in the side files.\n","look for in the side files. The full run found one more: the skill is the only reader\n`tests/test_surface.py` finds of `commands.round_check`, so the `gate` step names it.\n")
    PY
    python3 /tmp/f5.py; cat check.sh | grep -v '^#'; git grep -nE "51[,_]000|12,509|50,976" -- docs AGENTS.md plugins README.md tests | head
    B=$(git rev-parse HEAD); python3 - <<'PY'
    import subprocess
    f="plugins/factory/skills/build/SKILL.md"
    o=subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout; n=open(f,encoding="utf-8").read()
    c=lambda t:t[t.index("## Step 2 — WAIT"):t.index("## Step 3 — Run it")]
    h=lambda t:t[:t.index("# Factory build")]
    print("step2 same",c(o)==c(n),"frontmatter same",h(o)==h(n))
    PY
Exit: 0
Output:
      if [ ! -d "$SDLC_SCRATCH" ] || [ ! -w "$SDLC_SCRATCH" ]; then
        echo "SDLC_SCRATCH is not a folder that can be written: $SDLC_SCRATCH" >&2
        exit 2
      fi
      export TMPDIR="$SDLC_SCRATCH"
    fi

    if [ "$rest" = true ]; then
      # Exit 5 (nothing to run) is a pass only when the round left nothing out: `conftest.py` says so.
      exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --rest
    fi

    uv run --quiet --group dev ruff check .
    uv run --quiet --group dev ruff format --check .
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
    tests/test_skills.py:1619:# 552 R3: build's came down from 51,000 when its prose was cut to 31,387 bytes.
    tests/test_skills.py:1641:    the fork point `orienting.md` was 12,509 bytes and the build skill's eight files 96,029; the
    step2 same True frontmatter same True

### Call 40

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && claude plugin validate --strict . ; claude plugin validate --strict plugins/factory
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 41

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_prompts.py tests/test_surface.py tests/test_stage_lifecycle.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 91%]
    ........................................................................ [ 96%]
    ...............................................................          [100%]
    1575 passed in 420.76s (0:07:00)

### Call 42

Command:
    uv run --quiet --script scripts/sdlc.py accept 552
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 43

Command:
    ! git grep -n "one change or several" -- docs plugins/factory/README.md plugins/factory/prompts
Exit: 0
Output:
    (Bash completed with no output)

### Call 44

Command:
    git grep -n "orienting.md" -- docs AGENTS.md README.md plugins/factory/README.md plugins/factory/hooks
Exit: 0
Output:
    AGENTS.md:424:`prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`). The eval and the
    docs/FEATURES.md:86:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: its goal, the reads that start each update, the update after every turn t
    docs/REFERENCE.md:2942:  context summary: it prints `prompts/orienting.md` whole, then the open lines, into the
    plugins/factory/README.md:977:**The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
    plugins/factory/README.md:1061:session starts. One file is the session's own, never sent: `orienting.md`, the supervisor's
    plugins/factory/hooks/hooks.json:2:  "description": "One hook. After a context summary, prints the factory's prompts/orienting.md whole, then lists the person's open instructions about the queue, ranked first: it reads that file and the sup

### Call 45

Command:
    git status --short; git rev-parse HEAD; git diff --stat | tail -1; rm -rf <tmp>/tmp.NqOEGsfg0v
Exit: 0
Output:
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/build/hold.md
     M plugins/factory/skills/build/park.md
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/build/rerun.md
     M plugins/factory/skills/build/seed.md
     M plugins/factory/skills/build/words.md
     M tests/test_skills.py
    ?? .sdlc/work/552-cut-supervisor-prose/
    c94c4dee61767cdb9587839debd86ea5ade43c61
     12 files changed, 562 insertions(+), 995 deletions(-)

### Call 46

Command:
    uv run --quiet --script scripts/sdlc.py accept 552
Exit: 0
Output:
        },
        {
          "name": "Prose alone",
          "command": "test -n \"$SDLC_BASE\" || exit 1\ngit diff --quiet \"$SDLC_BASE\" -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land || exit 1\ngit ls-files --others --exclude-standard -- scripts plugins/factory/
          "exit": 0,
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
      "base": "c94c4dee61767cdb9587839debd86ea5ade43c61",
      "problems": [],
      "warnings": []
    }

## Run 2

Session: 9ebf5479-04f6-4a12-87d9-d8f25caa200f
Task: mend
Replaced: eebbc4d98eef2d3b

### Call 1

Command:
    mkdir /tmp/552-breaks && rsync -a --exclude .git --exclude .venv ./ /tmp/552-breaks/copy/ && git -C /tmp/552-breaks/copy init -q && python3 - <<'PY'
    from pathlib import Path
    p=Path("/tmp/breaks.py");t=p.read_text()
    a='    print(what,"| broken exit"'
    assert t.count(a)==1
    t=t.replace(a,'    BAD.extend([what] if (r.returncode,g.returncode)!=(1,0) or not e or "AssertionError" not in e[0] else [])\n'+a)
    t=t.replace("W,D=Path","BAD=[]\nW,D=Path",1)+'\nsys.exit(f"not proved: {BAD}" if BAD else 0)\n'
    p.write_text(t)
    PY
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 3

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    470 files already formatted

### Call 4

Command:
    claude plugin validate --strict .
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (18)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    About these checks:

      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin'

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 5

Command:
    claude plugin validate --strict plugins/factory
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 6

Command:
    uv run --group dev pytest -q tests/test_surface.py tests/test_skills.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 43%]
    ........................................................................ [ 53%]
    ........................................................................ [ 64%]
    ........................................................................ [ 75%]
    ........................................................................ [ 86%]
    ........................................................................ [ 96%]
    .....................                                                    [100%]
    669 passed in 29.86s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_prompts.py tests/test_surface.py tests/test_stage_lifecycle.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 18%]
    ........................................................................ [ 22%]
    ........................................................................ [ 27%]
    ........................................................................ [ 32%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 45%]
    ........................................................................ [ 50%]
    ........................................................................ [ 54%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 68%]
    ........................................................................ [ 73%]
    ........................................................................ [ 77%]
    ........................................................................ [ 82%]
    ........................................................................ [ 86%]
    ........................................................................ [ 91%]
    ........................................................................ [ 96%]
    ...............................................................          [100%]
    1575 passed in 410.72s (0:06:50)

### Call 8

Command:
    uv run --group dev python /tmp/breaks.py . /tmp/552-breaks/copy
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py accept 552
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 10

Command:
    git grep -n "orienting.md" -- docs AGENTS.md README.md plugins/factory/README.md plugins/factory/hooks
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 11

Command:
    ! git grep -n "one change or several" -- docs plugins/factory/README.md plugins/factory/prompts
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 12

Command:
    uv run --group dev python /tmp/breaks.py . /tmp/552-breaks/copy
Exit: 1
Output:
        go("R1",O,lambda t:base(O),BUD)
        ~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/tmp/breaks.py", line 10, in go
        r=subprocess.run([W/".venv/bin/python","-m","pytest","-q","-p","no:cacheprovider","tests/test_skills.py::"+test],cwd=D,capture_output=True,text=True)
      File "<home>/.local/share/uv/python/cpython-3.14.11-macos-aarch64-none/lib/python3.14/subprocess.py", line 555, in run
        with Popen(*popenargs, **kwargs) as process:
             ~~~~~^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.14.11-macos-aarch64-none/lib/python3.14/subprocess.py", line 1039, in __init__
        self._execute_child(args, executable, preexec_fn, close_fds,
        ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                            pass_fds, cwd, env,
                            ^^^^^^^^^^^^^^^^^^^
        ...<5 lines>...
                            gid, gids, uid, umask,
                            ^^^^^^^^^^^^^^^^^^^^^^
                            start_new_session, process_group)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.14.11-macos-aarch64-none/lib/python3.14/subprocess.py", line 1990, in _execute_child
        raise child_exception_type(errno_num, err_msg, err_filename)
    FileNotFoundError: [Errno 2] No such file or directory: PosixPath('.venv/bin/python')

### Call 13

Command:
    cp plugins/factory/prompts/orienting.md /tmp/552-breaks/copy/plugins/factory/prompts/orienting.md && python3 -c 'from pathlib import Path; p=Path("/tmp/breaks.py"); t=p.read_text(); a="W,D=Path(sys.argv[1]),"; assert t.count(a)==1; p.write_text(t.replace(a,"W,D=Path(sys.argv[1]).resolve(),"))'
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    uv run --group dev python /tmp/breaks.py . /tmp/552-breaks/copy
Exit: 0
Output:
    R1 | broken exit 1 ['E       AssertionError: orienting.md is 12509 bytes'] | restored exit 0
    R2 | broken exit 1 ["E       AssertionError: the build skill's files are 62972 bytes"] | restored exit 0
    R3 | broken exit 1 ["E           AssertionError: sdlc-factory:build's SKILL.md is 50976 bytes, past its 31500"] | restored exit 0
    R4 | broken exit 1 ['E       AssertionError: ["rerun.md: Never run a reask `start` didn\'t show."]'] | restored exit 0
    R5 | broken exit 1 ["E       AssertionError: {'snapshot <NNN>', 'snapshot <NNN> --round <N>'}"] | restored exit 0
    R6 | broken exit 1 ["E       AssertionError: ['SKILL.md: Once `start` gives `patch`']"] | restored exit 0

### Call 15

Command:
    uv run --quiet --script scripts/sdlc.py accept 552
Exit: 0
Output:
        },
        {
          "name": "Prose alone",
          "command": "test -n \"$SDLC_BASE\" || exit 1\ngit diff --quiet \"$SDLC_BASE\" -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land || exit 1\ngit ls-files --others --exclude-standard -- scripts plugins/factory/
          "exit": 0,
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
      "base": "c94c4dee61767cdb9587839debd86ea5ade43c61",
      "problems": [],
      "warnings": []
    }

### Call 16

Command:
    git grep -n "orienting.md" -- docs AGENTS.md README.md plugins/factory/README.md plugins/factory/hooks
Exit: 0
Output:
    AGENTS.md:424:`prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`). The eval and the
    docs/FEATURES.md:86:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: its goal, the reads that start each update, the update after every turn t
    docs/REFERENCE.md:2942:  context summary: it prints `prompts/orienting.md` whole, then the open lines, into the
    plugins/factory/README.md:977:**The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
    plugins/factory/README.md:1061:session starts. One file is the session's own, never sent: `orienting.md`, the supervisor's
    plugins/factory/hooks/hooks.json:2:  "description": "One hook. After a context summary, prints the factory's prompts/orienting.md whole, then lists the person's open instructions about the queue, ranked first: it reads that file and the sup

### Call 17

Command:
    ! git grep -n "one change or several" -- docs plugins/factory/README.md plugins/factory/prompts
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    rm -rf /tmp/552-breaks && git status --short && git rev-parse HEAD
Exit: 0
Output:
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/build/hold.md
     M plugins/factory/skills/build/park.md
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/build/rerun.md
     M plugins/factory/skills/build/seed.md
     M plugins/factory/skills/build/words.md
     M tests/test_skills.py
    ?? .sdlc/work/552-cut-supervisor-prose/
    c94c4dee61767cdb9587839debd86ea5ade43c61

