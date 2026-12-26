# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 16f7e949-c004-4b7a-a433-7812bbf9c2b1
Task: build

### Call 1

Command:
    ls .sdlc/work/579-agents-md-map-of-pointers && cat .sdlc/work/579-agents-md-map-of-pointers/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Build it alone, on a base where 555 has landed (it has), so nothing needs resolving.

    ## Open questions

    - Should 2026-12-23-15 (warn when open changes together push the section past its cap) be retired
      once this lands, since the headroom may make it unneeded? The landing can show it; retiring it is
      the person's call.

    ## Approach

    Go block by block through `## Architecture`, largest first. For each, keep the sentence or two that
    says what the boundary is and the rule a session must not break, and a pointer to where the rest is
    said. Before cutting a sentence, find it in the docstring or doc the pointer names; where it isn't
    there, move it into that docstring in the same words. Keep every phrase a test reads (grep `tests/`
    for `AGENTS.md` first). Aim for about 300 lines in all with no block over 20. Check with
    `./check.sh`, and with a line count of the section.
    ?? .sdlc/work/579-agents-md-map-of-pointers/
    82ad3385 Close 555-factory-lands-through-prs
    54eaa4d9 The factory lands through pull requests
    db60fbae File 2026-12-26-4

### Call 2

Command:
    grep -rn "AGENTS" tests/ | grep -v "^tests/.*:#" | head -60; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l
Exit: 0
Output:
    tests/test_pull_review.py:612:               "src/AGENTS.md": "Work here.\n"})  # fmt: skip
    tests/test_pull_review.py:615:    assert docs == {"GUIDE.md": "docs.context", "src/AGENTS.md.txt": "above src/AGENTS.md"}
    tests/test_setup_lifecycle.py:225:    _host(repo, REVIEW.replace("The contract.", "Our contract, in AGENTS.md."))
    tests/test_setup_lifecycle.py:612:    (root / "AGENTS.md").write_text(
    tests/test_setup_lifecycle.py:636:    assert after.pop("AGENTS.md").startswith("# Guide"), "the context doc is left"
    tests/test_setup_lifecycle.py:651:    assert plan["mentions"] == [{"path": "AGENTS.md", "line": 3, "text": "Run /sdlc:intent first."}]
    tests/test_setup_lifecycle.py:1210:    (bare / "AGENTS.md").write_text("# Guide\n", encoding="utf-8", newline="\n")
    tests/test_setup_lifecycle.py:1211:    _git(bare, "add", "AGENTS.md")
    tests/test_setup_lifecycle.py:1214:    (bare / "AGENTS.md").write_text("# Guide\n\nMy own line.\n", encoding="utf-8", newline="\n")
    tests/test_setup_lifecycle.py:1217:    code, out = _setup_commit(bare, capsys, *paths, "AGENTS.md", ".sdlc/REVIEW.md", check=True)
    tests/test_setup_lifecycle.py:1222:    assert "+My own line." in out["dirty"]["AGENTS.md"]
    tests/test_skills.py:2050:        f"{name}.md" for name in ("reviewer", "insight", *SHIP_AGENTS)
    tests/test_skills.py:2173:SHELL_AGENTS = {n for n, tools in AGENT_TOOLS.items() if "Bash" in tools}
    tests/test_skills.py:2180:    assert len(SHELL_AGENTS) == 8, sorted(SHELL_AGENTS)
    tests/test_skills.py:2192:    for name in sorted(SHELL_AGENTS):
    tests/test_skills.py:2238:SHIP_AGENTS = {"security": "ship-security", "ui": "ship-ui", "ux": "ship-ux", "docs": "ship-docs"}
    tests/test_skills.py:2241:@pytest.mark.parametrize("name, by", SHIP_AGENTS.items())
    tests/test_skills.py:2654:                ROOT / "AGENTS.md"):  # fmt: skip
    tests/test_skills.py:2806:    "AGENTS.md",
         400

### Call 3

Command:
    grep -rln '"AGENTS.md"\|AGENTS_MD\|AGENTS = \|agents_md' tests/*.py; grep -n "AGENTS" tests/test_feature_map.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_defaults.py tests/test_lifecycle*.py 2>/dev/null
Exit: 0
Output:
    tests/test_modules.py:796:    """312 R12: AGENTS.md's *Modules loaded by path* names the four modules, and AGENTS.md
    tests/test_modules.py:799:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_modules.py:813:        assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"
    tests/test_modules.py:1098:    """292 R10: the factory README and AGENTS.md name `evidence.py` and leave its rules to its
    tests/test_modules.py:1101:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:1155:    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
    tests/test_modules.py:1156:    and `host_env()`, AGENTS.md `git_env()` too, and leave the park's rules to the module's
    tests/test_modules.py:1159:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:1166:    assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"
    tests/test_modules.py:1225:    """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
    tests/test_modules.py:1228:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:1289:    """491 R11: the factory README and AGENTS.md name `machine_pool.py` and leave the machine's
    tests/test_modules.py:1292:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:1300:    """507 R2: AGENTS.md names every module in `plugins/factory/scripts/`, and the factory README's
    tests/test_modules.py:1303:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_modules.py:1310:        assert path.name in agents, f"AGENTS.md doesn't name {path.name}"
    tests/test_modules.py:2997:    """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT (251 R17: with
    tests/test_modules.py:2999:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_modules.py:3017:    among them, and AGENTS.md's factory paragraph names that heading."""
    tests/test_modules.py:3029:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")

### Call 4

Command:
    grep -n 'ROOT / "AGENTS.md"\|"AGENTS.md")\|AGENTS.md"' tests/test_config_resolution.py tests/test_factory_seed.py tests/test_machine.py tests/test_sdlc.py tests/test_skills.py tests/test_host_cases.py tests/test_factory_docs.py tests/test_evidence_record.py tests/test_feature_map.py
Exit: 0
Output:
    tests/test_sdlc.py:1975:        "lib/AGENTS.md",
    tests/test_sdlc.py:1979:    assert ("AGENTS.md", "src/api/old.py", "renamed") in found
    tests/test_sdlc.py:1980:    assert ("src/api/AGENTS.md", "src/api/handlers.py", "deleted") in found
    tests/test_skills.py:2654:                ROOT / "AGENTS.md"):  # fmt: skip
    tests/test_skills.py:2806:    "AGENTS.md",
    tests/test_host_cases.py:926:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_factory_docs.py:123:        '[docs]\ncontext = ["AGENTS.md"]\nreviewed = ["site/", "docs/*.md"]\n',
    tests/test_factory_docs.py:124:        ("AGENTS.md", "agents\n"),
    tests/test_factory_docs.py:130:    assert factory._docs_at(root, "main") == (["AGENTS.md"], ["site/", "docs/*.md"])
    tests/test_factory_docs.py:132:        "AGENTS.md",
    tests/test_factory_docs.py:259:        '[docs]\ncontext = ["AGENTS.md", "CLAUDE.md"]\nreviewed = ["site/"]\n',
    tests/test_factory_docs.py:260:        ("AGENTS.md", "intro\nsee src/old.py for it\n"),
    tests/test_factory_docs.py:296:        '[docs]\ncontext = ["AGENTS.md"]\n',
    tests/test_factory_docs.py:297:        ("AGENTS.md", "intro\nsee src/old.py for it\n"),
    tests/test_factory_docs.py:364:    text = _read("AGENTS.md")
    tests/test_factory_docs.py:455:                 ROOT / "AGENTS.md"):  # fmt: skip
    tests/test_feature_map.py:217:    "AGENTS.md",
    tests/test_feature_map.py:365:    lines = _text(ROOT / "AGENTS.md").splitlines()
    tests/test_feature_map.py:378:    lines = _text(ROOT / "AGENTS.md").splitlines()
    tests/test_feature_map.py:399:CONSTANT_DOCS = ("AGENTS.md", "docs/REFERENCE.md", "plugins/factory/README.md")

### Call 5

Command:
    sed -n 200,230p tests/test_feature_map.py; sed -n 360,440p tests/test_feature_map.py; sed -n 790,815p tests/test_modules.py; sed -n 1095,1110p tests/test_modules.py; sed -n 1150,1170p tests/test_modules.py; sed -n 1222,1235p tests/test_modules.py;  sed -n 1286,1315p tests/test_modules.py; sed -n 2994,3040p tests/test_modules.py
Exit: 0
Output:
        section = mechanism.split(f"\n{CORES_READS_HEADING}\n", 1)[1].split("\n#", 1)[0]
        names = ("AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/", "TRAIN_STATE",
                 "TRAIN_LOG", "SUPERVISOR_LEDGER", "CLAUDE_SEEN", "HOLD_NAME", "MACHINE_READING",
                 "BUSY_GLOB", "runs/owed.md", "runs/step.md", "runs/land-step.md", "train_of()",
                 "missing owed record", ".sdlc/reports/seeds/", ".sdlc/reports/shots/",
                 "_vouch()", "_note_cause()", "_take_hold()")  # fmt: skip
        missing = [name for name in names if name not in section]
        assert not missing, f"the README's section doesn't name {missing}"
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        factory = agents[agents.index("**The factory: `plugins/factory/`.**") :]
        factory = " ".join(factory[: factory.index("\n\n")].split())
        assert CORES_READS_HEADING.removeprefix("### ") in factory, "the map doesn't point to it"


    # ---------------------------------------------------------------- 291: what a held change waits on


    RUN = "a" * 64
    HELD_TEXTS = ["HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n", "HELD: 7\n", "SINCE: x\n", "",
                  "HELD:  \n", "prose\nHELD: 012,  13 \n",

### Call 6

Command:
    sed -n 1495,1515p tests/test_factory_seed.py; sed -n 2645,2670p tests/test_skills.py; sed -n 2795,2830p tests/test_skills.py; sed -n 905,935p tests/test_host_cases.py; sed -n 355,375p tests/test_factory_docs.py; sed -n 450,465p tests/test_factory_docs.py; grep -n "AGENTS" tests/test_machine.py tests/test_evidence_record.py | head
Exit: 0
Output:
        `SDLC-PROBE:` lines it answers with."""
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "docs" / "REFERENCE.md",
                     ROOT / "AGENTS.md"):  # fmt: skip
            text = " ".join(path.read_text(encoding="utf-8").split())
            assert "[land] probe" in text and "SDLC-PROBE:" in text, path.name
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        block = readme.split("\n[land]", 1)[1].split("\n\n", 1)[0]
        assert '# probe = "' in block, block


    # ---------------------------------------------------------------- directions and findings (378)

    FACTORY = ROOT / "plugins" / "factory"
    tests/test_machine.py:1139:AGENTS = ROOT / "plugins" / "factory" / "agents"
    tests/test_machine.py:1156:    runners = [p for p in sorted(AGENTS.glob("*.md")) if _runs_commands(p)]
    tests/test_machine.py:1161:    for path in AGENTS.glob("*.md"):
    tests/test_evidence_record.py:840:AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"
    tests/test_evidence_record.py:868:        text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
    tests/test_evidence_record.py:870:    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    tests/test_evidence_record.py:1490:    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())

### Call 7

Command:
    awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | awk 'BEGIN{RS="";FS="\n"}{print NF": "substr($1,1,70)}'
Exit: 0
Output:
    8: **`.sdlc/work/` is committed, one folder per branch.** A change's fold
    6: **Numbering: `ids_mode()`.** It follows the tracker, and never falls b
    7: **Trackers: `tracker()`.** Each is `scripts/trackers/<name>.py`, loade
    30: **Writes before a WAIT.** Ten, each a named exception to confirm-befor
    21: **Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()
    25: **Landing through a pull request: `_close_pr()`,** where the base bran
    6: **Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `s
    11: **Releasing: `unreleased()`.** `closed_changes()` is the one walk over
    23: **Retrospectives: `retro()`.** Read-only but for its report, and bound
    18: **The board: `scripts/board.py`.** It writes nothing, `stage:` include
    17: **The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one
    6: **Intake: `recorded_issues()`.** Each issue the repo records has exact
    5: **Metrics: `scripts/metrics.py`.** Close's `measure` step writes a cha
    20: **Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/s
    24: **Updates: `cmd_update()` and the update hook.** The plugin's one hook
    11: **Output checks: `artifact_gaps()`.** A plain request is the person's
    17: **Ship.** Context docs are checked at ship, not close: `sdlc.py contex
    15: **The skills' cases: `evals/`.** A `claude plugin eval` suite in this
    30: **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being
    21: **Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is th

### Call 8

Command:
    grep -rn -i "before a WAIT\|before its WAIT\|exception to confirm" docs/ plugins/factory/README.md scripts/*.py plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    docs/CONTRIBUTING.md:352:The gate never runs a model, so it can't see a skill that writes before its WAIT or words a
    scripts/sdlc.py:8053:    One of the writes a skill makes before its WAIT, by a named exception (004's spec): it moves

### Call 9

Command:
    cat > /tmp/579doc.py <<'EOF'
    import ast, sys
    path, names = sys.argv[1], sys.argv[2:]
    tree = ast.parse(open(path).read())
    if names == ["MODULE"]:
        print(ast.get_docstring(tree)); sys.exit()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef,)) and node.name in names:
            print(f"== {path}:{node.lineno} {node.name}\n{ast.get_docstring(node)}\n")
    EOF
    python3 /tmp/579doc.py scripts/sdlc.py cmd_base cmd_resolve upstream_send findings_entries cmd_upstream; python3 /tmp/579doc.py scripts/upstream.py upstream_send; python3 /tmp/579doc.py plugins/factory/scripts/factory.py cmd_cases cmd_seed cmd_open_seed cmd_start spend_hold cmd_fresh; python3 /tmp/579doc.py plugins/factory/scripts/holding.py spend_hold only_waiting; python3 /tmp/579doc.py plugins/factory/scripts/autopilot.py preview read_ranking begin_ranking
Exit: 0
Output:
    and the sha256 of its bytes. A ranking line is `<n>. <seed> — <high|normal|low> —
    <named|judged> — <why>`: ` -- ` for a dash, `<n>)`, a seed in backticks, any case and extra
    spaces all read; a heading, prose and a fenced block never. A file that is missing, or holds
    no line led by a seed, is no ranking: `([], [], None)`. The why is free text, split off last
    (`maxsplit=3`) so it may hold a dash, and nothing parses it again.

    == plugins/factory/scripts/autopilot.py:505 begin_ranking
    The ranking `--begin` fixes (513 R10): the file's lines, read again against the candidates
    as `status --json` gives them now, when its hash is `sha`, the one the preview showed; or
    the refusals. A candidate nobody ranked and no `sha`, a `sha` and no ranking in the file, a
    file that changed, or one with problems now, each refuses; so does a ranking the preview
    showed (the file holds one) passed no `sha`, since the yes approved its order.

    == plugins/factory/scripts/autopilot.py:2201 preview
    `--preview`'s reading (R8): the goal, `goal_arg` resolved or one proposed (231 R4, R5), the
    bounds, the base branch's limits, the goal's first candidates in rank order, the WAIT's
    question and what its preview shows, the bounds before any ranking. Writes nothing but, when a
    ranking is needed or `--seeds` names any, `.sdlc/reports/` and its `.gitignore`, so the ranking
    the skill writes next is ignored (520). A `goal_arg` the doc doesn't hold open is under
    `refusals`; with no goal, the question is None and `warnings` says so.

### Call 10

Command:
    python3 /tmp/579doc.py scripts/upstream.py MODULE | head -40; echo ====; python3 /tmp/579doc.py scripts/pull_review.py MODULE | head -40; echo ===; grep -n "RANKING_FILE" plugins/factory/scripts/autopilot.py | head; grep -n -B2 -A8 "^RANKING_FILE" plugins/factory/scripts/*.py
Exit: 0
Output:
    `NNN-slug` branch is not.
    ===
    5:the run's bounds, the ranking the preview showed (`RANKING_FILE`, the supervisor's draft, taken by
    401:RANKING_FILE = Path(".sdlc") / "reports" / "autopilot-ranking.md"
    418:    """`RANKING_FILE`'s lines (513 R5), each `{"seed", "place", "priority", "by", "why"}` in its
    425:    path = main / RANKING_FILE
    483:    return {"path": RANKING_FILE.as_posix(), "needed": bool(unranked(found)), "hash": sha,
    516:    path = RANKING_FILE.as_posix()
    2355:            (main / RANKING_FILE).unlink(missing_ok=True)
    plugins/factory/scripts/autopilot.py-399-# person was shown, then removed. A literal, since `factory` is unbound while this file loads;
    plugins/factory/scripts/autopilot.py-400-# `test_the_ranking_reads_in_several_shapes` pins it to `run_records.REPORTS`.
    plugins/factory/scripts/autopilot.py:401:RANKING_FILE = Path(".sdlc") / "reports" / "autopilot-ranking.md"
    plugins/factory/scripts/autopilot.py-402-RANK_NUMBER_RE = re.compile(r"^\s*(\d+)\s*[.)]\s+(.*)$")
    plugins/factory/scripts/autopilot.py-403-RANK_BULLET_RE = re.compile(r"^\s*(?:[-*+]\s+)?(.*)$")
    plugins/factory/scripts/autopilot.py-404-PRIORITIES = ("high", "normal", "low")
    plugins/factory/scripts/autopilot.py-405-RANKED_BY = {"named": "named by you", "judged": "judged in scope by the supervisor"}
    plugins/factory/scripts/autopilot.py-406-# `shown`'s first line of the ranking's block, and the question's clause, with one (R7, R9).
    plugins/factory/scripts/autopilot.py-407-RANK_HEAD = (
    plugins/factory/scripts/autopilot.py-408-    "Ranking (proposed by the supervisor, yours to change before the yes; the run's own, never "
    plugins/factory/scripts/autopilot.py-409-    "written to the register):"

### Call 11

Command:
    grep -n "^\*\*\|^## " AGENTS.md
Exit: 0
Output:
    120:**Numbering: `ids_mode()`.** It follows the tracker, and never falls back from one scheme to the
    127:**Trackers: `tracker()`.** Each is `scripts/trackers/<name>.py`, loaded only when `archive.target`
    135:**Writes before a WAIT.** Ten, each a named exception to confirm-before-writing: ship's `base` and
    166:**Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every git
    188:**Landing through a pull request: `_close_pr()`,** where the base branch's `[git] land` is `"pr"`
    214:**Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `stage: dropped` and commits the
    221:**Releasing: `unreleased()`.** `closed_changes()` is the one walk over landed changes, each
    233:**Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
    257:**The board: `scripts/board.py`.** It writes nothing, `stage:` included, serves `127.0.0.1`
    276:**The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one register of change requests,
    294:**Intake: `recorded_issues()`.** Each issue the repo records has exactly one record (an entry's
    301:**Metrics: `scripts/metrics.py`.** Close's `measure` step writes a change's numbers as `Sdlc-*`
    307:**Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
    328:**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    353:**Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
    365:**Ship.** Context docs are checked at ship, not close: `sdlc.py context` lists them, and ship
    383:**The skills' cases: `evals/`.** A `claude plugin eval` suite in this plugin's repo, or a host's
    399:**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    430:**Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
    452:## Invariants the tests enforce

### Call 12

Command:
    sed -n 12113,12122p plugins/factory/scripts/factory.py; sed -n 12909,12925p plugins/factory/scripts/factory.py
Exit: 0
Output:
        commit it records the landing step `cases` (`_record_land()`), for the board."""
        folder, refusal = find_change(root, ident)
        if refusal:
    def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
        """Prepare the private draft folder of the seed group `ids` (one or more register ids, a
        repeat once, the first its lead), `.sdlc/reports/seeds/<lead>/`, writing only its `entry.md`,
        every entry's text in the order given, and its `notes.md` (below), and say what the skill
        drafts its intent from; or, with `discard` and the lead alone, remove that folder and nothing
        else, refused once `open-seed` made the change. Refused whole, writing nothing, for a batch, an
        id that isn't an open seed or an open, unclaimed nit, an `Issue:` line that isn't `#N`, an id
        another seed folder holds, a lead's folder holding another group, a checkout that isn't the
        main one on the base branch, and a repo whose `.sdlc/work/` is ignored. A
        `commands.worktree_setup` is named, never run. The register is never edited. Its `offered_nits`
        are the open nits on the paths the entries name, the group's own left out (`offered_nits()`,
        371 R12). The design notes filed with the group's entries, joined in the order given, start the
        folder's `notes.md` when it has none, the filed ones left as they are, and `notes` says where
        it is, whether it exists and its lines (545)."""
        main = main_checkout(root)
        ids = list(dict.fromkeys([ids] if isinstance(ids, str) else ids))
        ident = ids[0]

### Call 13

Command:
    sed -n 1,12p plugins/factory/scripts/autopilot.py; sed -n 394,400p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    """autopilot — the factory running from seed to landing while the person is away (216).

    What lives here is `factory.py autopilot` (`cmd_autopilot()`): `--preview`, which words the one WAIT
    and writes nothing but the ignored `.sdlc/reports/` a ranking goes in (520); `--begin`, which fixes
    the run's bounds, the ranking the preview showed (`RANKING_FILE`, the supervisor's draft, taken by
    its hash and removed, 513) and the base branch's `[autopilot]` in `AUTOPILOT_STATE`, in the git
    common dir, never in a tree; `--run`, the loop, under `run_records.AUTOPILOT_RUN_LOCK`; `--cancel`,
    which writes `AUTOPILOT_CANCEL`, read between steps; and `--summary`, read-only. This repo lists the
    file in `[review] sensitive` beside `landing.py`.

    The loop is this script, never an agent. Each judgment goes to a fresh agent session with no
    Write, through `factory.py agent` (the planner's `wave`, the intent-writer's `intent`, the build's


    # The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which
    # ignores itself (`preview()` makes it so before the file is written, 520): written by the skill's
    # session before the WAIT, shown in `shown`, fixed into the state by `--begin` by the hash the
    # person was shown, then removed. A literal, since `factory` is unbound while this file loads;
    # `test_the_ranking_reads_in_several_shapes` pins it to `run_records.REPORTS`.

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**Writes before a WAIT.**"); e = t.index("\n\n", s)
    new = """**Writes before a WAIT.** Ten, each a named exception to confirm-before-writing whose docstring
    says why it decides nothing the yes hasn't seen: ship's `base` and `resolve`, which move only the
    change's own branch and print the undo (`cmd_base()`, `cmd_resolve()`), and the factory's `fresh`,
    those two before a run (`cmd_fresh()`); ship's `findings.md`, which decides nothing; the factory's
    `cases` (`cmd_cases()`); `/sdlc:bug`'s `UPSTREAM_INPUT` (`scripts/upstream.py`); `/sdlc:review-pr`'s
    workspace, `REVIEW_DIR` (`scripts/pull_review.py`); the factory's seed path,
    `/sdlc-factory:build <register id> …`, whose drafts wait in `.sdlc/reports/seeds/<lead>/` until
    `open-seed` runs after the yes (`cmd_seed()`, `cmd_open_seed()`); `start --for build`'s spent hold
    (`cmd_start()`, `spend_hold()`); and autopilot's ranking, `RANKING_FILE` (`preview()`,
    `begin_ranking()`). Never a stash (the stack is shared across worktrees), and never a merge of
    `main` into the branch, which close would put on `main`'s first-parent line, where
    `closed_changes()` walks."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    grep -n "findings.md" scripts/sdlc.py | grep -i "decides nothing\|before" | head
Exit: 0
Output:
    2248:    """What findings.md's note, before its first finding, says ran: `{"ran": True}`, with what it

### Call 15

Command:
    python3 /tmp/579doc.py plugins/factory/scripts/factory.py MODULE | head -80
Exit: 0
Output:
    `intent.md` and `runs/spec-draft.md`, moves the run's records into its folder and removes the
    seed's (261).
    The landing's commands (`land`, `land --close`, `resolve`, `gate --land`, `agent` on a landing
    task, `train --eject` and `--stop`, and `land-verdicts --record` on a stop) each write the step
    they take to `runs/land-step.md` (`_record_land()`), for the board's landing track; `land --close`
    and `--eject` write the change's place in its train to `runs/land-train.md`.
    Nothing is written outside the change's folder, and nothing under `.git/`, but by the landing and
    `fresh`: `land` commits the change's own branch, the train (`train`, `resolve --onto`, `land
    --close`) rebases it, puts it back (`--eject`, `--stop`) and keeps its state in
    `sdlc-factory-train.json` in the git common dir, and `sdlc.py close` lands it; `train --run`
    takes the train's steps itself through those same commands, holding a lock on
    `sdlc-factory-train-run.lock` in the git common dir while it runs, and `train --cancel` writes
    `sdlc-factory-train.cancel` beside it, which the loop removes; `fresh`, before a
    run, moves the change's own branch onto the base through `sdlc.py base` and `resolve`, and
    commits nothing that stays. `gate` also holds a lock on a slot file,
    `sdlc-factory-gate-<k>.lock` in the git common dir, made once and never written, and so does
    `check`, an agent's full run of the same command, which writes no file of the change's but the
    machine's rows, and one row in the records ledger there, which `snapshot` reads; `sdlc.py gate`,
    the gate run by hand, takes the same lock files while this plugin is enabled. A command about
    one change runs in its worktree, found from the main checkout when the supervisor runs there

### Call 16

Command:
    R=plugins/factory/README.md; F=plugins/factory/scripts/factory.py; for k in "no Write" "only the builder" "runs \`checks.md\`\|runs checks.md\|but the builder runs" "one place the factory runs" "_run_check()" "git_env()" "child_env()" "one place it commits" "amend" "refused in an agent" "vouched()" "by=auto" "\[machine\] slots" "SessionStart" "instruct --hook" "never the register" "STEPS"; do echo "## $k: README $(grep -c -- "$k" $R) factory.py $(grep -c -- "$k" $F)"; done
Exit: 0
Output:
    ## no Write: README 0 factory.py 0
    ## only the builder: README 0 factory.py 2
    ## runs `checks.md`\|runs checks.md\|but the builder runs: README 0 factory.py 0
    ## one place the factory runs: README 0 factory.py 0
    ## _run_check(): README 1 factory.py 4
    ## git_env(): README 1 factory.py 5
    ## child_env(): README 2 factory.py 17
    ## one place it commits: README 0 factory.py 0
    ## amend: README 14 factory.py 26
    ## refused in an agent: README 2 factory.py 0
    ## vouched(): README 1 factory.py 3
    ## by=auto: README 3 factory.py 1
    ## \[machine\] slots: README 6 factory.py 2
    ## SessionStart: README 0 factory.py 1
    ## instruct --hook: README 1 factory.py 2
    ## never the register: README 0 factory.py 0
    ## STEPS: README 2 factory.py 11

### Call 17

Command:
    R=plugins/factory/README.md; grep -n -i "write\b.*agent\|agents that judge\|no agent\|Write tool\|without Write\|only the builder\|resolver" $R | head -20; grep -n "only the builder\|one place\|runs \`claude\`\|SessionStart\|compact" plugins/factory/scripts/factory.py | head; grep -n "_run_check\|git_env()" $R
Exit: 0
Output:
    790:  batch never passes itself over it, autopilot holds the change for you, and no agent, `accept` or
    809:- **Shown, not said.** Every builder report and resolver report ends with `## Evidence`: each
    1140:| `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
    1143:Only the builder and the resolver edit, the resolver only the files a conflict names:
    1180:**Effort by rule.** Every session the factory starts (each `agent` task, the train's resolver,
    1200:Fable; a resumed builder never switches. Only the builder runs on Fable by your word; a role the
    1285:                                WAS: a builder or resolver session changed a file that is yours
    1689:spent, no agent session starts at all. `--begin` keeps a digest of every file of the code the
    20:records with the same module, so a record is parsed in one place. Without the `sdlc` of its own
    191:    parsed in one place, by the rules of this factory's own version. Loaded by path, never
    272:    one place a parser is built."""
    387:# Fable (454): only the builder runs on it by the person's word, a new session alone; what the
    3643:    None: the one place the ` @ <version>` form is parsed (274)."""
    4042:    and say which blocking ones are still waiting for the person. The ledger is the one place a
    8319:    """`instruct --hook` (485 R12, 508 R13), the factory's `SessionStart` hook after a context
    8596:# place this script runs `claude`: it composes the prompt from the loop's state, picks the model
    10537:        f"only the builder and {', '.join(evidence.RUNS_THE_CHANGE)} owe evidence; a reviewer, "
    13964:    (`_only_time_wait()`). One that binds means the server failed on its own. The one place a
    1742:through one function (`_run_check()`), the only places it runs a host's command (but for
    1864:parser drops. Every git call either script makes gets `git_env()`, `host_env()` with the call's

### Call 18

Command:
    R=plugins/factory/README.md; sed -n 1136,1150p $R; sed -n 1736,1750p $R; sed -n 1860,1868p $R; grep -n "checks.md" $R | head; grep -n "\.sdlc/reports/" $R | head -5; grep -n "landing.py\b" $R | head -5
Exit: 0
Output:
    after it `hand`, shipped by hand. The builder's sub-agents are `Agent(Explore, Plan)` alone. The
    train's run lock is refused to a second `--run`, `--begin`, `--eject` and `--stop` while held.
    `Sdlc-Landed: by=auto` is written as a key and value, never a bare word, which the trailers'
    parser drops. Every git call either script makes gets `git_env()`, `host_env()` with the call's
    own values over it, so a hook git fires finds your `python`.

    ### What sdlc reads and writes of the factory's

    237:  yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
    316:  judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one; a check
    873:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an
    1134:| `reviewer-test` | every requirement proven by a test that can fail; reads `checks.md`, never runs it | no |
    1135:| `reviewer-behaviour` | runs the spec's end-to-end path on a gated build; reads `checks.md`, never runs it | no |
    53:id, `.sdlc/reports/seeds/<id>/`,
    346:states the most agent runs it takes. Both write only under `.sdlc/reports/`, a folder that ignores
    1044:`.sdlc/reports/instruction.md` in the main checkout, the how-to-check words to
    1045:`.sdlc/reports/instruction-check.md` and the name to `.sdlc/reports/instruction-name.md`, each left
    1051:`.sdlc/reports/instruction-from.md` too, by `instruct --clarified`: the line's `words` is the
    1829:the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    1836:`landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in

### Call 19

Command:
    ls plugins/factory/scripts/; python3 - <<'EOF'
    t=open("AGENTS.md").read(); s=t.index("**The factory: `plugins/factory/`.**"); print(t[s:t.index("\n\n",s)])
    EOF
Exit: 0
Output:
    resolver edit (the resolver only the files a train conflict names), no agent commits, and no agent
    but the builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent`
    is the one place the factory runs `claude`, and `_run_check()` (`gate`, `check`) the one place it
    runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and
    `land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every child gets
    `child_env()`, built on `host_env()`, and every git call `git_env()`. `landing.py` is the one place
    it commits, through `sdlc`'s own `ship` and `close`, so a host's deploy runs only through close; a
    batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `"pr"`, its
    `train --run` stopped between steps by `--cancel`. No agent edits an approved spec: `move`, `amend`
    and `rewrite` are its only edits, each fixed, on the person's answer; `tell` and `instruct` are the
    person's writes, refused in an agent's session. A gate, build or accept record is a verdict only
    while the records ledger vouches for it (`vouched()`). The landing's WAIT approves itself only when
    no change carries a risk signal, recorded as `Sdlc-Landed: by=auto`, never as the person's. Every
    heavy step holds its weight of `[machine] slots`, on locks in the git common dir, never `sdlc.lock`.
    The factory's one hook is `SessionStart` on `compact`, which prints the supervisor's
    `prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`). The eval and the
    review write only under `.sdlc/reports/`, never the register. `landing.py`, `train.py`,
    `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and
    `run_state.py` are each loaded by path and bound to `factory.py`'s names, each one's docstring its
    rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step.

### Call 20

Command:
    python3 /tmp/579doc.py scripts/sdlc.py factory_enabled; sed -n 8319,8326p plugins/factory/scripts/factory.py; sed -n 344,348p plugins/factory/README.md; grep -n "sdlc.lock" plugins/factory/README.md plugins/factory/scripts/machine_pool.py | head -3
Exit: 0
Output:
    == scripts/sdlc.py:947 factory_enabled
    Whether `sdlc-factory` is enabled for the repo whose main checkout is `home`, and the
    scope that says so: Claude Code's own `enabledPlugins`, read from the most specific file
    first (`local`, `project`, `user`), the first naming the factory, from any marketplace,
    deciding. Files only: nothing run, nothing of the factory's read, and a missing or unreadable
    file is skipped, since a wrong answer only hides intent's factory option.

        """`instruct --hook` (485 R12, 508 R13), the factory's `SessionStart` hook after a context
        summary: plain text, never JSON, for the session's context. In an agent's session
        (`AGENT_SESSION_ENV`) nothing. Else a line naming `orienting.md` by its path in the running
        plugin and the file's text whole, so the session needs no `Read` of it; one it can't read
        gives the line telling the session to read it again, with the problem (508 R14). Then, inside
        git, the open lines in rank order, each led by its name with its words indented beneath, or
        by its words with no name (504), or that none is open, and any problem reading the ledger.
        Writes nothing, opens no lock, and exits 0 whatever it meets."""

    Two more skills stand outside any change, each run only when you ask, behind one approval that
    states the most agent runs it takes. Both write only under `.sdlc/reports/`, a folder that ignores
    itself, so neither ever dirties a checkout.

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**The factory: `plugins/factory/`.**"); e = t.index("\n\n", s)
    new = """**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled
    (`factory_enabled()`). `factory.py` never imports `sdlc.py`, nor `sdlc` runs `factory.py`: each
    reads the other's files with copies of its parsing, pinned by tests, and the factory README's *What
    sdlc reads and writes of the factory's* lists all `sdlc` touches; a run's records alone are read in
    `scripts/run_records.py`, which both load. Agents that judge have no Write; only the builder and the
    resolver edit, no agent commits, and no agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it runs
    `claude`, and `_run_check()` the one place it runs a host's command, but for `open-seed`'s
    `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:`
    line is a signal alone. Every child gets `child_env()`, built on `host_env()`, and every git call
    `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`; a
    batch lands as a train (`train.py`), its `train --run` stopped between steps by `--cancel`. No agent
    edits an approved spec, and `tell` and `instruct` are refused in an agent's session. A record is a
    verdict only while the records ledger vouches for it (`vouched()`), and the landing approves itself
    only when no change carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`,
    `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and
    `run_state.py` are each loaded by path and bound to `factory.py`'s names, each one's docstring its
    rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    grep -n "never \`sdlc.lock\`\|sdlc.lock" plugins/factory/README.md plugins/factory/scripts/machine_pool.py | head -3; grep -n "only edits\|its only edits\|amend\` and \`rewrite\`" plugins/factory/README.md | head -3; grep -n "run lock" AGENTS.md | head
Exit: 0
Output:
    255:train's run lock, opened read-only and never created (`train_run_held()`, which `status` asks too).
    406:(`AUTOPILOT_STATE`) and run lock (`AUTOPILOT_RUN_LOCK`) are in the git common dir, and each step is

### Call 22

Command:
    grep -rn "sdlc\.lock\|main lock" plugins/factory/scripts/machine_pool.py plugins/factory/README.md | head -5; grep -n -i "only edits\|fixed edits\|no agent edits" plugins/factory/README.md plugins/factory/scripts/factory.py | head -5; grep -n -i "one hook\|hooks.json" plugins/factory/README.md | head; python3 /tmp/579doc.py plugins/factory/scripts/landing.py MODULE | grep -n -i "deploy\|close" | head -5
Exit: 0
Output:
    1077:the one hook in the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's
    4:`cmd_land_close()`, which moves a change's branch onto the base past the `Close` commits before
    33:What it keeps: it commits only through `sdlc.py`'s own `ship` and `close` of the factory's own
    34:version (`factory.sdlc_path()`); a branch moves only by `resolve --onto`, `land --close`,
    35:`train --eject` and `--stop`, each printing its undo, `land --close` here and the rest in
    43:The host's deploy, the base branch's `[commands] land_deploy`, is never one of the factory's: `land

### Call 23

Command:
    python3 /tmp/579doc.py plugins/factory/scripts/machine_pool.py MODULE | head -20; grep -n "\`rewrite\`" plugins/factory/README.md | head -5
Exit: 0
Output:
    each command it runs but a slot-free read, `slot_free()`) holds a share of one pool, the base
    branch's `[machine] slots` (else the usable cores), each slot a lock on a file of its own in the
    git common dir, held on an open descriptor the OS frees however the step ends (`_machine()`,
    `machine_slots()`).

    **Weights.** A step's fixed weight is the plugin's alone, a pure function of the pool
    (`step_weight()`): a gate and an accept `GATE_SHARE` of it, an agent 1, a UI reviewer 2, each
    between 1 and the pool. A step admitted by measured fit takes `fit_weight()` instead, its cores'
    share of the pool from the 90th percentile of its step and level's last runs in `MACHINE_HISTORY`
    (an agent's command's of its size, 566; `measured_cores()`), never above its fixed weight, and
    falls back to the fixed weight with no history or no CPU reading. A gate on its fixed weight
    holds the gates' one turn, slot 0 (`gate_turns()`); an agent locks only the top of the pool
    (`slot_range()`), so a check inside its session always finds the rest. Each step is told its
    share in `SDLC_CPUS` (`machine_share()`).

    **The queue.** A step that waits leaves a ticket beside the slots, its lock taken before its
    content is written, so a ticket no process holds is a step gone. A freed slot goes by
    868:| `rewrite` | `build` | `factory.py rewrite`, run on your `change R<n> to: <words>` or `drop R<n>` answer, then the builder resumed with it | you |
    1098:or `drop R<n>`, `verdicts` names `rewrite` (after a `move` and an `amend`, before an `upgrade`),
    1677:recommending `change R<n> to:` or `drop R<n>`, and a run that names `rewrite`, held as `changing or

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    old = """batch lands as a train (`train.py`), its `train --run` stopped between steps by `--cancel`. No agent
    edits an approved spec, and `tell` and `instruct` are refused in an agent's session. A record is a"""
    new = """batch lands as a train (`train.py`), its `train --run` stopped between steps by `--cancel`. No agent
    edits an approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits),
    and `tell` and `instruct` are refused in an agent's session. A record is a"""
    assert old in t; t = t.replace(old, new)
    p.write_text(t, newline="\n")
    p = Path("plugins/factory/scripts/machine_pool.py"); t = p.read_text()
    old = "git common dir, held on an open descriptor"
    assert old in t; t = t.replace(old, "git common dir (never the core's `sdlc.lock`), held on an open descriptor", 1)
    p.write_text(t, newline="\n")
    EOF
    sed -n 1,12p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    """machine_pool — the machine's slots and admission, apart from `factory.py` (491).

    Every heavy step the factory starts (a gate, `check`, `precheck`, `accept`, an agent's session or
    each command it runs but a slot-free read, `slot_free()`) holds a share of one pool, the base
    branch's `[machine] slots` (else the usable cores), each slot a lock on a file of its own in the
    git common dir (never the core's `sdlc.lock`), held on an open descriptor the OS frees however the step ends (`_machine()`,
    `machine_slots()`).

    **Weights.** A step's fixed weight is the plugin's alone, a pure function of the pool
    (`step_weight()`): a gate and an accept `GATE_SHARE` of it, an agent 1, a UI reviewer 2, each
    between 1 and the pool. A step admitted by measured fit takes `fit_weight()` instead, its cores'
    share of the pool from the 90th percentile of its step and level's last runs in `MACHINE_HISTORY`

### Call 25

Command:
    python3 /tmp/579doc.py scripts/closing.py MODULE
Exit: 0
Output:
    `_push_change()` is the one forced push, called by `_propose()` for a change's own branch, and by
    `_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`, and by `_push_record()`
    and `_drop_record_branch()` for a record's own (`sdlc.RECORD_BRANCH_RE`): never the base's, with a
    lease naming the exact commit expected there. The branch a release's closed pull request left is
    deleted only by the local release after it, on a yes that named it and with `git.push` naming
    release. On a change's branch that may be a teammate's: plain commits on top of what close pushed
    are folded into the change's own commit first (`_folded()`, 533), only behind a yes that named each
    (`_agreed()`), and any other is refused (`_sort_fixups()`). While a change waits on its pull
    request, its `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on
    the local branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close got,
    so any stop is safe to rerun, and close never merges, approves or rebases on GitHub. `sdlc.py
    checkout` (535) writes that record too, on another machine: `proposed_entry()` reads it back from
    the `Close` commit close made, and `adopt_proposal()` keeps it. Close holds `_main_lock()` from its
    merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
    `LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so and
    the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions that
    need them.
    The measure step reads a factory run's files on the change's branch through
    `sdlc.run_records` (`scripts/run_records.py`): the git reads are here (`_branch_files()`),
    the parsing is the module's.

### Call 26

Command:
    python3 /tmp/579doc.py scripts/sdlc.py proposal_said remote_proposals _change_base cmd_checkout | head -60; python3 /tmp/579doc.py scripts/closing.py _covered _question _unmerged _read_fixups | head -50
Exit: 0
Output:
    (`_sort_fixups()`). A run fetches it; `--check` fetches it into a folder that goes once it is
    read, with git told to write no ref, no `FETCH_HEAD` and no object here. A fetch that fails is
    said as that: with the commits unread, nothing can say whose they are, so no command to force
    them away goes with it.

    == scripts/closing.py:3253 _unmerged
    The refusal for work on the change's branch that its pull request merged without, listed
    with the way on: it was shipped again, and GitHub merged the earlier head before close pushed
    the rest. Finishing would move or remove the branch, and those commits with it. Read against
    the commit close last pushed, since that is what merged; the same change on another base, which
    a stopped refresh leaves, loses nothing.

    == scripts/closing.py:3578 _question
    The question close's WAIT asks for this run, word for word: everything the run does, and,
    while the change isn't merged, everything a later run does without asking again.

    == scripts/closing.py:3638 _covered
    Whether the yes that proposed the change covers this run whole: the same change, with the
    deploy and the cleanup that yes named. `--unrecorded` is always a question of its own, and so
    is every fold (`_agreed()`).

### Call 27

Command:
    grep -c "PR_EVERY" scripts/pr_reading.py; grep -n "measured_at\|Sdlc-LandedVia" scripts/metrics.py scripts/closing.py | head -4; grep -n "def _pr_propose" -A4 plugins/factory/scripts/landing.py; python3 - <<'EOF'
    t=open("AGENTS.md").read(); s=t.index("**Landing through a pull request"); print(t[s:t.index("\n\n",s)])
    EOF
Exit: 0
Output:
    one, and close never approves or reviews one: only `/sdlc:review-pr` posts a review, on a
    teammate's, with the verdict its yes named (`pull_review.py`). Plain commits a teammate pushed on
    top of close's own are folded into the change's commit, credited by `Co-authored-by:`, only behind a
    yes naming each (`_read_fixups()`, `_folded()`), so the pull request keeps its one shape; a
    rewritten branch, a merge or anything in or replacing `work_rel()` is refused. While it waits, the
    `Close` commit is only on the remote branch and under `PROPOSED_REF`, never on the local branch,
    whose folder every reader needs. The record, `PROPOSALS` in the git common dir, says how far close
    got, and close decides from it and its own reading alone; `status` and the board also say what
    GitHub says now (`proposal_said()`), each reading the tracker at most once in `PR_EVERY`
    (`scripts/pr_reading.py`), and list teammates' open ones, never as changes here
    (`remote_proposals()`). Close writes it, and one command beside it: `sdlc.py checkout`, which makes
    a change's worktree on another machine from its remote branch (`cmd_checkout()`), rebuilds it from
    the `Close` commit there (`proposed_entry()`, `adopt_proposal()`), never with the pull request's
    number, so the first close on that machine asks. `Sdlc-LandedVia` says how many commits to count
    back from the `Close` (`_change_base()`), whose author date is the proposal's day (`measured_at`).
    One yes covers the later runs unless what it named changed: the script words the question and says
    `asks` (`_covered()`, `_question()`), and a run records or runs only the deploy and cleanup a yes
    named (`_agreed()`, by the key `--approved` carries). It never finishes over commits the pull
    request merged without (`_unmerged()`). A factory train proposes this way, one change at a time
    (`landing._pr_propose()`). REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**Landing through a pull request"); e = t.index("\n\n", s)
    new = """**Landing through a pull request: `_close_pr()`,** where the base branch's `[git] land` is `"pr"`
    (`_through_pr()`, read as the deploy is). Close pushes the change's own branch and opens a pull
    request through the tracker's `propose()`; a later run, by `run_records.proposal_state()`, waits,
    brings the branch up to date, or finishes it once GitHub merged it by rebase, committing and pushing
    nothing. The plugin never merges one, and close never approves or reviews one: only
    `/sdlc:review-pr` posts a review, on a teammate's (`pull_review.py`). A teammate's plain commits are
    folded in only behind a yes naming each (`_folded()`), and anything else on the branch is refused.
    While it waits, the `Close` commit is only on the remote branch and under `PROPOSED_REF`, never on
    the local branch, whose folder every reader needs; `PROPOSALS` says how far close got, and close
    decides from it and its own reading alone, while `status` and the board also say what GitHub says
    now (`proposal_said()`, `scripts/pr_reading.py`). `sdlc.py checkout` rebuilds that record on another
    machine (`cmd_checkout()`). One yes covers the later runs unless what it named changed (`_covered()`,
    `_question()`). A factory train proposes this way, one change at a time (`landing._pr_propose()`).
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    python3 /tmp/579doc.py scripts/closing.py _folded _agreed; python3 /tmp/579doc.py scripts/sdlc.py adopt_proposal proposed_entry
Exit: 0
Output:
    == scripts/closing.py:2361 _agreed
    Whether a yes named exactly `commands`, and the fixups to fold when there are any: the one
    just given, when the run carries its key, else the one the record keeps, which never covers a
    fold and where none at all is a yes to no command.

    == scripts/closing.py:2796 _folded
    (the change's commit with the fixups of `c.fold` in it, why not): `commit`, the change's
    newest on the base branch, made again with their files, its own author, date and message and
    their credit lines, and its branch moved to it in its worktree by a reset git refuses when work
    there would be lost. The files are git's merge of the two since the `start` they sit on, whose
    tree lacks the change's folder, so that and the register stay the change's own. A fold already
    in `commit`, which a stopped run leaves, keeps it.

### Call 30

Command:
    grep -n "def adopt_proposal\|def proposed_entry" scripts/*.py; grep -n "Co-authored-by" scripts/closing.py | head -3; grep -n "_sort_fixups" -A8 scripts/closing.py | grep -m1 -n "def"; python3 /tmp/579doc.py scripts/closing.py _sort_fixups
Exit: 0
Output:
    scripts/closing.py:2893:def proposed_entry(main: Path, close: str) -> tuple[dict | None, str | None]:
    scripts/closing.py:2918:def adopt_proposal(
    2778:    """The change's `message` with a `Co-authored-by:` line for each of `authors`, `(name, email)`,
    2787:            lines.append(f"Co-authored-by: {name} <{email}>")
    49:2462-def _unfetched(c: _Close, made: subprocess.CompletedProcess) -> list[str]:
    == scripts/closing.py:2477 _sort_fixups
    Sort the commits `sha`, the change's remote branch, holds that close didn't push. Plain ones
    on top of what it last pushed for an open pull request are fixups, `c.fold`: `{tip, start,
    commits, deletes}`, oldest first, each commit `{sha, author, email, subject, paths}`, and the
    main checkout's files they delete between them. Any other is `c.foreign`, today's refusal with
    the reason in front: a rewritten branch, a merge, which would carry other changes' work into
    this one, or a path in the work folder or in its place (`_overlaps()`), read commit by commit,
    so one a later commit takes back still counts.

### Call 31

Command:
    python3 /tmp/579doc.py scripts/closing.py adopt_proposal proposed_entry
Exit: 0
Output:
    == scripts/closing.py:2893 proposed_entry
    (the entry close keeps for a proposed change in `sdlc.PROPOSALS`, read from its `Close`
    commit `close` on the remote, what is wrong with that commit): one parent, the change's own
    commit, and trailers saying it goes through a pull request, on a base commit held here, with
    exactly as many commits between the two as they count. Pure: it writes nothing.

    == scripts/closing.py:2918 adopt_proposal
    Keep change `name`'s proposal, made on another machine, as close keeps its own: its `Close`
    commit under `sdlc.PROPOSED_REF`, then `entry` in `sdlc.PROPOSALS`, in place of any there, under
    `_main_lock()`. (what puts both back as they were, saying why it couldn't; why they weren't
    written, when they already are). `sdlc.py checkout` alone calls it, with `proposed_entry()`'s
    reading, so close never takes a commit on a remote branch as its own unasked.

### Call 32

Command:
    python3 /tmp/579doc.py scripts/updates.py MODULE; python3 - <<'EOF'
    t=open("AGENTS.md").read(); s=t.index("**Updates:"); print(t[s:t.index("\n\n",s)])
    EOF
Exit: 0
Output:
    (`scripts/updates.py`) is one `git ls-remote` on the running manifest's `repository` and one
    `claude plugin list --json` (`plugin_installs()`, its one reader), at most once a day: the answer is
    cached in `sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base
    branch's CI reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write),
    each proposed change's pull request as GitHub has it, `sdlc-pull-requests.json` (`PR_CACHE`, which
    `status` writes and the board only reads), and ship's marker of the step a ship by hand is at,
    `sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`, written by ship's steps only with `--shipping`, removed
    by `ship`, read by `shipping_of()` for the board and `status`, and holding ship's review rounds,
    `review_rounds_of()`), and the issues register's reading, `sdlc-register.json` (`REGISTER_CACHE`,
    558), are the five writes made with no WAIT outside the ten above, since each is state like the main
    lock, not an artifact, and dirties no checkout; on a deep diff a round also keeps each path's
    content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The factory makes one
    more write of that kind: `land-check --asking`, run once in the land skill's Step 2, records what
    that question shows in the git common dir (`LAND_SHOWN`, `write_shown()`, 510), so the next question
    leads with what changed; it is refused in an agent's session and under autopilot. `status` reads
    only the update cache (`update_nudge()`), and reaches the tracker for CI at most once in `CI_EVERY`
    per tip, and for pull requests once in `PR_EVERY`; a copy read in place (`in_place()`, its root has
    `.git`) is never checked or told. `update` writes and reaches the network, so it is not in
    `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists behind its WAIT, and
    setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an update*.

### Call 33

Command:
    python3 /tmp/579doc.py scripts/sdlc.py shipping_of review_rounds_of base_ci; grep -n "^SHIP_MARKER\|^REGISTER_CACHE\|^PR_CACHE\|^CI_CACHE" -B4 scripts/*.py | head -40; python3 /tmp/579doc.py plugins/factory/scripts/factory.py write_shown; grep -n "hash-object" scripts/*.py | head -3
Exit: 0
Output:
    scripts/ci_reading.py-39-
    scripts/ci_reading.py:40:CI_CACHE = "sdlc-ci.json"
    scripts/pr_reading.py-48-
    scripts/pr_reading.py-49-sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file
    scripts/pr_reading.py-50-
    scripts/pr_reading.py-51-
    scripts/pr_reading.py:52:PR_CACHE = "sdlc-pull-requests.json"
    scripts/register_github.py-61-
    scripts/register_github.py-62-# Bound by `sdlc.py` right after it loads this file.
    scripts/register_github.py-63-sdlc = None
    scripts/register_github.py-64-
    scripts/register_github.py:65:REGISTER_CACHE = "sdlc-register.json"
    scripts/sdlc.py-4372-# cache, never in a tree, one file per change, so two ships never race on one. Its `step` is one
    scripts/sdlc.py-4373-# of `SHIP_STEPS`, in ship's order; `ship` removes it once it stamps the folder, and one an
    scripts/sdlc.py-4374-# interrupted ship left stops counting after `SHIP_STALE` seconds (`shipping_of()`). The factory
    scripts/sdlc.py-4375-# runs the same commands without the flag, so its runs write none.
    scripts/sdlc.py:4376:SHIP_MARKER = "sdlc-ship.{change}.json"
    scripts/closing.py:991:            made = git("hash-object", "-w", "--stdin", "--path", path, data=text.encode("utf-8"))
    scripts/closing.py:994:                return undo("hash-object", made.stderr or made.stdout)
    scripts/closing.py:2659:                made = _git_bytes(main, "hash-object", "-w", "--stdin", data=text.encode("utf-8"))

### Call 34

Command:
    grep -rn "def write_shown" plugins/factory/scripts/; grep -n "CI_EVERY\|per tip" scripts/ci_reading.py | head -3; python3 /tmp/579doc.py scripts/ci_reading.py MODULE | head -12; grep -n "restart_first" scripts/updates.py | head -2
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1041:def write_shown(
    8:`status` reaches the network at most once in `CI_EVERY` per tip, a landing (ship's preflight and
    41:CI_EVERY = 600  # seconds a reading serves `status`
    ci_reading — whether CI on the base branch's tip is red.

    Read through the tracker's optional `ci()`, never by core calling a service. The tip is the
    remote-tracking ref (`refs/remotes/<release.remote>/<git.base>`), the commit CI ran on. `status`
    names a red one under Problems (`ci_problem()`), ship's question says it, and the factory's
    landing makes it a signal. Each reading is cached in `sdlc-ci.json` in the git common dir
    (`CI_CACHE`), state like the update cache, never in a tree, keyed by the tip's branch and sha:
    `status` reaches the network at most once in `CI_EVERY` per tip, a landing (ship's preflight and
    question) once in `CI_FRESH`. A CI the tracker can't read is `unknown`, never red: no base branch,
    no tracking ref, no tracker, a tracker that reads no CI or can't run here, or one that raises,
    which is `unknown` with its reason, and nothing is cached for it. `CI_FAILED` is a copy of the
    GitHub tracker's `CI_RED`, pinned by `tests/test_base_ci.py`. The cache's write is a temp file and
    100:    # /sdlc:update handles that through `update`'s `restart_first`.
    166:    """Whether this session runs an older copy than is installed here: `restart_first` true when

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**Updates:"); e = t.index("\n\n", s)
    new = """**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, at a session's
    `startup`, which only advises, never updates, and reaches the network at most once a day
    (`scripts/updates.py`'s docstring). Its cache (`UPDATE_CACHE`), the base branch's CI reading
    (`CI_CACHE`, `scripts/ci_reading.py`), each proposed change's pull request as GitHub has it
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), and the issues register's reading
    (`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the ten above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The
    factory makes one more, `land-check --asking`'s record of what the landing question shows
    (`LAND_SHOWN`, `landing.write_shown()`). `update` writes and reaches the network, so it is not in
    `READ_ONLY`. REFERENCE.md, *After an update*."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    python3 /tmp/579doc.py plugins/factory/scripts/landing.py write_shown
Exit: 0
Output:
    == plugins/factory/scripts/landing.py:1041 write_shown
    Record what the question asked now shows (510 R2, R3): `text`, its preview uncut, in
    `LAND_SHOWN_TEXT`, then `LAND_SHOWN`, each written atomically in the git common dir, each
    change of `names` with its block's lines and the time, every other entry kept while its change
    is still open (`find_change()` from its own worktree finds it). The text file's path as the
    preview names it (`shown_path()`), or None and a warning when a write fails (R8).

### Call 36

Command:
    grep -n "asking" plugins/factory/scripts/factory.py | grep -i "agent\|autopilot\|refused" | head -5; python3 /tmp/579doc.py scripts/pr_reading.py MODULE | grep -n -i "board\|writes" | head
Exit: 0
Output:
    3339:    other answer is None: an agent asking is never the person deciding."""
    4051:    whose earlier reply is gone. A raise asking again a line the person or autopilot decided
    2:open into the base branch, for `status` and the board.
    7:nothing here writes it, and `closing.py` never reads a reading made here, only its own. The listing
    23:`status` reads, writes the cache and shows (`for_status()`). The board writes nothing: it holds its
    25:(`board.pull_readings()`), so with both in use GitHub is asked at most twice an interval, once by

### Call 37

Command:
    grep -n "def cmd_land_check" -A25 plugins/factory/scripts/*.py | grep -i -n "asking\|agent\|autopilot" | head
Exit: 0
Output:
    1:plugins/factory/scripts/landing.py:1970:def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:
    12:plugins/factory/scripts/landing.py-1981-    `asking`, the land skill's Step 2 run, whose question is the one asked: then it writes its two
    14:plugins/factory/scripts/landing.py-1983-    batch it asks about, and its preview names the second; refused in an agent's session and
    15:plugins/factory/scripts/landing.py-1984-    under autopilot (`asking_refusal()`, R7)."""
    16:plugins/factory/scripts/landing.py-1985-    if asking and (why := asking_refusal(root)):

### Call 38

Command:
    python3 /tmp/579doc.py scripts/retro.py MODULE; python3 - <<'EOF'
    t=open("AGENTS.md").read(); s=t.index("**Retrospectives:"); print(t[s:t.index("\n\n",s)])
    EOF
Exit: 0
Output:
    direction doc, the register, the product doc and the report, nothing else. It reads the day's
    insights draft, `.sdlc/retros/<date>.insights.md`, and its experience draft (`<date>.experience.md`,
    the person's rating), which the skill writes after its yes, into the report's `## Insights` and
    `## Experience`, and removes each, uncommitted, once the commit is made; the report is from history
    but for those answers, each from an `sdlc:insight` agent the skill spawns on one pillar's figures
    (`retro --insights`, which runs no host command). It runs the host's `retro.evidence`,
    `retro.indicators` and `retro.test_times` (`_evidence()`, the only place they run), and its report
    runs `retro.indicators` alone, read back by the next one, so `retro` is not in `READ_ONLY`. Rework
    across changes is only what a change declares (`_rework()`); blame's matches are questions, never
    counted. Its `surface` is built from the code (`COMMANDS`, `CONFIG_KEYS`, the skill folders), never
    a list kept by hand, and an item no record could show is `unmeasured`, never `unused`;
    `docs/FEATURES.md` and `docs/PROCESS.md` are the maps of it, checked against the code by
    `tests/test_feature_map.py`. In the plugin's own repo alone, with a gitignored `.sdlc/hosts.local`,
    it also reads the listed host repos' history, by git reads alone (`read_host()`), into `hosts`:
    counts and fixed words only, never a host's name or path, and never pooled with this repo's figures.
    The person alone runs `sdlc.py hosts`, which prints paths, to the terminal, and whose `--fetch` is
    the one write to a host, its remote-tracking base alone, and `sdlc.py harness`, which writes only
    its ignored snapshot and makes a paid call only with `--probe`: neither is in `READ_ONLY` or
    `ALLOW_RULES`. `scripts/retro.py`'s docstring; CONTRIBUTING.md, *How a change is made here*;
    REFERENCE.md, *Retrospectives*, *The product doc* and *A retrospective's window*.

### Call 39

Command:
    for f in retro cmd_retro_commit _evidence _rework cmd_hosts cmd_harness _surface surface; do python3 /tmp/579doc.py scripts/retro.py $f; python3 /tmp/579doc.py scripts/sdlc.py $f; done 2>/dev/null | head -120
Exit: 0
Output:
    read (439), and each installed repo the list doesn't name, with the two lines to append,
    `<path>` to read it or `!<path>` to exclude it for good. Paths go to the terminal alone, never
    into a figure or a report. Writes nothing but, with `fetch` (`--fetch`, 439), each read
    host's remote-tracking base (`fetch_host()`), each host's outcome printed before the list is
    read again; a host that can't be fetched stops nothing.

    == scripts/retro.py:6714 cmd_harness
    `sdlc.py harness` (431): what this Claude Code install offers, written to
    `.sdlc/reports/harness-<date>.json` in the main checkout, which ignores itself: the version,
    `--help`'s commands and flags, the plugin rows cut to four keys, and, with `probe` alone, the
    built-ins one paid `claude -p` session gets. A part that can't be read is null, its reason
    under `why`. One file a day: a rerun without `probe` keeps the day's `session`. Run by the
    person alone, never by a skill, the retrospective or the gate.

    == scripts/retro.py:4535 surface
    The plugin's surface and how much of it the window used (the scorecard's Simplicity): every
    skill, script command and config key, built from the code, with each one's use (a key's
    `read_on` too, `_key_read_on()`, when a command reads it); the share
    used, the unmeasured left out; the retire candidates; setup's footprint; and, in the plugin's
    own repo, the surface's growth per release. Read-only.

### Call 40

Command:
    grep -n "never pooled\|pooled" scripts/retro.py | head -3; grep -n "unmeasured" scripts/retro.py | head -3; grep -n "Sdlc-Counted" scripts/retro.py | head -2
Exit: 0
Output:
    308:    command's cases pooled. `unset` with no command, `failed` when none gave a case, else `ok`
    1471:# A gate kind's pooled median moving by this share between two windows is a trend worth telling
    1587:    """A note per gate kind whose pooled median moved by `MIX_MOVE` or more between the last
    163:def _unmeasured(cfg: dict) -> list[dict]:
    562:    """Each change's `work`, set on its record, and the window's mix: `n` classed, `unmeasured`
    576:        "unmeasured": len(changes) - n,

### Call 41

Command:
    grep -rn "Sdlc-Counted" scripts/*.py docs/REFERENCE.md | head -4; grep -n "never \`unused\`\|unused" scripts/retro.py | head -5
Exit: 0
Output:
    scripts/closing.py:4508:COUNTED = "Sdlc-Counted"
    scripts/sdlc.py:11576:    (`Sdlc-Counted`, 554), which GitHub put it well after: its row holds that as `counted`, the
    scripts/sdlc.py:11583:    fmt = "%x1e%H%x00%h%x00%aI%x00%s%x00%(trailers:key=Sdlc-Counted,valueonly,separator=%x20)"
    docs/REFERENCE.md:509:**A retrospective's window.** One proposed this way carries `Sdlc-Counted: <sha>`, the base commit
    3558:            f"Retire candidates, unused in {retire['after']} measured windows ({retire['windows']} "
    3932:        measured = sum(1 for r in surface["items"] if r["state"] in ("used", "unused"))
    4046:# An item unused in this many measured windows running, the current one first, is a retire
    4463:    or recorded by no change in the window); `unused` only where a record could have shown it.
    4464:    A command nothing called is unused only when a caller that records its calls (an `inside`

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**Retrospectives:"); e = t.index("\n\n", s)
    new = """**Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
    `Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes (or proposes, where `land`
    is `"pr"`), holding the direction doc, the register, the product doc and the report, nothing else.
    The report is from history but for the person's answers, the day's insights and experience drafts,
    never committed. It runs the host's `retro.evidence`, `retro.indicators` and `retro.test_times`
    (`_evidence()`, the only place they run), so `retro` is not in `READ_ONLY`. Rework across changes
    is only what a change declares (`_rework()`). Its `surface` is built from the code, never a list
    kept by hand, and an item no record could show is `unmeasured`, never `unused`; `docs/FEATURES.md`
    and `docs/PROCESS.md` are the maps of it, checked by `tests/test_feature_map.py`. In the plugin's
    own repo alone it also reads the host repos `.sdlc/hosts.local` lists, into counts and fixed words,
    never pooled with this repo's figures. The person alone runs `sdlc.py hosts` and `sdlc.py harness`:
    neither is in `READ_ONLY` or `ALLOW_RULES`. `scripts/retro.py`'s docstring; CONTRIBUTING.md, *How a
    change is made here*; REFERENCE.md, *Retrospectives* and *A retrospective's window*."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    p = Path("scripts/retro.py"); t = p.read_text()
    old = "an insight bundle or a report. Only `sdlc.py hosts` prints paths, to the terminal."
    assert old in t
    t = t.replace(old, "an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.\nOnly `sdlc.py hosts` prints paths, to the terminal.")
    p.write_text(t, newline="\n")
    EOF
    sed -n 10,17p scripts/retro.py; grep -n "only place\|the only" scripts/retro.py | sed -n 1,5p; grep -n "runs \`retro.indicators\` alone\|indicators" scripts/retro.py | head -5
Exit: 0
Output:
    In the plugin's own repo alone, with a host list (`.sdlc/hosts.local`, gitignored), it also reads
    the host repos the list names, by git reads alone (`hosts_figures()`). Every figure from them is a
    number, a bool, null or a word of a fixed vocabulary (`_vocabulary()`: the plugin's own skill,
    command, key and template names, its stages and tiers, and the section's own words); each host
    record is reduced to that before anything sums it (`_host_safe()`), and a string outside it is
    dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.
    Only `sdlc.py hosts` prints paths, to the terminal.
    4037:    runs them, the only host command it runs. `insights` are the answers `{{insights}}` renders
    7028:    `##` holding text replaces its question, one without only places what follows, a `###` under a
    7048:                continue  # a heading alone only places what follows
    6:test's stand-in on the loaded `sdlc` module reaches it. Unlike `metrics.py` and `indicators.py` it
    171:def _load_indicators():
    172:    """`scripts/indicators.py`, the architecture pass's counts, by path like `metrics.py`: beside
    175:        "sdlc_indicators", Path(__file__).with_name("indicators.py")
    182:indicators = _load_indicators()

### Call 43

Command:
    sed -n 4028,4045p scripts/retro.py; grep -n "insights" scripts/retro.py | grep -i "host command\|agent" | head -4
Exit: 0
Output:
    @_memoised
    def retro_report(
        home: Path, cfg: dict, today: date, insights: list[dict] | None = None,
        experience: str | None = None,
    ) -> str:  # fmt: skip
        """The report for the window since the last retrospective: `report_figures()`, without the
        product pass, the rest of the architecture or the prose, and the plugin's surface only in its
        own repo; and the host's `retro.indicators`, run through `_evidence()` as the architecture pass
        runs them, the only host command it runs. `insights` are the answers `{{insights}}` renders
        (`insight_answers()`'s), and `experience` the rating answer `{{experience}}` renders."""
        f = report_figures(home, cfg, today, surface=sdlc._own_repo(home))
        template = sdlc.template_path(home, "retro.md")[0].read_text(encoding="utf-8")
        host = _indicator_rows(home, f["since"], _evidence(home, cfg["retro"]["indicators"]))
        return render_report(template, f, indicators=host, insights=insights, experience=experience)


    # ---------------------------------------------------------------- the surface: what is used
    4037:    runs them, the only host command it runs. `insights` are the answers `{{insights}}` renders
    6998:# The host commands `retro --insights` empties before it counts, so none of them runs (R4).

### Call 44

Command:
    python3 /tmp/579doc.py plugins/factory/scripts/autopilot.py MODULE | sed -n 10,80p
Exit: 0
Output:
    The loop is this script, never an agent. Each judgment goes to a fresh agent session with no
    Write, through `factory.py agent` (the planner's `wave`, the intent-writer's `intent`, the build's
    own agents), and the script files the reply. Every step is a subprocess of `factory.py`, run with
    `factory.AUTOPILOT_RUN_ENV` naming the lock, the one way `--by autopilot` is accepted (R2), and
    only the commands `AUTOPILOT_STEPS` names, through `run_step()`, which the tests stand in for. It
    answers an escalated default as its default and a blocking line with its raiser's first option,
    always as `→ decided by autopilot:`, never the person's (R5, R17), and never a look or the
    reconsider line, the person's choices (465 R12); it holds what it
    must not land (`hold_causes()`, R19); and it counts two budgets the script computes from signals it
    already detects, never a model (`review_debt()`, `change_risk()`, R24–R26). Where the base
    branch lands through pull requests (555 R20), a train stopped at `wait` is no stop: its changes are
    placed `proposed`, the run builds on and reads the train again at most once in `MERGE_EVERY`
    (`train_wait()`), beginning no other, and leaves it under way at its end.

    The line between here and `factory.py` is the rule `tests/test_modules.py` holds for `landing.py`:
    a function lives here when it is the command or its run's named state, or only code here calls
    it; `factory.py` keeps what other modules read (the lock, `autopilot_running()`, `answer`, the
    agent's change-less tasks). `factory.py` loads this file by path and binds `factory` here to a live
    view of its own names, as it does `landing.py`; `factory` is unbound while this file loads, so
    nothing evaluated at load may read it, and this file has no path of its own.

### Call 45

Command:
    python3 - <<'EOF'
    t=open("AGENTS.md").read(); s=t.index("**Autopilot:"); print(t[s:t.index("\n\n",s)])
    EOF
    for f in candidates take_markers loop_env autopilot_running hold_causes own_paths code_changed; do python3 /tmp/579doc.py plugins/factory/scripts/autopilot.py $f; python3 /tmp/579doc.py plugins/factory/scripts/factory.py $f; done; grep -n "^NO_PATCH_AUTOPILOT\|^DECIDED_AUTOPILOT" -B3 plugins/factory/scripts/*.py
Exit: 0
Output:
    default a reviewer or the approver raised that no later build made (`unbuilt_defaults()`,
    218), which `finish()` would otherwise answer and land unbuilt, or an acceptance check
    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    current look (465 R12), the person's choice, or a blocking line autopilot answered `add a
    requirement:`. Skills' cases, and what `land-check`
    excludes, are read at landing (`land_batch()`).

    == plugins/factory/scripts/autopilot.py:775 own_paths
    The running plugins' own directories as repo paths, each ending in `/` so `risk_paths()`
    reads it as everything under it: only for a root that lies inside the main checkout, so `[]`
    for a plugin read from the marketplace cache, which no landing touches (R1).

    == plugins/factory/scripts/autopilot.py:809 code_changed
    The files of the running code whose digest differs from `--begin`'s, appeared or went;
    `[]` for a run begun with none, which is never checked (R6).

    plugins/factory/scripts/factory.py-8495-# A red patch gate goes back to the builder this many times; the next red stops the round (R12).
    plugins/factory/scripts/factory.py-8496-PATCH_FIXES = 2
    plugins/factory/scripts/factory.py-8497-PATCH_DONE, PATCH_STOP = "DONE", "STOP"
    plugins/factory/scripts/factory.py:8498:NO_PATCH_AUTOPILOT = "autopilot never runs a patch round: it is the person's, behind their yes"

### Call 46

Command:
    R=plugins/factory/README.md; for k in "never upgrades" "by accident" "by=autopilot" "opened_by: autopilot" "urgent" "Fable" "reask" "fixed at" "never written to the register" "TRAIN_RUN_ENV\|take_markers"; do echo "## $k: $(grep -c -- "$k" $R) / ap $(grep -c -- "$k" plugins/factory/scripts/autopilot.py)"; done; grep -n "^## Autopilot\|^### Autopilot" $R
Exit: 0
Output:
    ## never upgrades: 0 / ap 0
    ## by accident: 1 / ap 0
    ## by=autopilot: 1 / ap 3
    ## opened_by: autopilot: 1 / ap 3
    ## urgent: 4 / ap 0
    ## Fable: 14 / ap 3
    ## reask: 7 / ap 0
    ## fixed at: 0 / ap 0
    ## never written to the register: 1 / ap 1
    ## TRAIN_RUN_ENV\|take_markers: 0 / ap 0
    1567:## Autopilot

### Call 47

Command:
    sed -n 1567,1720p plugins/factory/README.md | grep -n -i "never\|upgrade\|budget\|begin\|marker\|by=autopilot\|fold" | head -40
Exit: 0
Output:
    28:begins no other train while it waits. At its end the train is left under way, and the summary
    34:`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's `- SHOWN:`
    35:notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
    38:That stops a process inheriting the marker by accident (the host's check, a hook, an agent's
    52:The goal only narrows what the run takes, never the bounds, the guards or what it holds.
    64:line saying why, never by reordering silently. A seed left is the person's: the run
    65:never retires, files or edits it, and never offers it again; the register and the direction doc
    70:`--seeds` names it by id, never with no `--seeds`, and then only under a ranking the person
    75:it writes, and the run's own: never written to the register, so a seed the run leaves unbuilt stays
    77:budgets and guards first, then the ranking's first 20 seeds and how many more the file holds, with
    80:`--begin --ranking <hash>` fixes the ranking the preview showed into the run's state, refusing one
    100:never runs again (`its acceptance checks timed out`); one with an acceptance check the read-only
    108:person's patch round builds it`, since autopilot never runs a patch round; an open finding (`- FINDING:`), which no person has seen, held as `a
    113:recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    118:**The budgets** are the script's, never a model's: review debt sums its calls' weights
    123:spent, no agent session starts at all. `--begin` keeps a digest of every file of the code the
    125:one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    131:the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
    133:fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs
    134:a session on Fable: `--begin` refuses while the base branch's `[models]` names it.

### Call 48

Command:
    sed -n 1595,1610p plugins/factory/README.md; sed -n 1670,1682p plugins/factory/README.md
Exit: 0
Output:
    That stops a process inheriting the marker by accident (the host's check, a hook, an agent's
    session, none of which gets it), not a process running as you that sets it on purpose while the
    run holds the lock: no check inside the run can tell that one from the loop's child. What bounds a
    misled builder is its own permissions and sandbox (`mode`), so set them as you would for any
    unattended run.

    **What it runs toward.** One goal (`--goal`), from one of three sources: stated by you (any text);
    as `it sets what a close runs: only the person's yes lands it`; one with an `unbuilt` signal (an
    answer, kept change or carried fix the build doesn't follow yet, or a running or stopped patch
    round), held as
    `an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the
    person's patch round builds it`, since autopilot never runs a patch round; an open finding (`- FINDING:`), which no person has seen, held as `a
    finding no person has seen: D<n>`; a blocking line autopilot itself answered `add a requirement:`,
    held as `a requirement only the person adds: D<n>`, and a run that names `amend`; a blocking line
    recommending `change R<n> to:` or `drop R<n>`, and a run that names `rewrite`, held as `changing or
    dropping a requirement is the person's`; and a blocking call with no recommendation, or one
    recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    is still handed back at `stage: test`, as the supervisor's own run leaves one, so
    `/sdlc-factory:land` takes it for your landing, its hold a signal there, so the landing always asks;
    a move the hold couldn't make is retried as the run ends.

### Call 49

Command:
    grep -n "^LOOP_MARKERS" -B8 plugins/factory/scripts/factory.py; grep -n "no reader folds\|folds into\|by=autopilot" scripts/sdlc.py scripts/metrics.py | head -4; sed -n 1567,1580p plugins/factory/README.md | grep -n "urgent\|reask\|cases"; grep -n "autopilot" plugins/factory/README.md | grep -i "urgent\|reask\|cases" | head
Exit: 0
Output:
    6584-BY_VALUES = ("auto", "person", "autopilot")
    6585-
    6586-
    6587-# The loops' markers this process was started with (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`),
    6588-# taken out of its own environment as it starts (`take_markers()`, 216 R2), so no process it
    6589-# starts inherits one: not the host's check, `sdlc.py` (and the acceptance checks it runs), git
    6590-# and any hook, a dev server, nor an agent session. Only a loop's own children are given one,
    6591-# by `loop_env()`, which `autopilot.run_step()` and the train's `_run_env()` build on.
    6592:LOOP_MARKERS: dict[str, str] = {}

### Call 50

Command:
    grep -rn "by=autopilot\|\"autopilot\"" scripts/metrics.py scripts/sdlc.py | head -5; grep -n -i "urgent" plugins/factory/README.md | head -4; grep -n -i "reask" plugins/factory/README.md | grep -i autopilot | head -3; grep -n -i "never runs cases\|runs no cases\|cases.*autopilot\|autopilot.*cases" plugins/factory/README.md plugins/factory/scripts/autopilot.py | head -4
Exit: 0
Output:
    scripts/metrics.py:1548:        **({"autopilot": 1} if landed == "autopilot" else {}),
    scripts/metrics.py:1770:        if landed in ("auto", "autopilot") and stage in ("ship", "close"):
    scripts/metrics.py:2265:    if not isinstance(landed, dict) or landed.get("by") not in ("auto", "person", "autopilot"):
    scripts/sdlc.py:202:OPENED_BY = ("autopilot",)
    scripts/sdlc.py:5006:        if reading.get("opened_by") == "autopilot":
    608:  landing's `accept`, and an agent's landing task), then `urgent`, then `normal` (a build round's
    613:  longest. A `normal` step that has waited 30 minutes counts as `urgent`, ahead of fresher `normal`
    676:  uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>
    1891:- **The gate queue's tickets and the person's urgent marks**, for the hand gate, `status` and the

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**Autopilot:"); e = t.index("\n\n", s)
    new = """**Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
    approves a bounded run in which intents are opened and specs copied and built on unseen. A seed
    nobody ranked comes in only when `--seeds` names it (`candidates()`). Its state (`AUTOPILOT_STATE`)
    and run lock (`AUTOPILOT_RUN_LOCK`) are in the git common dir, and each step is a subprocess told by
    `AUTOPILOT_RUN_ENV`, which no process it starts inherits (`take_markers()`, `loop_env()`).
    `--by autopilot` is refused to every process but the loop's children (`autopilot_running()`): a
    guard against inheriting the marker by accident, not a boundary against a same-user process. Its
    calls are always its own, never the person's: `Sdlc-Landed: by=autopilot`, `→ decided by
    autopilot:` (`DECIDED_AUTOPILOT`) and `opened_by: autopilot`. It never upgrades a change, moves,
    changes or drops a requirement, runs cases, reasks an agent, starts a session on Fable, opens or
    steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only
    list refuses. It holds what touches `[autopilot] guards` or its own code (`hold_causes()`), and ends
    a run whose own code changes under it (`code_changed()`). Its docstring and the factory README's
    *Autopilot* say the rest."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    grep -n "guards" docs/REFERENCE.md plugins/factory/README.md | head -4
Exit: 0
Output:
    plugins/factory/README.md:1496:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    plugins/factory/README.md:1618:The goal only narrows what the run takes, never the bounds, the guards or what it holds.
    plugins/factory/README.md:1643:budgets and guards first, then the ranking's first 20 seeds and how many more the file holds, with
    plugins/factory/README.md:1655:the run runs, whatever `guards` says, where the plugin is read in place from the repo it lands

### Call 52

Command:
    python3 /tmp/579doc.py scripts/metrics.py MODULE | grep -n -i "landed\|autopilot" | head; sed -n 1494,1499p plugins/factory/README.md; grep -n "fixed at\|\`--begin\` fixes\|which fixes" plugins/factory/README.md | head -3
Exit: 0
Output:
    30:restarts_cited=<n>`, read back as `spec`, from the landed `spec.md` and
    35:approved draft against the landed spec, and a decision cites a requirement when its reasons or
    195:A change `/sdlc-factory:land` landed may say on its `Sdlc-Landed` how many paths changed after its
    196:last review (`unreviewed=<n>`, or `unknown` with no snapshot to compare). `landed_unreviewed()`
    200:approver's, read back as fields of `landed`. A landing without them shipped the approver's. A
    205:and read back as `landed["gate"]`: `full`, `[commands] check` ran on the change's own stacked
    211:A change that landed through a pull request (527) says so on its `Close` commit, the last line of
    212:it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
    215:committer date when it landed. A line without it, every local close, landed here. Written by
    216:`closing.py`, not a function here, and read back as the dict `landedvia`.
    debt = 40                                  # review debt's limit
    risk = 30                                  # change risk's limit
    # guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
                                               # policy and review docs, [review] irreversible and
                                               # [review] sensitive

    1572:yes it begins the run (`factory.py autopilot --begin`, which fixes the goal, the bounds, the

### Call 53

Command:
    sed -n 1572,1575p plugins/factory/README.md; grep -n "Sdlc-Landed" scripts/metrics.py | head -5
Exit: 0
Output:
    yes it begins the run (`factory.py autopilot --begin`, which fixes the goal, the bounds, the
    ranking and the base branch's `[autopilot]` in `sdlc-factory-autopilot.json` in the git common
    dir) and starts its loop
    in the background (`autopilot --run`, under `sdlc-factory-autopilot-run.lock`). The script is the
    195:A change `/sdlc-factory:land` landed may say on its `Sdlc-Landed` how many paths changed after its
    212:it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
    218:`Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
    1518:    # Landed by `/sdlc-factory:land` (`Sdlc-Landed` on its commit): one gate stood for ship's and
    1939:# How a landing was gated, `Sdlc-Landed`'s `gate=` (484 R11): the factory's `landing.GATE_KINDS`,

### Call 54

Command:
    for f in cmd_close _step_deploy _open_deploys _carries_others _config_at _handoff _close_commit; do python3 /tmp/579doc.py scripts/closing.py $f; done; python3 /tmp/579doc.py scripts/sdlc.py _own_script _config_at
Exit: 0
Output:
    `inbox-commit` takes, the register committed is the plan run on `HEAD`'s committed copy, its
    `files()` staged as blobs, never `git add` of one, so an edit another session made to the
    working copy and hasn't committed yet never rides in a `Close` commit (243). The working copy
    gets close's edits beside that one, the plan run on it, for the other session's `inbox-commit`
    to file alone; when the plan refuses on it, or it changed while close read it, it is left as it
    was, and `left` (the report) says why under `register_left`. A folder `main` no longer tracks
    was removed by an earlier run, register and all, which is done, so a rerun writes no second set
    of trailers or entries. `trailers` end the message, where git reads them as trailers; `closes`,
    the tracker's line for closing its issue on the push, ends the paragraph before.

    == scripts/sdlc.py:781 _config_at
    The settings `.sdlc/config.toml` held at `ref`, over the defaults, its paths left as
    written: what close reads its cleanup from, so a change can't turn on its own. A ref with no
    config is the defaults; None when the ref is missing or its config won't parse.

    == scripts/sdlc.py:9238 _own_script
    The change's own `scripts/sdlc.py` when this command should run it: in the plugin's own
    repo (`_own_repo()`, read from its files, so never a host), from a change's checkout whose
    branch edits `scripts/` against its merge base with the base branch, when that copy isn't the
    one running. None otherwise, and on any failure: a handoff is never a refusal.

### Call 55

Command:
    sed -n 1885,1900p scripts/closing.py; grep -n "^DEPLOY_RECORD\|^DEPLOY_LOCK" -B6 scripts/*.py | head -30; grep -n "land_deploy" docs/REFERENCE.md | head -5
Exit: 0
Output:
        command = plan["command"]

        def stopped(why: str, **more) -> dict:
            return {"state": "stopped", "exit": None, "command": command, "why": why, **more}
    scripts/sdlc.py-5397-# started?, exit?, line?, tail?, why?, person_command?}}` in the git common dir, state like the
    scripts/sdlc.py-5398-# caches, never in a tree. `state` is `deploying`, `stopped` or `waiting`, facts alone: close
    scripts/sdlc.py-5399-# writes `deploying` under `_main_lock()` with its `Close` commit, `started` just before it starts
    scripts/sdlc.py-5400-# the command, and `stopped`, `waiting` for an exit `[commands] land_deploy_handover` lists (516),
    scripts/sdlc.py-5401-# or nothing, for a done deploy, once it ends; the person's `deployed` removes it. An
    scripts/sdlc.py-5402-# entry in any other state, which only an earlier plugin wrote, is read as written (503).
    scripts/sdlc.py:5403:DEPLOY_RECORD = "sdlc-deploy.json"
    scripts/sdlc.py-5404-# Close's lock for one change's deploy, held from its `Close` commit until the deploy's outcome
    scripts/sdlc.py-5405-# is written (488 R5), in the git common dir; whether a `deploying` entry still runs is read from
    scripts/sdlc.py-5406-# it (`deploy_running()`), never from a clock.
    scripts/sdlc.py:5407:DEPLOY_LOCK = "sdlc-deploy.{}.lock"
    44:land_deploy = "make deploy {id}"            # unset by default: close runs it from the main checkout after a change lands
    45:land_deploy_handover = [77]                 # [] by default: exits of land_deploy that hand the rest to you, recorded waiting
    142:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
    161:changes or removes a key a close reads for what it runs (these two, `land_deploy`,
    162:`land_deploy_handover`, which decides how the deploy's exit is read, `archive.target`,

### Call 56

Command:
    grep -n "DEPLOY_LOCK\|DEPLOY_RECORD\|DEPLOY_LIFECYCLE" scripts/closing.py | head -5; python3 - <<'EOF'
    t=open("AGENTS.md").read(); s=t.index("**Closing:"); print(t[s:t.index("\n\n",s)])
    EOF
Exit: 0
Output:
    step is one git refuses when something would be lost, and a rerun resumes where a failed step
    stopped. A refused push is `push_failed` and a failed cleanup `cleanup_failed`, never a failed
    close: the change has landed. The `Close` commit removes the folder and, in the same commit, files
    and retires the change's register entries (`_close_commit()`, `register_plan()`), so its first
    parent is still the change's commit; on GitHub issues it writes them there first, and through a pull
    request in `_step_register()`. Close holds `_main_lock()` from its merge to that commit (reentrant
    within a thread; a handoff inherits it until the child's `Close` commit, `_hand_back()`), so no
    `File` commit comes between the two, and refuses a branch carrying another change's commits
    (`_carries_others()`), which a stopped train leaves. The host's `close_cleanup` is read from the
    base branch's config as it was before the merge (`_config_at()`), so a change can't turn on its own,
    and runs only behind the question's yes: with `_step_remove_notes()`, all close deletes beyond the
    change's folder, worktree and branch. `land_deploy`, read the same way, is the one host command
    close runs for a landed change (`_step_deploy()`), once, after the push and before the cleanup,
    never retried, nothing read into what it prints but a handover exit's one `command` line: `stopped`
    is a report key, never a failed close. Its record, `DEPLOY_RECORD` in the git common dir, moves by
    `DEPLOY_LIFECYCLE`, a rerun runs it only holding `DEPLOY_LOCK`, and while the record holds one close
    refuses another change (`_open_deploys()`): REFERENCE.md, *Configuration*. In this repo, close hands
    itself to `main`'s script and then to the merged one (`_handoff()`), and the commands ship runs from
    a change's worktree to the change's own script (`_own_script()`): CONTRIBUTING.md, *When a change
    lands*.

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**Closing:"); e = t.index("\n\n", s)
    new = """**Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every git
    step is one git refuses when something would be lost, and a rerun resumes where a failed step
    stopped; a refused push, deploy or cleanup never fails a close: the change has landed. The `Close`
    commit removes the folder and files and retires the change's register entries in the same commit
    (`_close_commit()`), so its first parent is still the change's commit, and close holds
    `_main_lock()` from its merge to that commit, so no `File` commit comes between the two. It refuses
    a branch carrying another change's commits (`_carries_others()`). The host's `close_cleanup` and
    `land_deploy` are read from the base branch's config as it was before the merge (`_config_at()`), so
    a change can't turn on its own: the cleanup runs only behind the question's yes, and with
    `_step_remove_notes()` is all close deletes beyond the change's folder, worktree and branch; the
    deploy is the one host command close runs for a landed change (`_step_deploy()`, REFERENCE.md,
    *Configuration*). In this repo, close hands itself to the merged script (`_handoff()`), and ship's
    commands from a change's worktree to the change's own (`_own_script()`): CONTRIBUTING.md, *When a
    change lands*."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    grep -n "def _step_register" -A6 scripts/closing.py | head -8
Exit: 0
Output:
    1021:def _step_register(c: _Close) -> str | None:
    1022-    """Through a pull request, with the register on GitHub issues (558): once GitHub has merged,
    1023-    file and retire what the change holds, as a local close does before its commit, under the
    1024-    lock and R8's record, so a rerun after any stop writes nothing twice."""
    1025-    register = sdlc.register_of(c.main)
    1026-    try:
    1027-        plan, renamed = _pr_register(c, c.trunk)

### Call 58

Command:
    grep -n "issues" scripts/closing.py | grep -i "first\|before" | head -5
Exit: 0
Output:
    961:            # On GitHub issues (558): the writes, made after the merge and before the commit,
    1339:    `record` step, for a drop), and let go before the issues are told, the worktree's removal,
    2847:    """The pull request's (title, body), from the change's own commit: the issues it closes first,

### Call 59

Command:
    awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l; python3 - <<'EOF'
    t=open("AGENTS.md").read()
    for k in ("**Setup:","**Modules loaded by path.**"):
        s=t.index(k); print(t[s:t.index("\n\n",s)]); print()
    EOF
    python3 /tmp/579doc.py scripts/sdlc.py drift cmd_record cmd_readiness setup_nudge drift_pending cmd_setup_commit setup_writable
Exit: 0
Output:
    what its question named, and a later run with no path named takes that one on.

    == scripts/sdlc.py:15050 drift
    What a newer plugin changed under a host's setup, read-only. `breaking` is what the plugin
    would now misread (a retired config key, an override lacking what the script reads, a doc the
    script can't parse); `refresh` the blocks of each host doc it can propose text for, with the
    doc as it would read (`proposed`); `report` the rest a person should see and decide.

    == scripts/sdlc.py:15254 drift_pending
    Whether `drift()` found anything setup would draft from: the one rule `readiness`'s
    `complete` and `setup_nudge()` share, so setup never says complete while status sends the
    person to it.

    == scripts/sdlc.py:15270 setup_nudge
    One line for status (and the hook) when setup has something to do since the plugin it last
    recorded: no record, one that won't read, or one older than the running plugin with
    `drift_pending()`. None when the repo isn't set up, the record is current (one file read, no
    drift), or an older record's drift is clean, which is where setup would stop at `complete`.
    A drift that can't be read keeps the line. A refresh already proposed (554) is what it waits on
    instead, read from its record alone, whatever the versions say.

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**Setup:"); e = t.index("\n\n", s)
    new = """**Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
    writes, and `drift` compares three ways (the default now, the recorded hash, the host's text), so a
    block the host changed is never proposed. `status`'s nudge (`setup_nudge()`) and `complete` share
    one rule (`drift_pending()`), so a release that changed nothing leaves no nudge. `breaking` is only
    what the plugin would now misread: rename or drop a config key, or make the script read a new
    template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the same change.
    `git.attribution` has no default on purpose: unset is a question setup asks. `readiness`'s
    `complete` errs towards false: a wrong true skips a host's setup without a word. The `setup` case's
    fixture must stay complete (`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a
    problem: `vet --strict` refuses. Setup's one yes also commits what it wrote, only paths
    `setup_writable()` allows and never the tree whole (`cmd_setup_commit()`); it never pushes the base
    branch and is never in `READ_ONLY`. REFERENCE.md, *After an update*; `cmd_record()`,
    `cmd_readiness()`."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    grep -n "SETUP_SUBJECTS" scripts/sdlc.py | head -2; grep -n "literal pathspec\|literal" scripts/sdlc.py | sed -n 1,5p | grep -i pathspec
Exit: 0
Output:
    9684:SETUP_SUBJECTS = (
    14723:    `SETUP_SUBJECTS` (the first setup's when `HEAD` holds no config, else a refresh naming this
    14707:            ["git", "-C", str(home), "--literal-pathspecs", *args],
    14712:            _git(home, "--literal-pathspecs", "reset", "-q", "--", *paths)
    [This command modified 1 file you've previously read: AGENTS.md. Call Read before editing.]

### Call 61

Command:
    sed -n 14740,14820p scripts/sdlc.py | grep -n "_main_lock" | head -2; grep -n "readiness\b.*SKILL.md\|SKILL.md alone" skills/setup/SKILL.md docs/REFERENCE.md | head -3
Exit: 0
Output:
    59:    with closing._main_lock(home):

### Call 62

Command:
    python3 /tmp/579doc.py scripts/run_records.py MODULE | head -25; grep -n "KEPT_APART" tests/test_modules.py | head -2
Exit: 0
Output:
    holds no copy: a record the factory adds or changes is read here alone, under one name, and
    `tests/test_modules.py` refuses a second definition of any of its names in the factory's scripts.
    The reader of a seed group's private folder, `.sdlc/reports/seeds/<lead>/`, which the board shows
    before any change exists, lives here too; nothing else in core opens one of those files its own
    way or spells its name (`tests/test_modules.py`). `status`, the hand gate and `vet` read through
    it in `sdlc.py`, and the board, close's measure step and the retrospective's `autonomy` and `spec`
    through `sdlc`'s binding, as `sdlc.run_records.<name>`; `factory.py` reads it as
    `run_records.<name>`, and the modules bound to it as `factory.run_records.<name>`.

    What lives here: each constant, regex and path that names or reads a record, and each function
    that turns a record's text, or a change folder's record files, into fields, beside core's own
    readers over them (`reading()`, `card_reading()`, `run_counts()` and the rest). What stays in
    `sdlc.py`: core's own rules over those fields (`needs_of()`, `column()`, `seen_stage()`,
    `answered()`, `decide_step()`, `FACTORY_STOP_NEEDS`), the hand gate's runner and writer, and the
    copies of what isn't a run's record (`factory.toml`'s slots and `[ui]`). A few names are defined
    both here and in a factory script for different things (`landing()`, `gate_kind()`,
    `look_mark()` and the rest): `tests/test_modules.py` lists each pair in `KEPT_APART`, with how
    the two mean different things. A factory name that differed only in what it was given reads
    2323:KEPT_APART = {
    2396:    """495 R5: no factory script defines a name the module defines, but the pairs `KEPT_APART`

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**Modules loaded by path.**"); e = t.index("\n\n", s)
    new = """**Modules loaded by path.** The trackers and every other module in `scripts/` are loaded by path,
    never imported: `uv run --script` and the tests put different directories on `sys.path`. `retro.py`,
    `board.py` (loaded only when `board` runs), `closing.py`, `updates.py`, `ci_reading.py`,
    `pr_reading.py`, `upstream.py`, `pull_review.py`, `register_file.py` and `register_github.py` are
    bound to a live view of `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's
    stand-in reaches them; the factory's modules are bound the same way to `factory.py`'s, as
    `factory.<name>`. `metrics.py`, `indicators.py` and `run_records.py` are pure: no subprocess and no
    import of `sdlc.py`. `run_records.py` is the one reader of a factory run's records, loaded by both
    scripts (*The factory*, below). `closing.py`, `landing.py` and `train.py` are apart so `[review]
    sensitive` can name them: a function lives there when it is that job's named entry, or only code
    there calls it (`tests/test_modules.py`). Each module's docstring is its contract."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    for m in landing train patch_round; do python3 /tmp/579doc.py plugins/factory/scripts/$m.py MODULE | grep -c "factory\.train\.\|factory\.<name>\|live view"; done
Exit: 0
Output:
    3
    2
    1

### Call 64

Command:
    python3 /tmp/579doc.py scripts/board.py MODULE | head -50; python3 /tmp/579doc.py scripts/sdlc.py hand_gate seen_stage cmd_gate column; python3 /tmp/579doc.py scripts/board.py train_run_held cmd_board seed_drafts register
Exit: 0
Output:
    own state, in its branch's commits or, in a worktree of its own, its uncommitted edits. None
    when neither says more, and always for a factory run, whose stage line the factory moves
    itself.

    == scripts/board.py:315 register
    The register as `status` ranks it (287): one `next_up()` call on the changes `status`
    passes it (`analyze()`'s `holding`), reshaped and never re-ranked. `count` is its `startable`
    (455 R2: the ready ideas and bugs and the open nits no change or seed draft holds, never a
    waiting seed), `groups` its `all`, in order, each nit row given the `ready` group, so the
    drawer still lists every open entry, and `next` its first item, or None. A register that won't
    read is a `problem`, never a 500.

    == scripts/board.py:380 train_run_held
    Whether another process holds the train's run lock now (`sdlc.train_run_held()`, which
    `status` asks too).

    == scripts/board.py:1724 cmd_board
    Serve the board until stopped. This repo's board already on `port` is reported, not
    doubled; another repo's board (or one too old to name its repo) is a refusal naming the port,
    as is anything else on it.

### Call 65

Command:
    python3 /tmp/579doc.py scripts/board.py MODULE | sed -n 50,90p; python3 - <<'EOF'
    t=open("AGENTS.md").read()
    for k in ("**The board:","**The register:","**Ship.**"):
        s=t.index(k); print(t[s:t.index("\n\n",s)]); print()
    EOF
Exit: 0
Output:
    uncommitted register edit, and `drop` a held entry. Design notes are never in it (`FILED_NOTES`,
    `test_nothing_else_names_the_notes`). REFERENCE.md, *`.sdlc/work/` and worktrees*.

    **Ship.** Context docs are checked at ship, not close: `sdlc.py context` lists them, and ship
    shows an edit with its findings and commits it with the change; close has no `Edit`. Ship reads a
    change through one read-only `preflight` call and asks the question `preflight --question` words
    (`ship_question()`), never one worded by hand. A new list ship needs is a new part of
    `cmd_preflight()`, not a new command in the skill; what only some runs need is a side file
    `preflight`'s `branches` names (`SHIP_BRANCHES`), while the WAIT and every rule that binds each
    run stay in `SKILL.md`. Ship, the factory's `carry`, and its `land --close` write `findings.md`,
    and `sdlc.py` only reads it (`findings_entries()`); `fix` never reaches a commit. `[review]
    sensitive` and `irreversible` are matched by the script (`risk_paths()`), never judged by a skill,
    and read from the base branch's config, so a change can't lighten its own review; risk never
    changes a tier. The fresh review is `agents/reviewer.md` (`sdlc:reviewer`). The further passes
    `preflight`'s `passes` part names (`_passes_report()`, never on a factory run) are four more core
    agents, `sdlc:security`, `sdlc:docs`, `sdlc:ui` and `sdlc:ux`, and the behaviour check, ship's own
    session running each command behind the person's prompt. Every core agent has `Read`, `Grep` and
    `Glob` and nothing that writes. Acceptance checks (`acceptance()`)
    run only through `accept`, and are never rerun by a later change. REFERENCE.md, *`.sdlc/work/` and
    worktrees* and *Risky paths*.

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**The board:"); e = t.index("\n\n", s)
    new = """**The board: `scripts/board.py`.** It writes nothing, `stage:` included, serves `127.0.0.1`
    alone, and is in neither `READ_ONLY` nor `ALLOW_RULES`: no model starts a server unasked. A change
    built by hand moves across its columns by what it touched, whether ship's review ran, and whether
    `sdlc.py gate` left a green record on the build as it stands (`seen_stage()`, `cmd_gate()`), never
    by a stage the board stamps. Its columns name the state of the work, the same for either tool, by
    `column()`, which lives in `sdlc.py` beside `needs_of()`, so `status` prints its sections by the
    same rule without loading the board. It reads a factory run's files through
    `scripts/run_records.py`, and the page builds every node with `textContent`, never from a string of
    HTML. A seed group the factory drafts is a card, never a change (`seed_drafts()`). Its docstring;
    REFERENCE.md, *`.sdlc/work/` and worktrees* (The board)."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    python3 /tmp/579doc.py scripts/run_records.py seed_drafts | head; grep -n "test_hand_gate" scripts/sdlc.py | head -2
Exit: 0
Output:
    == scripts/run_records.py:3946 seed_drafts
    Every seed folder under the main checkout's SEEDS that is still a draft (`seed_draft()`), in
    name order; none when the folder isn't there or won't list.

    4612:# `machine_share()`), pinned to it by `tests/test_hand_gate.py`, the lock
    4648:# pinned to it by `tests/test_hand_gate.py`, the reading by behaviour. Read only while the factory

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py"); t = p.read_text()
    old = "`run_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a\nfile `/file` serves."
    assert old in t
    t = t.replace(old, "`run_records.seed_drafts()`: a card the page puts in Designing, never a change (so never given\nto `column()` or `needs_of()`), and never a file `/file` serves.")
    p.write_text(t, newline="\n")
    EOF
    python3 /tmp/579doc.py scripts/sdlc.py inbox_entries register_of cmd_inbox_commit held_entries next_entry_ids ref_matches | head -70
Exit: 0
Output:
    With `source`, an edit file (`edit_file()`), it makes the edits itself, through the register's
    backend (`register_of()`), on what the main checkout holds, which must have nothing uncommitted;
    so it gives the same commit from a change's worktree, whose own copy it never touches. When git
    refuses the commit, the register and the index are put back and the file is kept; once it is
    made, the file is removed (`drop_edit_file()`). Without `source` it records an edit made to the
    register by hand, from the main checkout alone, or the verdicts by themselves.

    A removed entry needs a reason, one of its kind's RETIRE_REASONS, on the file's `Retire` line
    or as `--reason <id>=<word>`: a bug's goes on an `Sdlc-Retired:` trailer, any other's on a
    `Reason <id>:` body line; an entry being built, or a nit an open change takes in
    (`_nit_claims()`), is never removed here. Each `--triaged` verdict adds an `Sdlc-Triaged:`
    trailer, and `Triage #N` to the subject; with nothing else to record, the commit is empty.

    `notes` names the entries this commit files that have design notes (545): the skill writes
    each beside the edit file first (`notes_beside()`), and once the commit is made they move to
    the filed path (`move_notes()`), or, on GitHub issues, are posted on the entry's issue (558
    R14); the report's `notes` gives where each went. Without `source`, it gives where each goes
    (`notes_paths()`), for the skill to write. An id it doesn't file is refused. A retired entry's
    notes are removed after its commit (`remove_filed_notes()`). The commit never holds one.

### Call 68

Command:
    grep -n "^REGISTER_SENDS" -B5 scripts/*.py | head; grep -n "^FILED_NOTES" -B4 scripts/sdlc.py | head
Exit: 0
Output:
    scripts/register_github.py-61-
    scripts/register_github.py-62-# Bound by `sdlc.py` right after it loads this file.
    scripts/register_github.py-63-sdlc = None
    scripts/register_github.py-64-
    scripts/register_github.py-65-REGISTER_CACHE = "sdlc-register.json"
    scripts/register_github.py:66:REGISTER_SENDS = "sdlc-register-sends.json"

### Call 69

Command:
    grep -n "REGISTER_SENDS" scripts/*.py | head -4; grep -n "FILED_NOTES" scripts/sdlc.py | head -3
Exit: 0
Output:
    scripts/register_github.py:37:  `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
    scripts/register_github.py:66:REGISTER_SENDS = "sdlc-register-sends.json"
    scripts/register_github.py:399:    """`REGISTER_SENDS`: each write's key, to `{state, number, comment}`."""
    scripts/register_github.py:400:    return _load(sdlc.main_root(home), REGISTER_SENDS)
    1042:            "notes": str(home / run_records.FILED_NOTES),
    12409:# A seed's design notes (545): `run_records.FILED_NOTES`, one ignored file a seed in the main
    12417:    return home / run_records.FILED_NOTES / f"{ident}.md"

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**The register:"); e = t.index("\n\n", s)
    new = """**The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one register of change requests,
    or GitHub issues by the base branch's `[register] backend` (558). Every entry is a seed, and its tag
    is its kind (`[idea]`, `[bug]` or `[nit]`), so say "seed" for any entry and "idea" for the kind. Ids
    come from `next_entry_ids()`, a space of their own. A reference is an id, bare, or a title, quoted
    (`ref_matches()`), but never match an entry by title alone. `sdlc.py` reads and changes it through
    one interface, `register_of()`'s backend: a skill reads with `entries` and hands `inbox-commit
    --from` the approved text, never opening the file. `inbox-commit` (`cmd_inbox_commit()`) is the only
    code that commits the register alone, always on the base branch in the main checkout, so an entry
    never rides on a change's branch, where a drop would lose it and every landing would conflict on it.
    Release, publish and measuring never read it. What ship and the factory's landing file or retire is
    held in the change's `entries.md` (`held_entries()`) until close files it; design notes are never
    in it (`FILED_NOTES`). REFERENCE.md, *`.sdlc/work/` and worktrees*."""
    p.write_text(t[:s] + new + t[e:], newline="\n")
    EOF
    python3 /tmp/579doc.py scripts/register_file.py MODULE | head -30
Exit: 0
Output:
    - `read(root, at=None)`: the entries as written, in the shape `sdlc.parse_entries()` reads, as they
      are now or at a commit; None when there is no register there. It raises `OSError` or
      `UnicodeDecodeError` for one it can't read.
    - `plan(home, edits, at=None, landing=False)`: what `edits` (`sdlc.register_edits()`) make of the
      register `read()` gives, writing nothing. A caller reads only the ids it `file`s, `update`s and
      `retire`s, those `gone` and `skipped` and in a `clash`, its `refusals`, and the entries `before`
      and `after` as `parse_entries()` gives them; the rest is this module's own. An edit that doesn't
      fit is refused. With `landing`, as close asks, a rerun is read as one: an entry already gone is
      `gone`, one filed already word for word is `skipped`, and one filed with other text is a `clash`.
    - `write(home, plan)`: make the plan the current register: `(undo, None)`, `undo` putting back what
      was there, or `(None, why)` when it changed since the plan read it.
    - `files(plan)`: what the caller's commit must hold, text by path.

    What is true of any backend stays with its callers: the lock, what an entry must hold
    (`entry_problems()`), the reasons, what an open change claims, and the commit. An edit touches its
    own entry's lines and leaves every other byte, a line's ending included.

    `sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names right
    after, as it does `closing.py`, so a test's stand-in reaches it; `tests/test_modules.py` holds the
    line between the two. This repo lists the file in `[review] sensitive`: close files through it.

### Call 71

Command:
    python3 /tmp/579doc.py scripts/sdlc.py cmd_ship cmd_drop same_ref | grep -n -i "register\|entr\|title\|==" 
Exit: 0
Output:
    1:== scripts/sdlc.py:2444 same_ref
    2:Whether two references name the same thing as written: id to id, title to title.
    4:== scripts/sdlc.py:7113 cmd_ship
    9:The register is never edited here: close retires the seeds and bugs the change names and files
    10:what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
    19:== scripts/sdlc.py:7770 cmd_drop
    27:stamp, the change's design notes go back to each seed it names that the register still holds

### Call 72

Command:
    python3 /tmp/579doc.py scripts/sdlc.py cmd_drop; grep -n "entries.md" scripts/sdlc.py | grep -i "drop\|refus" | head -5
Exit: 0
Output:
    == scripts/sdlc.py:7770 cmd_drop
    Record a change as dropped on its own branch: stamp `stage: dropped` and `dropped_at:` in
    place, and commit its folder with the state `new` wrote beside it. Close then lands the record
    on main, or, with `[git] land = "pr"` there, leaves it on the change's issue alone, which the
    report's `question` then says (`closing.drop_clause()`). The reason is the human's prose,
    written by /sdlc:drop before this runs: refused without it, and refused while anything else in
    the worktree is uncommitted, which is the human's to commit or discard. A shipped change is
    refused too, unless it waits on a pull request that never merged (`_undroppable()`). Before the
    stamp, the change's design notes go back to each seed it names that the register still holds
    (`notes_to_return()`, 545), whose ids are the report's `notes`, under `check_only` too.

    7127:    what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
    12798:    `entries.md` (`held_entries()`). A dropped change claims nothing."""

### Call 73

Command:
    sed -n 7124,7130p scripts/sdlc.py; sed -n 7790,7860p scripts/sdlc.py | grep -n "held\|entries" | head
Exit: 0
Output:
        ones included, and each untracked path `add` names, but never one `leave` names. Any other
        untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246).
        The register is never edited here: close retires the seeds and bugs the change names and files
        what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
        says what close will do. Runs after ship's WAIT; every refusal comes before the first write,
        and a rerun is harmless. Never commits. After a yes to `Fix …, then commit`, `fixed` names the
        findings the yes approved fixing and `through` the highest id the question was asked over: it
    31:    # A `Drop` commit keeps the base's tree, so an entry held here would never be filed.
    33:        held = held_entries((path / ENTRIES).read_text(encoding="utf-8", errors="replace"))
    34:        if held["ids"]:
    36:                f"{rel}/{ENTRIES} holds {', '.join(held['ids'])}, which a drop would never file: "

### Call 74

Command:
    python3 /tmp/579doc.py scripts/sdlc.py cmd_preflight risk_paths acceptance | head -60
Exit: 0
Output:
    A check whose section sets its own limit holds it as `timeout`; `_limited()` fills in the
    rest. Never raises: an unreadable or malformed file is a problem, and a section with one is
    left out.

    == scripts/sdlc.py:4080 risk_paths
    The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
    it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`.

    == scripts/sdlc.py:13447 cmd_preflight
    Everything /sdlc:ship's Step 0 looks up about a change, as one JSON object: its undone
    items, the nits its diff touches, the issues it would close, its acceptance checks, the
    findings an earlier run of its review left, the sensitive and irreversible paths it touches,
    the context docs its diff could have made wrong, each part as its own command gives it, and
    `decisions`, a factory run's open ledger lines (`run_records.open_ledger()`, 254),
    then `branches`, the files beside ship's skill that these call for, `untracked`, the untracked
    paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
    CI on the base branch's tip (`base_ci()`, with `CI_FRESH`, so a landing's preflights share one
    call); neither of the last two ever adds a problem. Writes no artifact, only the CI cache in
    the git common dir, so it is allowed without a prompt. Exits 1 when a part reports problems,
    after printing every part.

### Call 75

Command:
    ls agents; for s in $(ls agents | sed 's/\.md//'); do grep -c "sdlc:$s\b" AGENTS.md; done
Exit: 0
Output:
    docs.md
    insight.md
    reviewer.md
    security.md
    ui.md
    ux.md
    1
    0
    1
    1
    1
    1

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    old = """The report is from history but for the person's answers, the day's insights and experience drafts,
    never committed."""
    new = """The report is from history but for the day's insights, each from an `sdlc:insight` agent, and the
    person's rating, drafts never committed."""
    assert old in t; t = t.replace(old, new)
    s = t.index("**Ship.**"); e = t.index("\n\n", s)
    new = """**Ship.** Context docs are checked at ship, not close: `sdlc.py context` lists them, and ship
    commits an edit with the change; close has no `Edit`. Ship reads a change through one read-only
    `preflight` call and asks the question `preflight --question` words (`ship_question()`), never one
    worded by hand. A new list ship needs is a new part of `cmd_preflight()`, not a new command in the
    skill; what only some runs need is a side file `preflight`'s `branches` names (`SHIP_BRANCHES`),
    while the WAIT and every rule that binds each run stay in `SKILL.md`. `sdlc.py` only reads
    `findings.md` (`findings_entries()`). `[review] sensitive` and `irreversible` are matched by the
    script (`risk_paths()`) from the base branch's config, so a change can't lighten its own review;
    risk never changes a tier. The fresh review is `sdlc:reviewer`; the further passes `preflight`'s
    `passes` part names (`_passes_report()`) are four more core agents, `sdlc:security`, `sdlc:docs`,
    `sdlc:ui` and `sdlc:ux`, and the behaviour check. Every core agent has `Read`, `Grep` and `Glob` and
    nothing that writes. Acceptance checks run only through `accept`, and are never rerun by a later
    change. REFERENCE.md, *`.sdlc/work/` and worktrees* and *Risky paths*."""
    t = t[:s] + new + t[e:]
    p.write_text(t, newline="\n")
    EOF
    python3 /tmp/579doc.py scripts/sdlc.py _passes_report | head -20; grep -n "fix\` never\|never reaches a commit" scripts/sdlc.py skills/ship/*.md | head -3
Exit: 0
Output:
    == scripts/sdlc.py:13325 _passes_report
    Which of ship's passes apply to change `path`, each `{"applies", "why"}`, `ui` with the
    `shots` it can read (`_current_shots()`): `security` on a deep diff (`risk`), `behaviour` on a
    Tier 2 with a filled spec, `ui` when the base branch's `[ui]` is complete and the diff touches
    its paths. `why` says why one doesn't apply, or why `ui` has no shots, with none taken the
    command that takes them when `sdlc-factory` is enabled. Writes nothing.

### Call 77

Command:
    grep -rn "never reaches a commit\|\`fix\`" scripts/sdlc.py docs/REFERENCE.md docs/CONTRIBUTING.md | head -5; grep -n "factory run" scripts/sdlc.py | grep -i pass | head -3; grep -n "behaviour check" docs/REFERENCE.md skills/ship/SKILL.md | head -3; grep -n "carry\b.*findings\|findings.md.*carry" docs/REFERENCE.md plugins/factory/README.md | head -3
Exit: 0
Output:
    docs/REFERENCE.md:1052:that stops reading it (`until`) and a `fix`: in `report` as `deprecated` while the plugin still
    docs/REFERENCE.md:1056:`key = value` line before the first table, its `fix` says what to do instead. Once the line is
    docs/REFERENCE.md:1887:its `Evidence:` (`path:line`), `Class:` and `Disposition:`: `open` until it is answered, `fix`
    docs/REFERENCE.md:1905:line the commit carries; `sdlc.py ship` refuses while a finding is `open` or `fix`, a deep
    docs/REFERENCE.md:1920:only when every `fix` finding is a nit. Each `sdlc.py findings NNN --shipping` records the review
    13339:        return {name: no("a factory run: its own reviewers ran") for name in PASS_NAMES}
    docs/REFERENCE.md:1894:`Security review:`, `Behaviour check:`, `UI review:` and `UX review:`. A behaviour check that ran
    docs/REFERENCE.md:3181:  line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write
    plugins/factory/README.md:1413:how the change was made. `findings.md` is written by `factory.py carry` at the approve step, and

### Call 78

Command:
    sed -n 1410,1418p plugins/factory/README.md; sed -n 1892,1898p docs/REFERENCE.md; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l
Exit: 0
Output:
    total so far, so a session counts once, at its last figure.

    All of it is committed with the change, at `/sdlc-factory:land` or `/sdlc:ship`, so history keeps
    how the change was made. `findings.md` is written by `factory.py carry` at the approve step, and
    rewritten by a rerun, which replaces only the sections a factory role raised; `land --close` adds
    its landing rounds' findings the same way, each `Class:` naming its landing round, and commits it
    with no `Sdlc-Findings` trailer, so `/sdlc:retro` compares the two ways of building from one
    record without counting the agents' review as yours.
    Since it is public, every record is filed in a form the repo's own scan accepts: this machine's
    path, the file's note says `Fresh review: ran` or `Fresh review: skipped, <why>`. Each of ship's
    further passes that applies (*Risky paths*) adds its own line, `ran` or `skipped, <why>`:
    `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`. A behaviour check that ran
    ends the file with an `## Evidence` section: each command on a `$ ` line, then the tail of its
    output, with no `exit:` line. `sdlc.py findings` reads it as evidence, never as a finding, and
    reports `Behaviour check: ran` with no command. A finding's `By:` line names
    who raised it: none on ship's own, `fresh` for the fresh-context reviewer, `ship-security`,
         296

### Call 79

Command:
    awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | awk 'BEGIN{RS="";FS="\n"}{print NF": "substr($1,1,50)}' | sort -rn | head -8; awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md scripts/sdlc.py scripts/closing.py scripts/retro.py scripts/board.py plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    scripts/sdlc.py: 7173: 101
    scripts/sdlc.py: 7195: 101
    scripts/sdlc.py: 7311: 101
    scripts/sdlc.py: 7447: 101
    scripts/sdlc.py: 11766: 101
    scripts/sdlc.py: 13669: 102
    scripts/sdlc.py: 13738: 101
    scripts/sdlc.py: 15511: 101
    scripts/sdlc.py: 15879: 101
    scripts/sdlc.py: 16086: 101
    scripts/sdlc.py: 16114: 101
    scripts/closing.py: 35: 101
    scripts/retro.py: 2644: 107
    scripts/retro.py: 2692: 106
    scripts/board.py: 42: 142
    plugins/factory/scripts/factory.py: 561: 102
    plugins/factory/scripts/factory.py: 3009: 101
    plugins/factory/scripts/factory.py: 4058: 102
    plugins/factory/scripts/factory.py: 6246: 101
    plugins/factory/scripts/factory.py: 11545: 101

### Call 80

Command:
    python3 - <<'EOF'
    for f in ["AGENTS.md","scripts/sdlc.py","scripts/closing.py","scripts/retro.py","scripts/board.py","plugins/factory/scripts/factory.py","plugins/factory/scripts/machine_pool.py"]:
        for n,l in enumerate(open(f,encoding="utf-8").read().splitlines(),1):
            if len(l)>100: print(f,n,len(l))
    EOF
    git diff --stat
Exit: 0
Output:
    AGENTS.md 167 101
    AGENTS.md 194 119
    scripts/retro.py 2644 105
    scripts/retro.py 2692 106
    scripts/board.py 42 142
     AGENTS.md                               | 376 ++++++++++++--------------------
     plugins/factory/scripts/factory.py      |  13 +-
     plugins/factory/scripts/machine_pool.py |   4 +-
     scripts/board.py                        |   4 +-
     scripts/closing.py                      |  17 +-
     scripts/retro.py                        |   3 +-
     scripts/sdlc.py                         |  18 +-
     7 files changed, 178 insertions(+), 257 deletions(-)

### Call 81

Command:
    sed -n 167p AGENTS.md; sed -n 194p AGENTS.md; sed -n 40,44p scripts/board.py; git diff -U0 scripts/retro.py | head
Exit: 0
Output:
    machine (`cmd_checkout()`). One yes covers the later runs unless what it named changed (`_covered()`,
    person's rating, drafts never committed. It runs the host's `retro.evidence`, `retro.indicators` and `retro.test_times`
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `run_records.seed_drafts()`: a card the page puts in Designing, never a change (so never given
    to `column()` or `needs_of()`), and never a file `/file` serves. `instructions` is the person's open instructions about the queue, as `status`
    lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485)
    and `name` (494) and `clarified_from` (497), the first of which the page shows in a panel above the
    diff --git a/scripts/retro.py b/scripts/retro.py
    index d89714ab..fe062ee5 100644
    --- a/scripts/retro.py
    +++ b/scripts/retro.py
    @@ -16 +16,2 @@ dropped as a last guard (`_scrub()`), so no host's name, path, title or prose re
    -an insight bundle or a report. Only `sdlc.py hosts` prints paths, to the terminal.
    +an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.
    +Only `sdlc.py hosts` prints paths, to the terminal.

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    reps = [("""now (`proposal_said()`, `scripts/pr_reading.py`). `sdlc.py checkout` rebuilds that record on another
    machine (`cmd_checkout()`). One yes covers the later runs unless what it named changed (`_covered()`,
    `_question()`).""", """now (`proposal_said()`, `scripts/pr_reading.py`). `sdlc.py checkout` rebuilds that record on
    another machine (`cmd_checkout()`). One yes covers the later runs unless what it named changed
    (`_covered()`, `_question()`)."""),
    ("""The report is from history but for the day's insights, each from an `sdlc:insight` agent, and the
    person's rating, drafts never committed. It runs the host's `retro.evidence`, `retro.indicators` and `retro.test_times`
    (`_evidence()`, the only place they run), so `retro` is not in `READ_ONLY`. Rework across changes
    is only what a change declares (`_rework()`).""", """The report is from history but for the day's insights, each from an `sdlc:insight` agent, and the
    person's rating, drafts never committed. It runs the host's `retro.evidence`, `retro.indicators`
    and `retro.test_times` (`_evidence()`, the only place they run), so `retro` is not in `READ_ONLY`.
    Rework across changes is only what a change declares (`_rework()`).""")]
    for a,b in reps:
        assert a in t; t = t.replace(a,b)
    p.write_text(t, newline="\n")
    p = Path("scripts/board.py"); t = p.read_text()
    a = """open instructions about the queue, as `status` lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485)
    and `name` (494)"""
    b = """open instructions about the queue, as `status` lists them (`sdlc.instructions()`, 434), ranked
    first, each with its `rank` and `check` (485) and `name` (494)"""
    assert a in t; t = t.replace(a, b); p.write_text(t, newline="\n")
    EOF
    sed -n 40,47p scripts/board.py
Exit: 0
Output:
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `run_records.seed_drafts()`: a card the page puts in Designing, never a change (so never given
    to `column()` or `needs_of()`), and never a file `/file` serves. `instructions` is the person's
    open instructions about the queue, as `status` lists them (`sdlc.instructions()`, 434), ranked
    first, each with its `rank` and `check` (485) and `name` (494) and `clarified_from` (497), the first of which the page shows in a panel above the
    Machine strip and the second it doesn't: the supervisor ledger read, never locked or written.
    A proposed change's card says what GitHub says of its pull request now (`pull_readings()`, 536):
    the newer of `status`'s cache, read and never written, and this process's own memory, which one

### Call 83

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_feature_map.py tests/test_modules.py tests/test_factory_seed.py tests/test_skills.py tests/test_host_cases.py tests/test_factory_docs.py tests/test_nothing_local.py 2>&1 | tail -15
Exit: 0
Output:
    [gw0] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/579-agents-md-map-of-pointers/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [168, 196] == []
    E
    E         Left contains 2 more items, first extra item: 168
    E         Use -v to get more diff

    tests/test_feature_map.py:366: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 1085 passed in 147.33s (0:02:27)

### Call 84

Command:
    sed -n 165,169p AGENTS.md; sed -n 193,198p AGENTS.md
Exit: 0
Output:
    decides from it and its own reading alone, while `status` and the board also say what GitHub says
    now (`proposal_said()`, `scripts/pr_reading.py`). `sdlc.py checkout` rebuilds that record on
    another machine (`cmd_checkout()`). One yes covers the later runs unless what it named changed
    (`_covered()`, `_question()`). A factory train proposes this way, one change at a time (`landing._pr_propose()`).
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.
    The report is from history but for the day's insights, each from an `sdlc:insight` agent, and the
    person's rating, drafts never committed. It runs the host's `retro.evidence`, `retro.indicators`
    and `retro.test_times` (`_evidence()`, the only place they run), so `retro` is not in `READ_ONLY`.
    Rework across changes is only what a change declares (`_rework()`). Its `surface` is built from the code, never a list
    kept by hand, and an item no record could show is `unmeasured`, never `unused`; `docs/FEATURES.md`
    and `docs/PROCESS.md` are the maps of it, checked by `tests/test_feature_map.py`. In the plugin's

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    reps = [("""(`_covered()`, `_question()`). A factory train proposes this way, one change at a time (`landing._pr_propose()`).
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.""",
    """(`_covered()`, `_question()`). A factory train proposes this way, one change at a time
    (`landing._pr_propose()`). REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring."""),
    ("""Rework across changes is only what a change declares (`_rework()`). Its `surface` is built from the code, never a list
    kept by hand, and an item no record could show is `unmeasured`, never `unused`; `docs/FEATURES.md`
    and `docs/PROCESS.md` are the maps of it, checked by `tests/test_feature_map.py`.""",
    """Rework across changes is only what a change declares (`_rework()`). Its `surface` is built from
    the code, never a list kept by hand, and an item no record could show is `unmeasured`, never
    `unused`; `docs/FEATURES.md` and `docs/PROCESS.md` are the maps of it, checked by
    `tests/test_feature_map.py`.""")]
    for a,b in reps:
        assert a in t; t = t.replace(a,b)
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -2; uv run --group dev ruff check scripts plugins/factory/scripts && uv run --group dev ruff format --check scripts plugins/factory/scripts | tail -2; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 1.43s
    E501 Line too long (144 > 100)
      --> scripts/board.py:45:101
       |
    43 | …m (`sdlc.instructions()`, 434), ranked
    44 | … (494) and `clarified_from` (497), the
    45 | …ne strip and the second it doesn't: the supervisor ledger read, never locked or written.
       |                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    46 | …ll request now (`pull_readings()`, 536):
    47 | …nd this process's own memory, which one
       |

    Found 1 error.
         297
    [This command modified 1 file you've previously read: AGENTS.md. Call Read before editing.]

### Call 86

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1; git diff --stat
Exit: 0
Output:
    All checks passed!
    487 files already formatted
     AGENTS.md                               | 375 ++++++++++++--------------------
     plugins/factory/scripts/factory.py      |  13 +-
     plugins/factory/scripts/machine_pool.py |   4 +-
     scripts/board.py                        |  11 +-
     scripts/closing.py                      |  17 +-
     scripts/retro.py                        |   3 +-
     scripts/sdlc.py                         |  18 +-
     7 files changed, 182 insertions(+), 259 deletions(-)

### Call 87

Command:
    git grep -n -i "400 lines\|AGENTS.md's \*\|Writes before a WAIT\|five writes" -- README.md docs/ plugins/factory/README.md | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 88

Command:
    git grep -n "AGENTS.md" -- README.md docs/ plugins/factory/README.md | grep -i "architecture\|map\|block" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 89

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 579
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/579-agents-md-map-of-pointers/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 90

Command:
    python3 - <<'EOF'
    t=open("AGENTS.md").read(); s=t.index("**The factory: `plugins/factory/`.**"); print(t[s:t.index("\n\n",s)])
    EOF
    grep -n "STEPS" plugins/factory/README.md | head -3
Exit: 0
Output:
    (`factory_enabled()`). `factory.py` never imports `sdlc.py`, nor `sdlc` runs `factory.py`: each
    reads the other's files with copies of its parsing, pinned by tests, and the factory README's *What
    sdlc reads and writes of the factory's* lists all `sdlc` touches; a run's records alone are read in
    `scripts/run_records.py`, which both load. Agents that judge have no Write; only the builder and the
    resolver edit, no agent commits, and no agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it runs
    `claude`, and `_run_check()` the one place it runs a host's command, but for `open-seed`'s
    `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:`
    line is a signal alone. Every child gets `child_env()`, built on `host_env()`, and every git call
    `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`; a
    batch lands as a train (`train.py`), its `train --run` stopped between steps by `--cancel`. No agent
    edits an approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits),
    and `tell` and `instruct` are refused in an agent's session. A record is a
    verdict only while the records ledger vouches for it (`vouched()`), and the landing approves itself
    only when no change carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`,
    `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and
    `run_state.py` are each loaded by path and bound to `factory.py`'s names, each one's docstring its
    rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step.
    851:Every step `verdicts` can name (`STEPS` in `factory.py`), the stage the change is at, what moves it
    1582:(`AUTOPILOT_STEPS`), a change waiting at `stage: plan` until every change it `depends_on` has its

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    old = """edits an approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits),
    and `tell` and `instruct` are refused in an agent's session. A record is a
    verdict only while the records ledger vouches for it (`vouched()`), and the landing approves itself
    only when no change carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`,"""
    new = """edits an approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits),
    and `tell` and `instruct` are refused in an agent's session. A record is a verdict only while the
    records ledger vouches for it (`vouched()`), and the landing approves itself only when no change
    carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`,"""
    assert old in t; t = t.replace(old, new); p.write_text(t, newline="\n")
    EOF
    awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | awk 'BEGIN{RS="";FS="\n"}{print NF}' | sort -rn | head -1
Exit: 0
Output:
    21

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    old = """**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled
    (`factory_enabled()`). `factory.py` never imports `sdlc.py`, nor `sdlc` runs `factory.py`: each"""
    new = """**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    and `factory.py`'s docstring describe it. `sdlc`'s copy never loads it (`test_sdlc_loads_nothing_
    from_plugins`) and knows only whether it is enabled (`factory_enabled()`). `factory.py` never
    imports `sdlc.py`, nor `sdlc` runs `factory.py`: each"""
    assert old in t; t = t.replace(old, new); p.write_text(t, newline="\n")
    EOF
    echo
Exit: 0
Output:
    (Bash completed with no output)

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("AGENTS.md"); t = p.read_text()
    t = t.replace("(`test_sdlc_loads_nothing_\nfrom_plugins`)", "(`test_sdlc_loads_nothing_from_plugins`)")
    s = t.index("**The factory: `plugins/factory/`.**"); e = t.index("\n\n", s)
    block = " ".join(t[s:e].split())
    new = "\n".join(textwrap.wrap(block, 100, break_long_words=False, break_on_hyphens=False))
    t = t[:s] + new + t[e:]
    p.write_text(t, newline="\n")
    print(new); print(len(new.splitlines()))
    EOF
    awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l
Exit: 0
Output:
    `factory.py` never imports `sdlc.py`, nor `sdlc` runs `factory.py`: each reads the other's files
    with copies of its parsing, pinned by tests, and the factory README's *What sdlc reads and writes of
    the factory's* lists all `sdlc` touches; a run's records alone are read in `scripts/run_records.py`,
    which both load. Agents that judge have no Write; only the builder and the resolver edit, no agent
    commits, and no agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it runs `claude`,
    and `_run_check()` the one place it runs a host's command, but for `open-seed`'s `worktree_setup`,
    `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a signal
    alone. Every child gets `child_env()`, built on `host_env()`, and every git call `git_env()`.
    `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`; a batch lands as
    a train (`train.py`), its `train --run` stopped between steps by `--cancel`. No agent edits an
    approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits), and
    `tell` and `instruct` are refused in an agent's session. A record is a verdict only while the
    records ledger vouches for it (`vouched()`), and the landing approves itself only when no change
    carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`, `patch_round.py`,
    `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and `run_state.py` are
    each loaded by path and bound to `factory.py`'s names, each one's docstring its rules, and the
    README's *Mechanism* names each; `STEPS` and the README's table bound every step.
    21
         297

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("AGENTS.md"); t = p.read_text()
    s = t.index("**The factory: `plugins/factory/`.**"); e = t.index("\n\n", s)
    block = " ".join(t[s:e].split())
    old = "`sdlc-factory`, optional by being installed or not; its README and `factory.py`'s docstring describe it."
    assert old in block
    block = block.replace(old, "`sdlc-factory`, optional by being installed or not, described by its README.")
    new = "\n".join(textwrap.wrap(block, 100, break_long_words=False, break_on_hyphens=False))
    t = t[:s] + new + t[e:]
    p.write_text(t, newline="\n")
    print(len(new.splitlines()))
    EOF
    awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | awk 'BEGIN{RS="";FS="\n"}{print NF}' | sort -rn | head -1; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l
Exit: 0
Output:
    20
    20
         296

### Call 95

Command:
    uv run --quiet --script scripts/sdlc.py accept 579 2>&1 | tail -15
Exit: 0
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
      "base": "82ad33857f40914b7c858432fde205c9d794b511",
      "problems": [],
      "warnings": []
    }

### Call 96

Command:
    d=$(mktemp -d) && git show HEAD:AGENTS.md > "$d/AGENTS.md" && sh -c 'cd "$1" && arch() { awk "/^## Architecture\$/{f=1} /^## Invariants the tests enforce\$/{f=0} f" "$1"; }; lines=$(arch AGENTS.md | wc -l); longest=$(arch AGENTS.md | awk "BEGIN{RS=\"\";FS=\"\\n\"} {if (NF > m) m = NF} END {print m}"); echo "lines=$lines longest=$longest"; test "$lines" -le 310 && test "$longest" -le 20' _ "$d"; echo "exit=$?"; rm -rf "$d"
Exit: 0
Output:
    lines=     400 longest=30
    exit=1

### Call 97

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_seed.py::test_seed_commands_are_documented tests/test_modules.py::test_the_readme_names_cores_reads_of_the_factory tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_skills.py -k "agents_md or factory or train or probe or documented or cores_reads or feature" 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 94%]
    ........                                                                 [100%]
    152 passed, 510 deselected in 3.69s

### Call 98

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 579 2>&1 | grep -v "❯\|^$" | tail -12
Exit: 0
Output:
    The directory also runs a safety scan and a policy review that this command does not.
    ✔ Validation passed
    Validating plugin manifest: <path-to-clone>/.claude/worktrees/579-agents-md-map-of-pointers/plugins/factory/.claude-plugin/plugin.json
    Provides:
    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    Plugin directory checks for <path-to-clone>/.claude/worktrees/579-agents-md-map-of-pointers/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    ⚠ Found 1 plugin directory warning:
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m
    These plugin directory checks do not change the result below.
    The directory also runs a safety scan and a policy review that this command does not.
    ✔ Validation passed

### Call 99

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 579 >/dev/null 2>&1; echo "exit=$?"
Exit: 0
Output:
    exit=0

### Call 100

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 579
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/579-agents-md-map-of-pointers/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 16f7e949-c004-4b7a-a433-7812bbf9c2b1
Task: mend
Replaced: bac2427001e4ef33

### Call 1

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_feature_map.py tests/test_modules.py tests/test_factory_seed.py tests/test_skills.py tests/test_host_cases.py tests/test_factory_docs.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 19%]
    ........................................................................ [ 26%]
    ........................................................................ [ 33%]
    ........................................................................ [ 39%]
    ........................................................................ [ 46%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 66%]
    ........................................................................ [ 72%]
    ........................................................................ [ 79%]
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    1086 passed in 145.84s (0:02:25)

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
    494 files already formatted

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py accept 579
Exit: 0
Output:
      "checks": [
        {
          "name": "The Architecture section runs to about 300 lines, no block over 20",
          "command": "arch() { awk '/^## Architecture$/{f=1} /^## Invariants the tests enforce$/{f=0} f' \"$1\"; }\nlines=$(arch AGENTS.md | wc -l)\nlongest=$(arch AGENTS.md | awk 'BEGIN{RS=\"\";FS=\"\\n\"} {if (NF > m) m = NF} END {print m}')\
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
      "base": "82ad33857f40914b7c858432fde205c9d794b511",
      "problems": [],
      "warnings": []
    }

### Call 5

Command:
    ! git grep -n -i -e "AGENTS.md.*architecture" -e "architecture.*AGENTS.md" -e "400 lines" -e "Writes before a WAIT" -e "five writes" -- README.md docs/ plugins/factory/README.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 6

Command:
    ! git grep -n -i -e "AGENTS.md.*architecture" -e "architecture.*AGENTS.md" -e "400 lines" -e "Writes before a WAIT" -e "five writes" -- README.md docs/ plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

