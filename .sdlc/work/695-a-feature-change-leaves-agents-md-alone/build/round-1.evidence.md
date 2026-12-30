# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bab88c0e-7506-4fbc-b898-e1810b017e78
Task: build

### Call 1

Command:
    ls .sdlc/work/695-*/ && cat .sdlc/work/695-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
       Point at `test_only_the_named_steps_push`, which already holds every caller.
    4. **Modules, core agents and the skills that write.** Keep how a module is loaded and bound, and
       point at CONTRIBUTING.md's *Layout*, the factory README's *Mechanism*, `agents/` and the test's own
       list. Their tests keep holding those places and stop reading `AGENTS.md`.
    5. **The other blocks** (*Landing through a pull request*, *The factory*, *Autopilot*,
       *Retrospectives*, *Setup*, *The register*): keep the boundary and what a session must not break,
       and cut the steps, field names and change numbers that the pointer already gives.

    Before cutting a sentence, find it where the pointer leads. Where it isn't there, move it in the same
    words. Then go through the 22 changes, by `git log -- AGENTS.md` since 579, and write the table into
    `notes.md`.

    ## Open questions

    - Two open groups are about to change nearby text (`2026-12-30-69` and `739`). Whichever lands second
      resolves it. Is that fine? Recommended: yes, since neither has edited `AGENTS.md` so far.
    ?? .sdlc/work/
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked

### Call 2

Command:
    ls -R .sdlc/work/695-*/build .sdlc/work/695-*/runs | head; wc -l AGENTS.md; git grep -n "AGENTS" -- tests/ | grep -v "^tests/fixtures" | head -80
Exit: 0
Stages: 0 0 0
Output:
    tests/test_metrics.py:2960:    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600, [])
    tests/test_metrics.py:2964:    old = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, {"decide": STALL_TIMED["decide"]},
    tests/test_metrics.py:2967:    new = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600, busy)
    tests/test_metrics.py:2982:    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 10**6, 0, 600, [])
    tests/test_metrics.py:2986:    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, {"hold": [(_t(70), _t(110))]}, 0, 0,
    tests/test_metrics.py:2995:    got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600,
    tests/test_modules.py:915:    """312 R12: AGENTS.md's *Modules loaded by path* names the four modules, and AGENTS.md
    tests/test_modules.py:918:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_modules.py:932:        assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"
    tests/test_modules.py:949:    """690: AGENTS.md's *Modules loaded by path* names each landing module (726: `land_change.py`
    tests/test_modules.py:950:    too), and CONTRIBUTING.md's Layout has a row for each. AGENTS.md's push rules still name their
    tests/test_modules.py:953:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_modules.py:1285:    """292 R10: the factory README and AGENTS.md name `evidence.py` and leave its rules to its
    tests/test_modules.py:1288:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:1342:    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
    tests/test_modules.py:1343:    and `host_env()`, AGENTS.md `git_env()` too, and leave the park's rules to the module's
    tests/test_modules.py:1346:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:1353:    assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"
    tests/test_modules.py:1412:    """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
    tests/test_modules.py:1415:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):

### Call 3

Command:
    git grep -n -E 'AGENTS\.md' -- 'tests/*.py' | grep -v -E 'test_config_resolution|test_factory_docs.py:(12|13|16|25|26|27|29)' ; git grep -n -E 'AGENTS\.md|"AGENTS' -- scripts plugins/factory/scripts | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_skills.py:2928:                ROOT / "AGENTS.md"):  # fmt: skip
    tests/test_skills.py:3084:    "AGENTS.md",
    tests/test_skills.py:3097:    # 507 R5: the stops a run mends moved from AGENTS.md to the factory README's Mechanism.
    plugins/factory/scripts/factory.py:1623:CONTEXT_DEFAULT = ("CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md")
    plugins/factory/scripts/factory.py:1658:    name; (c) a `CLAUDE.md` or `AGENTS.md` sits above a changed path; (d) an earlier round ran
    plugins/factory/scripts/factory.py:1670:            if any((root / parent / n).is_file() for n in ("CLAUDE.md", "AGENTS.md")):
    scripts/pull_review.py:78:# a case-insensitive disk opens `claude.md` for `CLAUDE.md`, and one with a long s for `AGENTS.md`.
    scripts/pull_review.py:96:# What would say an agent wrote the review (AGENTS.md): a trailer, or the harness's own line.
    scripts/sdlc.py:321:        # The host's invariants, which /sdlc:spec designs inside. AGENTS.md when there is no
    scripts/sdlc.py:326:        # CLAUDE.md or AGENTS.md above a changed path joins these on its own (`context`).
    scripts/sdlc.py:327:        "context": ["CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md"],
    scripts/sdlc.py:865:    """With no CLAUDE.md, the policy is an AGENTS.md if there is one, unless the host set
    scripts/sdlc.py:869:    agents_only = not (root / "CLAUDE.md").is_file() and (root / "AGENTS.md").is_file()
    scripts/sdlc.py:871:        cfg["docs"]["policy"] = "AGENTS.md"
    scripts/sdlc.py:15129:    changed path or its file name, (c) a `CLAUDE.md` or `AGENTS.md` sits above one, or (e) one
    scripts/sdlc.py:15141:            if any((checkout / parent / n).is_file() for n in ("CLAUDE.md", "AGENTS.md")):
    scripts/sdlc.py:16284:        else "no CLAUDE.md or AGENTS.md: sessions start with no context here",
    scripts/sdlc.py:17622:    `docs`: every `docs.context` file that exists, plus each CLAUDE.md or AGENTS.md in a folder
    scripts/sdlc.py:17624:    folder has both: a CLAUDE.md importing AGENTS.md can still say things of its own. `stale`:
    scripts/sdlc.py:17675:                for name in ("CLAUDE.md", "AGENTS.md"):

### Call 4

Command:
    git grep -n -iE 'def test_.*agents|AGENTS_MD|POLICY_DOC|"AGENTS"' -- 'tests/*.py' | head -30; git grep -n -E 'ROOT / "AGENTS|_read\("AGENTS|AGENTS\.md"\)' -- tests | wc -l
Exit: 0
Stages: 0 0
Output:
    tests/test_autopilot.py:2583:    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    tests/test_autopilot.py:2614:    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    tests/test_autopilot.py:2791:    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    tests/test_autopilot.py:2798:def test_a_real_step_passes_by_autopilot_and_an_agents_env_never_does(
    tests/test_board.py:6014:    assert got["agents"] == {"used": 1, "size": 4} and got["small"] is None, got
    tests/test_board.py:6016:               "agents": {"used": 0, "size": 4}}  # fmt: skip
    tests/test_config_resolution.py:56:def test_a_missing_policy_doc_is_reported_not_defaulted(tmp_path: Path, capsys):
    tests/test_config_resolution.py:89:def test_the_policy_is_agents_md_only_without_a_claude_md(tmp_path: Path, capsys):
    tests/test_defaults.py:295:    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_defaults.py:499:    agents = ROOT / "plugins" / "factory" / "agents"
    tests/test_evidence_record.py:855:AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"
    tests/test_factory_agent.py:119:def test_the_agents_mode_is_the_base_branchs(tmp_path) -> None:
    tests/test_factory_agent.py:773:    agents = Path(__file__).parents[1] / "plugins" / "factory" / "agents"
    tests/test_factory_agent.py:1388:    brief = (FACTORY_PY.parent.parent / "agents" / "spec-writer.md").read_text(encoding="utf-8")
    tests/test_factory_depth.py:299:    prompts = sorted((FACTORY / "agents").glob("*.md")) + [FACTORY / "prompts" / "mend.md"]
    tests/test_factory_depth.py:309:        text = " ".join((FACTORY / "agents" / name).read_text("utf-8").split())
    tests/test_factory_depth.py:311:    behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    tests/test_factory_docs.py:70:    agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-docs.md").read_text("utf-8")
    tests/test_factory_docs.py:319:    agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-code.md").read_text("utf-8")
          29

### Call 5

Command:
    git grep -n -E 'names_every_state_write|names_every_core_agent|point_to_the_landing_modules|name_every_factory_module|six writes|Eleven|eleven' -- tests scripts plugins docs | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_bugs.py:115:    one dict, not eleven parameters threaded through."""
    tests/test_factory_docs.py:359:def test_agents_md_names_every_core_agent() -> None:
    tests/test_indicators.py:162:    """674 R2: eleven code-and-test pairs that outrank one code-with-code pair go under `mixed`, and
    tests/test_machine.py:554:    18 slots, eleven `small` commands taken through `command_hold()` all start with no wait (the
    tests/test_modules.py:948:def test_the_docs_point_to_the_landing_modules() -> None:
    tests/test_modules.py:1486:def test_the_docs_name_every_factory_module() -> None:
    tests/test_modules.py:3250:def test_agents_md_names_every_state_write() -> None:
    tests/test_modules.py:3258:    assert "SHIP_MARKER" in updates and "six writes made with no WAIT" in updates

### Call 6

Command:
    sed -n 905,975p tests/test_modules.py; echo ----; sed -n 1280,1300p tests/test_modules.py; sed -n 1338,1360p tests/test_modules.py; sed -n 1408,1425p tests/test_modules.py; sed -n 1472,1510p tests/test_modules.py; echo ----; sed -n 3245,3300p tests/test_modules.py
Exit: 0
Output:
        section = mechanism.split(f"\n{CORES_READS_HEADING}\n", 1)[1].split("\n#", 1)[0]
        names = ("AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/", "TRAIN_STATE",
                 "TRAIN_LOG", "SUPERVISOR_LEDGER", "CLAUDE_SEEN", "REMOTE_WARNING", "HOLD_NAME",
                 "MACHINE_READING",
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

### Call 7

Command:
    sed -n 350,380p tests/test_factory_docs.py; sed -n 445,470p tests/test_factory_docs.py; echo ----; sed -n 1665,1690p tests/test_factory_seed.py; echo ----; sed -n 920,960p tests/test_host_cases.py; echo -----; sed -n 2915,2945p tests/test_skills.py; sed -n 3075,3110p tests/test_skills.py; echo ----; sed -n 215,235p tests/test_feature_map.py; sed -n 370,460p tests/test_feature_map.py
Exit: 0
Output:
    def test_tell_and_amend_are_on_both_maps() -> None:
        """378 R16, 517 R18: the person's write mid-run, `tell`, and the spec's fixed edits, `amend`
        and `rewrite`, each have an entry in the feature map and a place on the process map."""
        entries = _entries()
        [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
        calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
        for term in ("tell", "amend", "rewrite"):
            assert term in entries, term
            assert term in calls, term


    def test_instruct_is_on_both_maps() -> None:
        """434 R15: the person's write about the queue, `instruct`, has an entry in the feature map,
        and a place on the process map among the calls of the build and land skills, which read it."""
        entries = _entries()
        assert "instruct" in entries
        lines = _text(PROCESS).splitlines()
        for skill in ('fbuild["/sdlc-factory:build', 'land["/sdlc-factory:land'):

### Call 8

Command:
    git log --first-parent --format='%h %s' -- AGENTS.md | head -40; echo; git log --first-parent --format='%h %s' --grep='^Close 579' | head
Exit: 0
Stages: 0 0
Output:
    13a8f2d1 Cut AGENTS.md's Architecture section to a map of pointers
    54eaa4d9 The factory lands through pull requests
    5b4e7227 A register on GitHub issues, for repos on the GitHub tracker
    39b154d5 The retrospective and setup's commit go through a pull request, and a drop records on its issue
    75212d9c The register behind one interface, filed through the script
    e1be1073 Seed notes written when an idea or bug is filed
    b7095406 Every change applies the simple-harness principles, written once in the product doc
    f7f5e07d Release removes the sdlc-release branch a closed pull request left behind
    de14a80d The board and status show each pull request as GitHub has it, and teammates' open ones
    f714598b A written spec whose fenced example holds prompt lines reads as written
    db9e8620 A change in review can be picked up on another machine from its remote branch
    b3865d70 Release lands through a pull request when the repo lands changes that way
    a56b3822 The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes
    e6b6e46a Close takes a teammate's fixups on a change's pull request into its commit
    4fbec3d1 An instruct skill records the person's queue instructions behind one question
    65d9b065 Close can land a change through a pull request
    60d41bfd /sdlc:status gives the orientation report, with more when the factory is enabled
    6234b975 The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests

    05ff55fa Close 579-agents-md-map-of-pointers

### Call 9

Command:
    for c in $(git log --first-parent --format=%h 13a8f2d1..HEAD -- AGENTS.md); do echo "=== $c $(git log -1 --format=%s $c)"; git log -1 --format=%B $c | grep -iE '^Sdlc-Change|^Sdlc-Id' ; git show $c --word-diff=plain --unified=0 -- AGENTS.md | grep -E '^\@\@|\[-|\{\+' | cut -c1-400; done 2>&1 | head -300
Exit: 0
Output:
    @@ -172,0 +173,2 @@ another machine (`cmd_checkout()`). One yes covers the later runs unless what it
    {+**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms.+}
    @@ -299,4 +301,4 @@ change. REFERENCE.md, *`.sdlc/work/` and worktrees* and *Risky paths*.
    @@ -304,6 +306,5 @@ from a worktree session. Every run is a paid model call (by the host's contract,
    @@ -312,2 +313 @@ prompt (`_base_tree()`, 325; REFERENCE.md,
    === ec708205 A spike on a seed, run just before its spec
    @@ -128 +128 @@ included), and core never calls `gh`. `sync` mirrors an open change and never cr
    **Writes before a WAIT.** [-Ten,-]{+Eleven,+} each a named exception to confirm-before-writing whose docstring
    @@ -136,4 +136,6 @@ workspace, `REVIEW_DIR` (`scripts/pull_review.py`); the factory's seed path,
    (`cmd_start()`, `spend_hold()`);[-and-] autopilot's ranking, `RANKING_FILE` (`preview()`,
    [-`begin_ranking()`).-]{+`begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch+}
    {+and its ignored state in `.sdlc/reports/spikes/<id>/`, removed on every way out, a no included,+}
    {+while the notes its question approves wait for the yes (`cmd_spike()`).+} Never a stash (the stack
    @@ -263,2 +265,2 @@ review rounds (`SHIP_MARKER`, `shipping_of()`), and the issues register's readin
    (`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the [-ten-]{+eleven+} above, since each
    @@ -357,15 +359,13 @@ Changing a skill or the script usually means satisfying these, so know them befo
      the factory's `build`, `eval`, `review`, `land`, [-`decide`-]{+`decide`, `instruct`+} and [-`instruct`)-]{+`spike`)+} have exactly
    === 65453048 Setup tunes a host's sdlc settings from what its history shows
    @@ -268 +268,2 @@ factory makes one more, `land-check --asking`'s record of what the landing quest
    `READ_ONLY`. {+`/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`).+} REFERENCE.md, *After an

### Call 10

Command:
    changed=$(git log --first-parent --format=%h 13a8f2d1..HEAD -- AGENTS.md); git log --first-parent --format='%h %s' 13a8f2d1..HEAD | awk 'BEGIN{}{print}' > /tmp/695log; for c in $changed; do n=$(grep -n "^$c" /tmp/695log | cut -d: -f1); p=$((n-1)); sed -n "${p}p" /tmp/695log | sed "s/^/$c <- /"; done
Exit: 1
Output:
    (eval):1: bad math expression: operator expected at `16\n38\n40\n4...'

### Call 11

Command:
    for c in $(git log --first-parent --format=%h 13a8f2d1..HEAD -- AGENTS.md); do git log --first-parent --format='%h %s' --ancestry-path $c..HEAD | tail -1 | sed "s/^/$c <- /"; done; git log --first-parent --format='%h %s' 13a8f2d1..HEAD | wc -l
Exit: 0
Output:
    6a6a5341 <- 88ba9955 Close 685-local-landing-reads-the-remote-first
    511984ff <- bdcaea3d Close 682-qualifying-account-lands-directly-under-pr
    2f7e4bec <- d8806b44 Close 683-train-begin-syncs-the-base
    cc473775 <- 313696ed Close 681-early-stages-start-from-the-remote-base
    4d9528b5 <- d96809df Close 676-survey-of-tests-and-structure
    32ba7f70 <- 487fccec Close 674-retro-figures-name-code-and-keep-test-time
    2a9a2b75 <- 417eb328 Close 646-check-runs-static-tests-first
    a5e2ea9e <- 6f4275d3 Close 636-unseen-cases-under-their-head
    c9573fba <- 34e9f168 Close 632-landing-runs-once-on-the-yes
    a1e1dea9 <- a2e883d5 Close 627-sweep-sees-live-sessions
    54461f63 <- bbe95352 Close 614-train-patches-faults-together
    cd5a1037 <- 213d9395 Close 616-factory-tunes-its-settings
    d349b8db <- 4d5b9f71 Close 603-setup-asks-about-pr-landing
    ad0fb2e4 <- 41dec492 Close 589-register-moves-to-issues
    4145407c <- cefa25a6 Close 597-plan-is-the-builders-choice
    12d6cf93 <- d93f58fc Close 590-retro-reads-the-issue-register
    dd03eac5 <- 3b80dc12 Close 581-landing-yes-covers-patch-rounds
    ec708205 <- 57059100 Close 584-spike-on-a-seed
    65453048 <- 15412f70 Close 561-setup-tunes-settings-from-history
         303

### Call 12

Command:
    for n in UPDATE_CACHE CI_CACHE PR_CACHE SHIP_MARKER REGISTER_CACHE TESTS_READING LAND_SHOWN UPSTREAM_INPUT REVIEW_DIR RANKING_FILE; do git grep -n -B4 -E "^$n\b.*=" -- scripts plugins/factory/scripts; echo; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    git grep -n -E "^\s*(UPDATE_CACHE|CI_CACHE|PR_CACHE|SHIP_MARKER|REGISTER_CACHE|TESTS_READING|LAND_SHOWN|UPSTREAM_INPUT|REVIEW_DIR|RANKING_FILE)\b *(:[^=]*)?=" -- scripts plugins/factory/scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    grep -rn -E "^(UPDATE_CACHE|CI_CACHE|PR_CACHE|SHIP_MARKER|REGISTER_CACHE|TESTS_READING|LAND_SHOWN|UPSTREAM_INPUT|REVIEW_DIR|RANKING_FILE)" scripts plugins/factory/scripts
Exit: 0
Output:
    scripts/updates.py:45:UPDATE_CACHE = "sdlc-update.json"
    scripts/pr_reading.py:53:PR_CACHE = "sdlc-pull-requests.json"
    scripts/pull_review.py:65:REVIEW_DIR = "sdlc-review"
    scripts/upstream.py:48:UPSTREAM_INPUT = "sdlc-upstream-input.md"
    scripts/ci_reading.py:40:CI_CACHE = "sdlc-ci.json"
    scripts/sdlc.py:4753:SHIP_MARKER = "sdlc-ship.{change}.json"
    scripts/register_github.py:92:REGISTER_CACHE = "sdlc-register.json"
    scripts/retro.py:3607:TESTS_READING = "sdlc-retro-tests.json"
    plugins/factory/scripts/landing.py:1015:LAND_SHOWN = "sdlc-factory-land-shown.json"
    plugins/factory/scripts/landing.py:1016:LAND_SHOWN_TEXT = "sdlc-factory-land-shown.md"
    plugins/factory/scripts/autopilot.py:411:RANKING_FILE = Path(".sdlc") / "reports" / "autopilot-ranking.md"

### Call 15

Command:
    for spec in scripts/updates.py:45 scripts/pr_reading.py:53 scripts/pull_review.py:65 scripts/upstream.py:48 scripts/ci_reading.py:40 scripts/sdlc.py:4753 scripts/register_github.py:92 scripts/retro.py:3607 plugins/factory/scripts/landing.py:1015 plugins/factory/scripts/autopilot.py:411; do f=${spec%:*}; l=${spec#*:}; echo "== $spec"; sed -n "$((l-6)),$((l))p" $f; done
Exit: 0
Output:
    # The test times `sdlc.py retro`'s JSON run keeps for the report to render (674 R6): aggregates
    # alone, in the git common dir, state like the CI cache, never in a tree. Its `day` is what keeps
    # an old one out of a later report, so it is never removed.
    TESTS_READING = "sdlc-retro-tests.json"
    == plugins/factory/scripts/landing.py:1015
        return blocks


    # What the landing last showed, by change, and the text its last question's preview names (510):
    # the factory's own state in the git common dir, read here alone, written only by `land-check
    # --asking` (`write_shown()`), never committed. A way to read the terms, never the terms.
    LAND_SHOWN = "sdlc-factory-land-shown.json"
    == plugins/factory/scripts/autopilot.py:411

    # The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which
    # ignores itself (`preview()` makes it so before the file is written, 520): written by the skill's
    # session before the WAIT, shown in `shown`, fixed into the state by `--begin` by the hash the
    # person was shown, then removed. A literal, since `factory` is unbound while this file loads;
    # `test_the_ranking_reads_in_several_shapes` pins it to `run_records.REPORTS`.
    RANKING_FILE = Path(".sdlc") / "reports" / "autopilot-ranking.md"

### Call 16

Command:
    grep -n -E "^def (cmd_base|cmd_resolve|cmd_fresh|pull_base|landing_pull|findings_entries|cmd_seed|cmd_open_seed|cmd_start|spend_hold|preview|begin_ranking|cmd_spike)\(" scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    scripts/closing.py:2421:def pull_base(main: Path, cfg: dict) -> dict | None:
    scripts/closing.py:2499:def landing_pull(main: Path, cfg: dict, check_only: bool) -> dict | None:
    scripts/sdlc.py:2492:def findings_entries(folder: Path) -> dict:
    scripts/sdlc.py:8584:def cmd_base(root: Path, ident: str | None) -> int:
    scripts/sdlc.py:8890:def cmd_resolve(root: Path, ident: str | None, mode: str = "start") -> int:
    plugins/factory/scripts/autopilot.py:515:def begin_ranking(
    plugins/factory/scripts/autopilot.py:2239:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    plugins/factory/scripts/factory.py:2695:def cmd_start(root: Path, ident: str, purpose: str, model: str | None = None) -> int:
    plugins/factory/scripts/factory.py:13316:def cmd_fresh(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:14579:def cmd_seed(
    plugins/factory/scripts/factory.py:15416:def cmd_open_seed(root: Path, seed: str) -> int:
    plugins/factory/scripts/factory.py:16092:def cmd_spike(root: Path, seed: str, mode: str | None, discard: bool = False) -> int:
    plugins/factory/scripts/holding.py:733:def spend_hold(root: Path, folder: Path) -> str:
    plugins/factory/scripts/train.py:4388:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:

### Call 17

Command:
    python3 - <<'EOF'
    import ast
    want={"scripts/closing.py":["pull_base"],"scripts/sdlc.py":["findings_entries","cmd_base","cmd_resolve"],"plugins/factory/scripts/autopilot.py":["begin_ranking","preview"],"plugins/factory/scripts/factory.py":["cmd_start","cmd_fresh","cmd_seed","cmd_open_seed","cmd_spike"],"plugins/factory/scripts/holding.py":["spend_hold"]}
    for f,ns in want.items():
        t=ast.parse(open(f).read())
        for n in t.body:
            if isinstance(n,ast.FunctionDef) and n.name in ns:
                print("==",f,n.name,n.lineno, n.body[0].lineno, n.body[0].end_lineno);print(ast.get_docstring(n,clean=False))
    EOF
Exit: 0
Output:
        `sdlc.py sync` run (a failure reported, never a refusal), and the seed folder removed last. A
        change to the notes since `start` refuses, as a draft's does.
    == plugins/factory/scripts/factory.py cmd_spike 16092 16093 16104
    A spike on an open seed (584), in a throwaway checkout of the base branch for a session the
        person starts: given no `mode`, its state, writing nothing (`none`, `open` or `ending`, R3);
        `begin` makes it (`_spike_begin()`), `check` runs the suite there in the pool
        (`_spike_check()`), `question` asks the one question (`_spike_question()`), and `end`, after
        the yes, appends the findings under their own heading and removes it all but its row, or with
        `discard` appends nothing (`_spike_end()`). It starts no process but git and `sdlc.py`, and
        the check under `check` alone, and never edits the register.

        A named write before the WAIT, `begin`'s worktree, branch and `state.json` (with `question`'s
        `shown` in the same ignored folder): a checkout of the base branch as it is, ignored, holding
        nothing the question approves, and removed on every way out, a no included; it decides
        nothing the yes hasn't seen. The one write that persists in prose, the notes, waits for it.
    == plugins/factory/scripts/holding.py spend_hold 733 734 737
    Spend the approving hold in `folder`: `RELEASED: <UTC stamp>` added to `runs/held.md`,
        vouched before it is written, so the record approves nothing again; the stamp. Raises OSError,
        writing nothing, when the ledger can't vouch for it. `hold --release` spends it on its run,
        and `start` on the question a stop asks (303 D5).

### Call 18

Command:
    grep -n -i -E "before (a|its|the) WAIT|named exception|no WAIT" scripts/*.py plugins/factory/scripts/*.py | cut -c1-220
Exit: 0
Stages: 0 0
Output:
    scripts/closing.py:2430:    One of the writes made before a WAIT, by a named exception: the local base moves only
    scripts/metrics.py:134:compaction summary (`isCompactSummary`), is a `harness` event, never the person: no stop, no wait.
    scripts/metrics.py:1464:        elif kind == "harness":  # the harness spoke, not the person: no wait ends, no stop
    scripts/retro.py:8344:    gates, for `tune`. A change that recorded no wait is no wait of 0."""
    scripts/run_records.py:3409:    so no wait counts twice. And for a stall (692), `busy`, the spans of the branch's
    scripts/run_records.py:3512:# The slot wait before the attempt, from 175 on: an attempt without it has no wait, never 0.
    scripts/run_records.py:3953:    or CPU wait at each of its polls. Never for no wait. Pure."""
    scripts/sdlc.py:8589:    One of the writes a skill makes before its WAIT, by a named exception (004's spec): it moves
    scripts/sdlc.py:16627:    question, it is no write before a WAIT.
    plugins/factory/scripts/autopilot.py:408:# session before the WAIT, shown in `shown`, fixed into the state by `--begin` by the hash the
    plugins/factory/scripts/factory.py:2703:    Spending it is a write before the build question's WAIT, by a named exception: it only takes
    plugins/factory/scripts/factory.py:14396:    sets no wait (294 R5)."""
    plugins/factory/scripts/factory.py:14402:        "change to name: no wait is set on it"
    plugins/factory/scripts/factory.py:14602:    The seed path's writes before its WAIT, by a named exception: the folder, which ignores
    plugins/factory/scripts/factory.py:16101:    A named write before the WAIT, `begin`'s worktree, branch and `state.json` (with `question`'s
    plugins/factory/scripts/holding.py:26:every id it waits on closed, no wait that holds (`depends_on`, or an unread path) the yes didn't
    plugins/factory/scripts/holding.py:657:    `RELEASED:`), every id it waits on reads `closed`, no wait that holds (`depends_on`, or an
    plugins/factory/scripts/machine_pool.py:542:    no wait and no lock, and changes no weight, share or slot taken (R6). A caller whose work ran

### Call 19

Command:
    sed -n 1,47p scripts/upstream.py | grep -n -i -B2 -A4 "wait\|exception"; echo ----; sed -n 1,64p scripts/pull_review.py | grep -n -i -B2 -A4 "wait\|exception\|workspace"; echo; sed -n 16620,16630p scripts/sdlc.py
Exit: 0
Output:
    --
    35-again, and refuses one that closed, was pushed to, goes into another base, had auto-merge turned
    36-on, or would be reviewed under another login. A post and `--clear` (`review_clear()`) each remove
    37:the workspace; the record stays. Both are state in the git common
    38-dir, like the main lock, so neither dirties a checkout.
    39-
    40-**The person's own** pull request is refused, since ship reviewed it; a teammate's change on a
    41-`NNN-slug` branch is not.

        staged; a commit git refuses is unstaged again, so either every path is committed or none.
        It holds `_main_lock()`, stages by literal pathspec, never the tree whole, only the paths
        `setup_writable()` allows, and never pushes the base branch.

        `--check` writes nothing and holds no lock: it gives the refusals but "nothing to commit",
        the subject, and `dirty`, each named path that already differs from `HEAD` with its diff (an
        untracked file whole), so setup's question shows every byte its yes commits; run before that
        question, it is no write before a WAIT.

        With `[git] land = "pr"` on the base branch, or a refresh already proposed, the commit goes
        through a pull request of its own instead (`land_record._record_pr()`, 554), `approved` the key

### Call 20

Command:
    grep -n -E "^[A-Z_]+_PY *=|^ROOT|^def _tree|^def _functions|^FACTORY" tests/test_modules.py | head -60; grep -rn "hash-object" scripts/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    43:PARKING_PY = ROOT / "plugins" / "factory" / "scripts" / "parking.py"
    44:HOLDING_PY = ROOT / "plugins" / "factory" / "scripts" / "holding.py"
    45:MACHINE_PY = ROOT / "plugins" / "factory" / "scripts" / "machine_pool.py"
    46:TRAIN_PY = ROOT / "plugins" / "factory" / "scripts" / "train.py"
    47:PATCH_PY = ROOT / "plugins" / "factory" / "scripts" / "patch_round.py"
    48:TUNING_PY = ROOT / "plugins" / "factory" / "scripts" / "tuning.py"
    456:FACTORY_BOUND = {
    468:FACTORY_NAMES = {
    592:def _tree(path: Path) -> ast.Module:
    636:def _functions(tree: ast.Module) -> dict[str, ast.AST]:
    1731:FACTORY_SCRIPTS = [
    2248:RECORDS_PY = ROOT / "scripts" / "run_records.py"
    2249:BOARD_PY = ROOT / "scripts" / "board.py"
    2250:RETRO_PY = ROOT / "scripts" / "retro.py"
    2527:FACTORY_SIDE = [
    scripts/land_change.py:513:                    main, "hash-object", "-w", "--stdin", data=text.encode("utf-8")
    scripts/land_record.py:230:        disk = sdlc._git(r.main, "hash-object", "--", path) if here.exists() else None
    scripts/land_record.py:289:                    main, "hash-object", "-w", "--stdin", data=text.encode("utf-8")
    scripts/closing.py:1044:            made = git("hash-object", "-w", "--stdin", "--path", path, data=text.encode("utf-8"))
    scripts/closing.py:1047:                return undo("hash-object", made.stderr or made.stdout)

### Call 21

Command:
    grep -rn -i "unreferenced\|git gc\|hash-object\", \"-w\"\|hash-object -w" scripts/*.py | head; sed -n 585,645p tests/test_modules.py
Exit: 0
Output:
                names.add(node.name)
            elif isinstance(node, ast.Assign | ast.AnnAssign):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                for target in targets:
                    for sub in ast.walk(target):
                        if isinstance(sub, ast.Name):
                            names.add(sub.id)
        return names


    def _functions(tree: ast.Module) -> dict[str, ast.AST]:
        """Each top-level function of `tree`, by its name."""
        return {
            node.name: node
            for node in tree.body
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
        }


    def _reached(tree: ast.AST, via: str) -> set[str]:

### Call 22

Command:
    sed -n 9196,9210p scripts/sdlc.py; sed -n 1,30p scripts/updates.py | head -40
Exit: 0
Stages: 0 0
Output:
    read in place from a clone (its root has `.git`, `sdlc.in_place()`) is never told to update, and is
    never checked. `update --installed` (`installed_check()`) is setup's restart check: no network, no
    cache. With no flag, `update_report()` is `/sdlc:update`'s JSON, the steps in the order they run.

    The readers of the plugin's installs (`release_source()`, `in_place()`, `plugin_installs()`, the
    one reader of `claude plugin list`, `most_specific()`) stay in `sdlc.py`, since `retro.py` and
    `upstream.py` read them too, as does `_checked_now()`, which the CI cache shares.

    `sdlc.py` loads this file by path, as it loads `closing.py`, and binds `sdlc` here to a live view
    of its own names right after: every name this code shares with the rest of the script
    (`_ledger_dir`, `plugin_version`, `_older`, the install readers …) is read as `sdlc.<name>` when it
    runs, so a test's stand-in on the loaded `sdlc` module reaches it. `sdlc.py` calls this file's
    names as `updates.<name>` (`status` reads `update_nudge()`, `cli_update` runs `cmd_update()`), and
    the tests as `sdlc.updates.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated
    at load (a default argument, a module-level statement) may read it.

    The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives here
    when it is one of this job's named entries, or when only code here calls it; anything `sdlc.py`
    (or another module bound to it) also calls stays there.
    """

### Call 23

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "says_so" 2>&1 | grep -E "Error|assert|passed|failed" | cut -c1-400
Exit: 0
Stages: 1 0 0
Output:
    >       assert not missing, f"no {BEFORE_WAIT!r} in {missing}"
    E       AssertionError: no 'a write before its WAIT, by a named exception' in ['sdlc.py: cmd_base', 'sdlc.py: cmd_resolve', 'factory.py: cmd_fresh', 'closing.py: pull_base', 'sdlc.py: findings_entries', 'upstream.py: UPSTREAM_INPUT', 'pull_
    E       assert not ['sdlc.py: cmd_base', 'sdlc.py: cmd_resolve', 'factory.py: cmd_fresh', 'closing.py: pull_base', 'sdlc.py: findings_entries', 'upstream.py: UPSTREAM_INPUT', ...]
    tests/test_modules.py:3304: AssertionError
    >       assert not missing, f"no {NO_WAIT!r} in {missing}"
    E       AssertionError: no 'a write with no WAIT, state like the main lock' in ['updates.py: UPDATE_CACHE', 'ci_reading.py: CI_CACHE', 'pr_reading.py: PR_CACHE', 'sdlc.py: SHIP_MARKER', 'sdlc.py: SHIP_ROUNDS', 'register_github.py: REGISTER_
    E       assert not ['updates.py: UPDATE_CACHE', 'ci_reading.py: CI_CACHE', 'pr_reading.py: PR_CACHE', 'sdlc.py: SHIP_MARKER', 'sdlc.py: SHIP_ROUNDS', 'register_github.py: REGISTER_CACHE', ...]
    tests/test_modules.py:3318: AssertionError
    2 failed, 233 deselected in 0.87s

### Call 24

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    edits = [
     ("scripts/sdlc.py", "    One of the writes a skill makes before its WAIT, by a named exception (004's spec): it moves\n",
      "    Ship's, a write before its WAIT, by a named exception (004's spec): it moves\n"),
     ("scripts/closing.py", "    One of the writes made before a WAIT, by a named exception: the local base moves only\n",
      "    Each caller's is a write before its WAIT, by a named exception: the local base moves only\n"),
     ("plugins/factory/scripts/factory.py", "    Spending it is a write before the build question's WAIT, by a named exception: it only takes\n",
      "    Spending it, before the build question, is a write before its WAIT, by a named exception: it\n    only takes\n"),
     ("plugins/factory/scripts/factory.py", "    The seed path's writes before its WAIT, by a named exception: the folder, which ignores\n",
      "    The seed path's folder is a write before its WAIT, by a named exception: the folder, which ignores\n"),
     ("plugins/factory/scripts/factory.py", "    A named write before the WAIT, `begin`'s worktree, branch and `state.json` (with `question`'s\n",
      "    `begin`'s worktree, branch and `state.json` are a write before its WAIT, by a named exception\n    (with `question`'s\n"),
    ]
    for f,a,b in edits:
        p=Path(f); t=p.read_text()
        assert t.count(a)==1,(f,a)
        p.write_text(t.replace(a,b),newline="\n")
    EOF
    uv run --group dev ruff format --check scripts plugins/factory/scripts >/dev/null; echo $?
Exit: 0
Output:
    0

### Call 25

Command:
    git diff -U2 scripts plugins | grep -v '^diff\|^index'
Exit: 0
Stages: 0 0
Output:
         `shown` in the same ignored folder): a checkout of the base branch as it is, ignored, holding
         nothing the question approves, and removed on every way out, a no included; it decides
    --- a/scripts/closing.py
    +++ b/scripts/closing.py
    @@ -2428,5 +2428,5 @@ def pull_base(main: Path, cfg: dict) -> dict | None:
         `ahead` and `left`, and `command`, the hand command where there is one.

    -    One of the writes made before a WAIT, by a named exception: the local base moves only
    +    Each caller's is a write before its WAIT, by a named exception: the local base moves only
         forward, only to what the remote already holds, only from a main checkout that has it out with
         no uncommitted tracked change, by `merge --ff-only` (`_ff_base()`, close's own). It decides
    --- a/scripts/sdlc.py
    +++ b/scripts/sdlc.py
    @@ -8587,5 +8587,5 @@ def cmd_base(root: Path, ident: str | None) -> int:
         will fast-forward.

    -    One of the writes a skill makes before its WAIT, by a named exception (004's spec): it moves
    +    Ship's, a write before its WAIT, by a named exception (004's spec): it moves
         the change's own local branch onto the base, only when nothing conflicts, and prints the
         command that undoes it. First it pulls the local base branch from the remote's

### Call 26

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "says_so" 2>&1 | tail -4 | cut -c1-300; uv run --group dev ruff check scripts plugins/factory/scripts tests/test_modules.py 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_each_write_before_a_wait_says_so - Asserti...
    FAILED tests/test_modules.py::test_each_write_with_no_wait_says_so - Assertio...
    2 failed, 233 deselected in 0.75s
         |

    Found 1 error.

### Call 27

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "says_so" 2>&1 | grep -E "^E " | head -4 | cut -c1-300; uv run --group dev ruff check scripts plugins/factory/scripts tests/test_modules.py 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: AGENTS.md gives the words to search for
    E       assert 'a write before its WAIT, by a named exception' in '# AGENTS.md This file provides guidance to coding agents, Claude Code included, when working with code in this reposi...`MIT`, matching `LICENSE`. Tests load `scripts/sdlc.p
    E       AssertionError: AGENTS.md gives the words to search for
    E       assert 'a write with no WAIT, state like the main lock' in '# AGENTS.md This file provides guidance to coding agents, Claude Code included, when working with code in this reposi...`MIT`, matching `LICENSE`. Tests load `scripts/sdlc.
         |

    Found 1 error.

### Call 28

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts tests 2>&1 | tail -3; uv run --group dev ruff format --check scripts plugins/factory/scripts tests | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    256 files already formatted

### Call 29

Command:
    grep -n "^## \|^### " docs/CONTRIBUTING.md | head -50; for f in scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py; do grep -qF "\`$f\`" docs/CONTRIBUTING.md || echo "no row: $f"; done; ls agents/; grep -n "sdlc:security\|sdlc:reviewer\|agents/" docs/CONTRIBUTING.md docs/REFERENCE.md | head
Exit: 0
Output:
    403:### The lifecycle tables
    446:## The skills' cases
    490:## How a change is made here
    526:## Design philosophy
    563:## Layout
    603:## Writing a tracker
    778:## Releasing
    no row: scripts/board.py
    no row: scripts/trackers/command.py
    no row: scripts/trackers/github.py
    no row: plugins/factory/scripts/factory.py
    docs.md
    insight.md
    reviewer.md
    security.md
    ui.md
    ux.md
    docs/CONTRIBUTING.md:50:| `skills/`, `agents/` and the factory's `agents/` | when the session starts | `/reload-plugins` in each open session, or restart it |
    docs/REFERENCE.md:284:`build_when` says, has the plugin's `sdlc:reviewer` agent review the diff in a fresh context (its
    docs/REFERENCE.md:285:findings marked `By: fresh` in `findings.md`) and its `sdlc:security` agent review it for

### Call 30

Command:
    sed -n 563,602p docs/CONTRIBUTING.md
Exit: 0
Output:
    | `scripts/metrics.py` | what a change cost, measured at close |
    | `scripts/indicators.py` | what the retrospective's architecture pass counts, from git's output |
    | `docs/RETRO-SCORECARD.md` | the framework `/sdlc:retro` reports against: its pillars, what each metric means and where it comes from; a reference, read by nothing |
    | `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `.sdlc/templates/`; one shape, see `AGENTS.md`
    | `guide/` | the process and review guides, read in place from the plugin and never copied; a host's `.sdlc/SDLC.md` and `REVIEW.md` hold only its answers to them; one shape, see `AGENTS.md` |
    | `defaults/` | a doc `/sdlc:setup` copies into a host once, after which the host owns it: the plugin reads it, and a rerun of setup only proposes what a newer default changed (`drift`, against `.sdlc/setup.json`) (the process, review, proj
    | `plugins/factory/` | `sdlc-factory`, a second plugin with its own skills, agents and `factory.py`; its [README](../plugins/factory/README.md) describes it |
    | `plugins/factory/scripts/landing.py` | the factory's landing, its one place that commits, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |
    | `plugins/factory/scripts/train.py` | the landing train and `resolve`, the code that moves a host's branches, loaded and bound as `landing.py` is and listed in `[review] sensitive` too; it commits nothing |
    | `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    | `plugins/factory/scripts/autopilot.py` | autopilot, its state, its loop, its holds and its budgets, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |
    | `plugins/factory/scripts/run_state.py` | the build loop's one reading, `loop_state()`, which `verdicts` prints, loaded and bound as `landing.py` is |
    | `plugins/factory/scripts/evidence.py` | the evidence record of each session's own calls, written for the reviewers, and the one judgement of it (a session that ran nothing), loaded and bound as `landing.py` is |
    | `plugins/factory/scripts/parking.py` | a busy host's park and `ready`'s list, loaded and bound as `landing.py` is |
    | `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |
    | `plugins/factory/scripts/holding.py` | what a build waits on and the hold, loaded and bound as `landing.py` is |
    | `plugins/factory/scripts/machine_pool.py` | the machine's slots, weights, queue, holds, readings and pressure, loaded and bound as `landing.py` is |
    | `.claude-plugin/` | `plugin.json` and `marketplace.json`: this repo is its own marketplace |
    | `.sdlc/` | this repo's own config and process docs |
    | `tests/` | pytest; skills are tested as text, the script by loading it by path |

### Call 31

Command:
    for s in reviewer security docs ui ux insight; do echo "$s: $(grep -l "sdlc:$s\b" docs/*.md README.md skills/*/*.md 2>/dev/null | tr '\n' ' ')"; done; grep -n "run_records\|board.py" docs/CONTRIBUTING.md | head; grep -n "def test.*agent" tests/test_skills.py tests/test_agents*.py 2>/dev/null | head
Exit: 0
Output:
    reviewer: docs/REFERENCE.md skills/review-pr/SKILL.md skills/ship/fresh.md skills/ship/security.md
    security: docs/REFERENCE.md skills/review-pr/SKILL.md skills/ship/security.md
    docs: docs/FEATURES.md docs/REFERENCE.md skills/review-pr/SKILL.md skills/ship/docs.md skills/ship/SKILL.md
    ui: docs/REFERENCE.md skills/ship/ui.md
    ux: docs/REFERENCE.md skills/ship/ui.md
    insight: docs/FEATURES.md docs/PROCESS.md docs/REFERENCE.md skills/retro/insights.md skills/retro/SKILL.md
    405:Seven tables in `scripts/run_records.py` declare what the plugin's records go through, each once,
    596:| `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |
    (eval):1: no matches found: tests/test_agents*.py

### Call 32

Command:
    grep -rn '"agents"' tests/*.py | grep -v plugins | head -8; grep -n "def test_only_the_named_steps_push" -A60 tests/test_skills.py | head -90
Exit: 0
Stages: 0 0
Output:
    1092-    # 682 R19: a direct landing's one push, of its `Close` to the base branch alone, behind close's
    1093-    # own answer, whatever `git.push` says.
    1094-    assert _callers_of(sources, "_push_direct") == {"_land_direct"}
    1095-    direct = _function(_defining(sources, "_push_direct"), "_push_direct")
    1096-    assert 'f"{close}:refs/heads/{c.trunk}"' in direct, direct
    1097-    assert _callers_of(sources, "_push_tags") == {"_finish_release"}
    1098-    assert _callers_of(sources, "_step_push") == {"_run_close_steps"}
    1099-    for name in ("_close_preview", "_release_plan", "_push_tags", "_leave_proposal"):
    1100-        text = _defining(sources, name)
    1101-        assert "_push_plan(" in _function(text, name), f"{name} pushes without git.push"
    1102-    # 670 R9: the one-split table cuts each body as a split at its own `def` would.
    1103-    closing = (ROOT / "scripts" / "closing.py").read_text(encoding="utf-8")
    1104-    for name in re.findall(r"\ndef (\w+)\(", closing):
    1105-        split = closing.split(f"\ndef {name}(")[1].split("\ndef ")[0]
    1106-        assert _bodies(closing)[name] == split, name
    1107-
    1108-
    1109-@pytest.mark.parametrize("name", ["sdlc:release", "sdlc:retro"])
    1110-def test_release_and_retro_read_no_change_s_measured_numbers(name: str) -> None:
    1111-    """R6: the scripts leave each change's `metrics` out of what these skills read; retro reads

### Call 33

Command:
    grep -n -E '^[A-Z_]+ *=.*\{|^[A-Z_]+ *= *\(' tests/test_skills.py | head -30; grep -n '"survey"' tests/test_skills.py | head
Exit: 0
Stages: 0 0
Output:
    776:CLOSE_QUESTION = (
    841:RECORD_SCRIPT = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py'
    930:CORE_SOURCES = (
    949:LEASE = "f\"--force-with-lease={ref}:{expected or ''}\""
    955:LEASED_CALLERS = {
    1221:RATING_QUESTION = (
    1481:FILES_THROUGH_THE_SCRIPT = ("idea", "bug", "triage", "retro")
    1615:GROOM_QUESTIONS = (
    1806:SETUP_QUESTION = (
    1809:SETUP_COMMIT = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit'
    1844:FACTORY_SCRIPT = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'
    1981:_MD_NAMES = {
    1992:WRITTEN_ELSEWHERE = {"decision.md", "decisions.md", "conflicts.md", "entries.md", "escalations.md"}
    2046:FACTORY_BUDGETS = {"sdlc-factory:build": 31_900, "sdlc-factory:land": 33_000}
    2079:BUILD_GUARDS = {
    2177:BUILD_COMMANDS = {
    2293:UPDATE_HOOK = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update --hook'
    2329:INSTRUCT_HOOK = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --hook'
    108:            "survey",
    250:            "review-pr", "survey"}  # fmt: skip

### Call 34

Command:
    git grep -n -E "AGENTS\.md[,']? ?(s )?\*|AGENTS\.md's" -- ':!.sdlc/work' ':!tests' | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:211:the skills' budgets, AGENTS.md's shape and the term scan, which read files alone and take about
    docs/CONTRIBUTING.md:400:same (AGENTS.md, *The factory*), and each side is a separate definition in its own file, so a

### Call 35

Command:
    python3 - <<'EOF'
    import ast,re
    def doc(f): return " ".join((ast.get_docstring(ast.parse(open(f).read())) or "").split())
    checks={
     "plugins/factory/scripts/autopilot.py":["upgrade","NO_PATCH_AUTOPILOT","urgent","way_refusal","Fable","reask","cases","hold_causes","code_changed","candidates","AUTOPILOT_RUN_ENV","take_markers","loop_env","autopilot_running","DECIDED_AUTOPILOT","opened_by","by=autopilot","read-only list","AUTOPILOT_STATE","AUTOPILOT_RUN_LOCK","moves, changes or drops"],
     "scripts/land_change.py":["propose()","proposal_state","PROPOSED_REF","PROPOSALS","proposal_said","cmd_checkout","_covered","_question","_folded","_pr_propose","[git] direct","_land_direct","_direct_close","never merges","review","rebase"],
     "scripts/closing.py":["_close_commit","_carries_others","_config_at","_step_remove_notes","_step_deploy","_handoff","_own_script","diverged","resumes","_drop_record"],
     "scripts/retro.py":["Retrospective YYYY-MM-DD","cmd_retro_commit","_evidence","_rework","_register_history","surface","unmeasured","hosts.local","harness","TESTS_READING","sdlc:insight"],
     "scripts/board.py":["127.0.0.1","textContent","seen_stage","cmd_gate","column()","seed_drafts","READ_ONLY","run_records"],
    }
    for f,ws in checks.items():
        d=doc(f); print(f, "MISSING:",[w for w in ws if w not in d])
    EOF
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py MISSING: ['upgrade', 'NO_PATCH_AUTOPILOT', 'urgent', 'way_refusal', 'Fable', 'reask', 'cases', 'code_changed', 'candidates', 'take_markers', 'loop_env', 'DECIDED_AUTOPILOT', 'opened_by', 'by=autopilot',
    scripts/land_change.py MISSING: ['proposal_state', 'PROPOSED_REF', 'PROPOSALS', 'proposal_said', 'cmd_checkout', '_covered', '_question', '_pr_propose', '[git] direct', '_direct_close', 'never merges', 'rebase']
    scripts/closing.py MISSING: ['_close_commit', '_carries_others', '_config_at', '_step_deploy', '_handoff', '_own_script', 'diverged', 'resumes']
    scripts/retro.py MISSING: ['Retrospective YYYY-MM-DD', 'cmd_retro_commit', '_evidence', '_rework', 'surface', 'unmeasured', 'TESTS_READING', 'sdlc:insight']
    scripts/board.py MISSING: ['127.0.0.1', 'textContent', 'seen_stage', 'cmd_gate', 'READ_ONLY']

### Call 36

Command:
    grep -n -E "def test.*(pure|subprocess|bound)" tests/*.py | head; grep -n "^SDLC_BOUND\|^BOUND\|^FACTORY_BOUND\|^CORE_BOUND" tests/test_modules.py
Exit: 0
Output:
    tests/test_autopilot.py:760:def test_candidates_are_the_ready_group_within_bounds() -> None:
    tests/test_autopilot.py:1093:def test_a_long_ranking_never_hides_the_bounds(
    tests/test_autopilot.py:3071:def test_autopilot_run_lands_a_seed_through_real_subprocesses(tmp_path, monkeypatch) -> None:
    tests/test_board.py:1994:def test_board_on_port_0_prints_the_port_it_bound(repo, capsys, monkeypatch) -> None:
    tests/test_board.py:6611:def test_the_strip_says_its_reading_age_and_stale_past_the_bound() -> None:
    tests/test_deploy.py:191:def test_the_tail_is_kept_and_bounded() -> None:
    tests/test_factory_park.py:369:def test_every_step_has_a_row_and_a_bound() -> None:
    tests/test_factory_park.py:477:def test_park_wait_returns_by_its_bound(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_park.py:607:def test_a_memory_wait_past_its_bound_parks_on_memory(tmp_path, capfd, monkeypatch) -> None:
    tests/test_holding.py:1479:def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
    182:SDLC_BOUND = {
    456:FACTORY_BOUND = {

### Call 37

Command:
    python3 -c "
    import ast;print(ast.get_docstring(ast.parse(open('scripts/land_change.py').read())))"; grep -n "PROPOSED_REF\|proposal_state\|proposal_said\|_covered\|_pr_propose\|_direct_close" scripts/land_change.py | head
Exit: 0
Stages: 0 0
Output:
    `_finish_steps()`), or, on `yes, land it directly` (682), pushes its `Close` to the base branch
    itself and then finishes it (`_land_direct()`). A local close runs none of it, and `cmd_pr_check()`
    says what a repo needs first. A drop where changes land that way makes no commit at all
    (`_close_apart()`): its issue is the record, and `sdlc.KEPT_REF` keeps its commits. On a change's
    branch that may be a teammate's: plain commits on top of what close pushed are folded into the
    change's own commit first (`_folded()`, 533), only behind a yes that named each (`_agreed()`), and
    any other is refused (`_sort_fixups()`). It pushes only through `closing.py`'s two pushes: the
    change's own branch, forced with a lease, by `_propose()` through `_push_change()`, and a direct
    landing's `Close` to the base branch by `_push_direct()` through `_push()`.

    `sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names right
    after, as it does `closing.py`; what this code shares with close is read as `sdlc.closing.<name>`,
    so the main lock stays one module's state and a test's stand-in reaches it; `tests/test_modules.py`
    holds the line between them. This repo lists the file in `[review] sensitive`.
    64:    `run_records.proposal_state()`: none or `stale` proposes the change (`_propose()`), `proposed`
    93:    c.state = sdlc.run_records.proposal_state(c.entry, said, moved)
    842:    if err := sdlc._git_err(c.main, "update-ref", sdlc.PROPOSED_REF + c.branch, made["close"]):
    1174:    c.report["state"] = sdlc.run_records.proposal_state(entry, said, False)
    1630:def _covered(c: sdlc.closing._Close, again: bool) -> bool:
    1704:    report["asks"] = not _covered(c, again)

### Call 38

Command:
    python3 - <<'EOF'
    import ast
    def fdoc(f,n):
        for x in ast.parse(open(f).read()).body:
            if isinstance(x,ast.FunctionDef) and x.name==n: return " ".join((ast.get_docstring(x) or "").split())
        return None
    for f,n in [("scripts/sdlc.py","cmd_pull_base"),("scripts/retro.py","_register_history"),("scripts/sdlc.py","land_unchosen"),("scripts/retro.py","tune"),("plugins/factory/scripts/factory.py","_claude"),("scripts/sdlc.py","issue_drop"),("scripts/sdlc.py","dropped_changes")]:
        print("==",f,n); print(fdoc(f,n))
    EOF
    grep -n "patches in place\|paired rounds\|/sdlc-factory:build <register id> …\|cmd_seed_spec\|cmd_autopilot_agent\|live_sessions" plugins/factory/README.md | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    Pull the main checkout's base branch from the remote's (683), from whatever checkout it runs in, and print `{pull, line}`: `closing.pull_base()`'s report (null where `[release] remote` isn't a remote here) and its `pull_line()`. The pull's
    == scripts/retro.py _register_history
    Where the register was in the window and what happened to it there (590): the one place the retrospective asks, read once a command (`_once()`). `spans` and `switched` (`_spans()`); `issues`, the spans on issues; `marks`, `register_github.h
    == scripts/sdlc.py land_unchosen
    Whether setup still has the landing question to ask here (603): the checkout's own config parses, tracks on GitHub and holds no `land` under `[git]`. The file is read, never `load_config()`, where an unset `land` already reads as `"local"`.
    == scripts/retro.py tune
    Each config key with its value, its default, whether the host's file sets it, and the figures the repo's history holds for it (561), for `/sdlc:setup tune`. It proposes, ranks and scores nothing. Read-only: git reads and files alone, no hos
    == plugins/factory/scripts/factory.py _claude
    Run one headless agent session and return its exit, its replies in order (`_stream()`), what went wrong, its figures (`_figures()`), a failed session's included, and the Bash calls it ran (`session_calls()`, None with no stream). A session
    == scripts/sdlc.py issue_drop
    A change dropped with no commit, as retro counts one (590 R14), from its closed issue (the tracker's `dropped_issues()`): None unless it was closed as not planned and its body's first line is a change's marker. Its `tier` from its `tier: N`
    == scripts/sdlc.py dropped_changes
    Every change dropped on the base branch `trunk` after `since` (all of it when None), oldest first: each `Drop NNN-slug` commit on the base's first-parent line names one, and its second parent, the branch's tip, holds the intent with `droppe
    52:Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
    288:  self-approving batch's train patches in place and close itself proposes again to the same pull
    311:  step itself and starts the landing's agents, patches in place a change the gate found at fault
    355:  patches in place.** The landing's scripts never edit code: under your yes, or an auto batch's,
    366:  its own folder, or a path only it edits), the two are **paired rounds**: `train --patch` opens
    2125:`cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions);
    2239:`landing.py`; a two-change `FAULT`'s proof and the paired rounds it opens (`_fault_proof()`,

### Call 39

Command:
    python3 - <<'EOF'
    import ast
    for x in ast.parse(open("scripts/land_change.py").read()).body:
        if isinstance(x,ast.FunctionDef) and x.name in("_close_pr","_land_direct"): print("==",x.name);print(ast.get_docstring(x))
    EOF
    sed -n 1,25p scripts/land_change.py | tail -8
Exit: 0
Stages: 0 0
Output:
    `run_records.proposal_state()`: none or `stale` proposes the change (`_propose()`), `proposed`
    waits (`_wait()`), `merged` finishes (`_finish()`), `closed` says the two ways on
    (`_say_closed()`). A dropped change withdraws its pull request first (`_close_dropped()`). Every
    stop is safe to run again: the record says how far it got, and the remote and GitHub are read
    before they are written. With nothing proposed and `--way direct`, it lands the change directly
    instead (`_land_direct()`, 682), and a rerun on that record finishes it (`_resume_direct()`).
    == _land_direct
    Land the change directly (682): refuse what no yes named, a role that no longer qualifies,
    a local base ahead of the remote's, a change behind it, and what refuses either way to land
    (`_landing_refusals()`); then, under `_main_lock()`, build its `Close` commit on the change's
    own without moving a branch and record it, and with the lock free push it (`_push_direct()`).
    Nothing here moves before that push. Never a rebase: ship's gate and review ran on this base.
    after, as it does `closing.py`; what this code shares with close is read as `sdlc.closing.<name>`,
    so the main lock stays one module's state and a test's stand-in reaches it; `tests/test_modules.py`
    holds the line between them. This repo lists the file in `[review] sensitive`.
    """

    from __future__ import annotations

    import json

### Call 40

Command:
    tr '\n' ' ' < plugins/factory/README.md | tr -s ' ' | grep -o -E ".{150}(fourth round|gated once at the tip|new terms).{100}" | head -5
Exit: 0
Stages: 0 0 0 0
Output:
    ` ends the pair, each round read alone. Up to 3 rounds a change, a set-aside one counted. The train stops for you, `eject` with `cause` `patch`, on a fourth round; on a loop (a red showing a failure an earlier round's `- FIXED:` line said i

### Call 41

Command:
    tr '\n' ' ' < plugins/factory/README.md | tr -s ' ' | grep -o -E "on a fourth round; on a loop.{500}" | head -2; tr '\n' ' ' < plugins/factory/README.md | tr -s ' ' | grep -o -E ".{200}paired rounds.{300}" | head -2
Exit: 0
Stages: 0 0 0 0
Output:
    on a fourth round; on a loop (a red showing a failure an earlier round's `- FIXED:` line said it fixed, a finding kept again, a round undoing another's lines); or on a round whose build changes the terms the landing showed (a sensitive or i
    p is gated again with the whole check. Where the marshal's `FAULT` names two changes, each `EVIDENCE:` line proving one of them alone (a red of its own folder, or a path only it edits), the two are **paired rounds**: `train --patch` opens b
    in `scripts/train.py`, loaded and bound the same way and listed in this repo's `[review] sensitive` too; it commits nothing, leaving every commit to `landing.py`; a two-change `FAULT`'s proof and the paired rounds it opens (`_fault_proof()`

### Call 42

Command:
    grep -n "Retrospectives: \`retro()\`" -A22 AGENTS.md; grep -n "A file register landing locally reads nothing from GitHub (R2)" scripts/retro.py
Exit: 0
Output:
    188-person's rating, drafts never committed. It runs the host's `retro.evidence`, `retro.indicators`
    189-and `retro.test_times` (`_evidence()`, the only place they run), so `retro` is not in `READ_ONLY`;
    190-its JSON run also keeps the test times' reading (`TESTS_READING`), which the report renders and
    191-never runs again.
    192-Rework across changes is only what a change declares (`_rework()`). The register's history is
    193-read span by span from where it was, git for a file and GitHub's marks for issues, in one reading
    194-a command (`_register_history()`), and drops through a pull request back from their issues; an
    195-unreadable GitHub nulls what needed it, never zeroes it. Its `surface` is built from
    196-the code, never a list kept by hand, and an item no record could show is `unmeasured`, never
    197-`unused`; `docs/FEATURES.md` and `docs/PROCESS.md` are the maps of it, checked by
    198-`tests/test_feature_map.py`. In the plugin's
    199-own repo alone it also reads the host repos `.sdlc/hosts.local` lists, into counts and fixed words,
    200-never pooled with this repo's figures. The person alone runs `sdlc.py hosts` and `sdlc.py harness`:
    201-neither is in `READ_ONLY` or `ALLOW_RULES`. `scripts/retro.py`'s docstring; CONTRIBUTING.md, *How a
    202-change is made here*; REFERENCE.md, *Retrospectives* and *A retrospective's window*.
    203-
    204-**The board: `scripts/board.py`.** It writes nothing, `stage:` included, serves `127.0.0.1`
    205-alone, and is in neither `READ_ONLY` nor `ALLOW_RULES`: no model starts a server unasked. A change
    206-built by hand moves across its columns by what it touched, whether ship's review ran, and whether
    632:    `drops_why`. A file register landing locally reads nothing from GitHub (R2)."""

### Call 43

Command:
    grep -n "^\*\*Setup:" -A40 AGENTS.md
Exit: 0
Output:
    259-(`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    260-review rounds (`SHIP_MARKER`, `shipping_of()`), the issues register's reading (`REGISTER_CACHE`,
    261-558) and the retrospective's test times reading (`TESTS_READING`, 674) are the six writes made
    262-with no WAIT outside the eleven above, since each is state like the main lock, not an artifact, and
    263-dirties no checkout; on a deep diff a round also keeps each path's content as an unreferenced
    264-blob (`hash-object -w`), which `git gc` prunes. The factory makes one more, `land-check
    265---asking`'s record of what the landing question shows (`LAND_SHOWN`, `landing.write_shown()`).
    266-`update` writes and reaches the network, so it is not in `READ_ONLY`. `/sdlc:setup tune` reads
    267-`sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an update*.
    268-
    269-**Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
    270-names, so no hook stands between a model and a skill's step; the script checks what a step
    271-publishes or commits instead, wherever it was written. `sync`, `ship` and `close` (before its
    272-merge, never on a dropped change or a rerun past it) refuse a change whose intent lacks what its
    273-skill writes (`origin:`, `serves:` with a product doc, a filled Problem, Outcome and a Tier 1's
    274-Approach, no template prompt line outside a fence) or whose Tier 2 spec or plan is unwritten, and
    275-`inbox-commit` and close refuse a filed or changed register entry that lacks its kind's lines
    276-(`entry_problems()`), each before its first write and each gap naming the skill step that
    277-supplies it (`GAP_STEPS`, pinned to the skills by `tests/test_output_checks.py`); `vet` reports
    278-the same gaps. Close's `measure` records the stages run outside their skill as `Sdlc-ByHand`

### Call 44

Command:
    python3 - <<'EOF'
    import ast
    for x in ast.parse(open("scripts/sdlc.py").read()).body:
        if isinstance(x,ast.FunctionDef) and x.name in("setup_nudge",): print(x.name, x.lineno);print(ast.get_docstring(x))
    EOF
Exit: 0
Output:
    setup_nudge 17175
    One line for status (and the hook) when setup has something to do since the plugin it last
    recorded: no record, one that won't read, or one older than the running plugin with
    `drift_pending()` or the landing question still unasked (`land_unchosen()`, 603). None when
    the repo isn't set up, the record is current (one file read, no drift), or an older record has
    neither, which is where setup would stop at `complete`.
    A drift that can't be read keeps the line. A refresh already proposed (554) is what it waits on
    instead, read from its record alone, whatever the versions say.

### Call 45

Command:
    grep -n "four more core agents" -B3 -A4 AGENTS.md; grep -n "^\*\*The factory" -A30 AGENTS.md
Exit: 0
Output:
    312-the one place it runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]`
    313-commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every
    314-child gets `child_env()`, built on `host_env()`, and every git call `git_env()`. `landing.py` is
    315-the one place it commits, through `sdlc`'s own `ship` and `close`, but for `tune --commit`, which
    316-commits `.sdlc/factory.toml` alone through `sdlc`'s own `setup-commit`, behind
    317-`/sdlc-factory:tune`'s yes (616); a batch lands as a train (`train.py`), its `train --run` stopped
    318-between steps by `--cancel`. No agent edits an approved spec (`move`, `amend` and `rewrite`, on
    319-the person's answer, are its only edits), and `tell` and `instruct` are refused in an agent's
    320-session. A record is a verdict only while the records ledger vouches for it (`vouched()`), and
    321-the landing approves itself only when no change carries a risk signal (`Sdlc-Landed: by=auto`).
    322-`landing.py`, `train.py`, `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`,
    323-`holding.py`, `machine_pool.py`, `tuning.py` and `run_state.py` are each loaded by path and bound
    324-to `factory.py`'s names, each one's docstring its rules, and the README's *Mechanism* names each;
    325-`STEPS` and the README's table bound every step.
    326-
    327-**Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
    328-approves a bounded run in which intents are opened and specs copied and built on unseen. A seed
    329-nobody ranked comes in only when `--seeds` names it (`candidates()`). Its state (`AUTOPILOT_STATE`)
    330-and run lock (`AUTOPILOT_RUN_LOCK`) are in the git common dir, and each step is a subprocess told by
    331-`AUTOPILOT_RUN_ENV`, which no process it starts inherits (`take_markers()`, `loop_env()`).

### Call 46

Command:
    grep -n "claude agents --json\|claude --version\|live_sessions" plugins/factory/README.md | cut -c1-220; sed -n 2120,2128p plugins/factory/README.md
Exit: 0
Output:
    2132:newest id matched in one `claude agents --json` a sweep, and a `disagree` line where the lock and
    `resolve`, which first pull the local base from the remote's, 681, as `sdlc`'s `pull-base` does
    alone at a train's begin under `land = "pr"`, 683: the factory makes no network call of its own); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`: a session runs only through `_claude()`, reached from `agent`, which calls
    `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions);
    an approved spec draft copied into `spec.md` byte for byte (`write-spec`); the screenshots a UI
    review reads, from `[ui]`'s own commands (`shots`, which `agent` runs first); the changes ready
    to land and their order (`ready`); each change at `stage: build`, the step its supervisor owes

### Call 47

Command:
    grep -n "whatever a session runs with its\|session runs with its .Bash" plugins/factory/scripts/factory.py; grep -n "^def _claude(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    10385:def _claude(

### Call 48

Command:
    awk 'NR>=10385 && /"""$/ {print NR": "$0; n++} n==1{exit}' plugins/factory/scripts/factory.py; grep -n -m1 'stay the loops' plugins/factory/scripts/factory.py
Exit: 0
Output:
    10413:     its `Bash`."""
    10412:    autopilot` and a train's in-loop steps stay the loops' alone, whatever a session runs with

### Call 49

Command:
    grep -n "^- \*\*Skills\*\*" -A6 AGENTS.md; grep -n "^- \*\*Only the named steps push" -A30 AGENTS.md | head -32
Exit: 0
Stages: 0 0
Output:
    374-  alone, and by release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release`
    375-  alone, which the second deletes: once a release has merged, or, in the local release made after
    376-  its pull request was closed unmerged (`_leave_proposal()`), when `git.push` names release and the
    377-  question named the deletion; and by `_push_record()` and `_drop_record_branch()`, for a
    378-  retrospective's, a setup refresh's or a register move's own branch alone (`RECORD_BRANCH_RE`),
    379-  which the second deletes once merged, or as a new one replaces one closed unmerged, only while it
    380-  holds the commit pushed there. Each names in its lease the exact commit expected there, and the
    381-  base branch is always refused. Ship never pushes.
    382-- **Narrow `allowed-tools`** (`tests/test_skills.py`): a skill's `allowed-tools` *grants* each tool
    383-  without a prompt for the turn that runs it; it restricts nothing. So no skill lists plain `Bash`:
    384-  each lists a `Bash(...)` rule per command it runs, written exactly as the skill runs it (quotes
    385-  and `${CLAUDE_PLUGIN_ROOT}` included). Tests check every command in a bash block has a rule and
    386-  every rule is used. Keep bash blocks to plain commands joined by `&&`, `||`, `;` or `|`: no
    387-  `if`, loops or brace groups, which rules can't cover precisely; put that logic in `sdlc.py`.
    388-- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`): nothing anywhere in
    389-  the repo, tests and docs included, may cite a project the plugin has been used in (by name, by
    390-  calling it the original host, or by citing a change from its history by folder number), or say
    391-  how the author's machine is laid out (a home directory path; write `<path-to-clone>`).
    392-  `PATTERNS` describe shapes and name nothing, since a name listed there would be the one mention
    393-  left. Specific terms go one regex per line in `.sdlc/terms.local`, gitignored, which the

### Call 50

Command:
    sed -n 85,124p tests/test_skills.py
Exit: 0
Output:
                "idea",
                "update",
                "review-pr",
                "survey",
            )  # fmt: skip
        ),
        "sdlc-factory:build",
        "sdlc-factory:eval",
        "sdlc-factory:review",
        "sdlc-factory:land",
        "sdlc-factory:decide",
        "sdlc-factory:autopilot",
        "sdlc-factory:instruct",
        "sdlc-factory:spike",
        "sdlc-factory:tune",
    }

    # Every config key a skill reads, by skill. A skill that stops naming its key has gone back to
    # guessing the host's tools, which is what `sdlc.py config` (and `factory.py config`) exists to
    # stop.

### Call 51

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_factory_docs.py tests/test_factory_seed.py::test_seed_commands_are_documented tests/test_host_cases.py::test_the_docs_name_a_hosts_cases tests/test_skills.py tests/test_feature_map.py -n 4 2>&1 | grep -E "^FAILED|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_modules.py::test_the_docs_point_to_the_holding_module - Ass...
    FAILED tests/test_modules.py::test_the_docs_point_to_the_machine_pool_module
    FAILED tests/test_modules.py::test_the_docs_name_every_factory_module - Asser...
    FAILED tests/test_modules.py::test_the_docs_point_to_the_new_modules - Assert...
    FAILED tests/test_modules.py::test_the_docs_point_to_the_landing_modules - As...
    FAILED tests/test_modules.py::test_the_docs_point_to_the_evidence_module - As...
    FAILED tests/test_modules.py::test_the_docs_point_to_the_parking_module - Ass...
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    FAILED tests/test_factory_docs.py::test_agents_md_names_every_core_agent - As...
    FAILED tests/test_factory_seed.py::test_seed_commands_are_documented - Assert...
    10 failed, 1051 passed in 17.34s

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_modules.py"); t=p.read_text()
    reps=[
    ('''def test_the_docs_point_to_the_new_modules() -> None:
        """312 R12: AGENTS.md's *Modules loaded by path* names the four modules, and AGENTS.md
        names none of their functions but those `sdlc.py` calls into; CONTRIBUTING.md's Layout has a
        row for each."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        para = agents[agents.index("**Modules loaded by path.**") :]
        para = para[: para.index("\\n\\n")]
        script = _tree(SDLC_PY)
    ''','''def test_the_docs_point_to_the_new_modules() -> None:
        """312 R12: CONTRIBUTING.md's Layout has a row for each module, and AGENTS.md names none of
        their functions but those `sdlc.py` calls into (695: AGENTS.md no longer lists the modules,
        and every module in `scripts/` has its Layout row, so a new one is on the map there)."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        script = _tree(SDLC_PY)
    '''),
    ('''        assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
            assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
            functions = set''','''        assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
            functions = set'''),
    ('''        assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"
    ''','''        assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"
        rowless = [
            p.name for p in sorted((ROOT / "scripts").glob("*.py"))
            if f"| `scripts/{p.name}` |" not in layout
        ]  # fmt: skip
        assert not rowless, f"CONTRIBUTING.md's Layout has no row for {rowless}"
    '''),
    ('''    """690: AGENTS.md's *Modules loaded by path* names each landing module (726: `land_change.py`
        too), and CONTRIBUTING.md's Layout has a row for each. AGENTS.md's push rules still name their
        pushers, as `tests/test_skills.py` holds them, so the names aren't left to the docstrings
        here."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        para = agents[agents.index("**Modules loaded by path.**") :]
        para = para[: para.index("\\n\\n")]
        layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
        for path in (LAND_CHANGE_PY, LAND_RELEASE_PY, LAND_RECORD_PY):
            assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
            assert''','''    """690: CONTRIBUTING.md's Layout has a row for each landing module (726: `land_change.py`
        too); 695 left the names out of AGENTS.md, whose push rules point at `tests/test_skills.py`,
        which holds the pushers."""
        layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
        for path in (LAND_CHANGE_PY, LAND_RELEASE_PY, LAND_RECORD_PY):
            assert'''),
    ]
    for a,b in reps:
        assert t.count(a)==1,a[:80]
        t=t.replace(a,b)
    p.write_text(t,newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_modules.py"); t=p.read_text()
    for mod in ("evidence","parking","holding","machine_pool"):
        a=f'''        assert "{mod}.py" in text, f"{{path.name}} doesn't name {mod}.py"\n'''
        b=f'''        if path.name == "README.md":  # 695: AGENTS.md points at the README's Mechanism
                assert "{mod}.py" in text, f"{{path.name}} doesn't name {mod}.py"\n'''
        assert t.count(a)==1,mod; t=t.replace(a,b)
    a='''    """507 R2: AGENTS.md names every module in `plugins/factory/scripts/`, and the factory README's
        `## Mechanism` names each one too, with its docstring as its rules, so a new module is on the
        map and in the README before it lands."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    '''
    b='''    """507 R2: the factory README's `## Mechanism` names every module in `plugins/factory/scripts/`,
        with its docstring as its rules, so a new module is in the README before it lands (695: and
        AGENTS.md, which points there, no longer lists them)."""
    '''
    assert t.count(a)==1; t=t.replace(a,b)
    a='''        assert path.name in agents, f"AGENTS.md doesn't name {path.name}"\n'''
    assert t.count(a)==1; t=t.replace(a,"")
    p.write_text(t,newline="\n")
    EOF
    grep -n "sorted((ROOT / \"plugins\" / \"factory\" / \"scripts\").glob" -A8 tests/test_modules.py | head -12
Exit: 0
Stages: 0 0
Output:
    1494:    modules = sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py"))
    1495-    assert len(modules) > 1, modules
    1496-    for path in modules:
    1497-        assert path.name in mechanism, f"the README's Mechanism doesn't name {path.name}"
    1498-    assert "Each docstring is its module's rules" in flat, "the README leaves no rule to them"
    1499-
    1500-
    1501-def test_run_state_defines_no_constant() -> None:
    1502-    """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, or, a
    --
    1940:        *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
    1941-    ]

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_modules.py"); t=p.read_text()
    reps=[
    ('''    """292 R10: the factory README and AGENTS.md name `evidence.py` and leave its rules to its
        docstring: neither names''','''    """292 R10: the factory README names `evidence.py` (695: AGENTS.md points there), and both
        leave its rules to its docstring: neither names'''),
    ('''    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
        and `host_env()`, AGENTS.md `git_env()` too, and leave''','''    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `child_env()` and
        `host_env()`, AGENTS.md `git_env()` too, the README `parking.py` (695: AGENTS.md points there),
        and both leave'''),
    ('''    """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
        its docstring:''','''    """338 R9: the factory README names `holding.py` (695: AGENTS.md points there), and both leave
        the hold's rules to its docstring:'''),
    ('''    """491 R11: the factory README and AGENTS.md name `machine_pool.py` and leave the machine's
        rules to its docstring:''','''    """491 R11: the factory README names `machine_pool.py` (695: AGENTS.md points there), and both
        leave the machine's rules to its docstring:'''),
    ]
    for a,b in reps:
        assert t.count(a)==1,a[:60]; t=t.replace(a,b)
    p.write_text(t,newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 55

Command:
    awk 'length>100{print NR": "length}' AGENTS.md
Exit: 0
Output:
    12: 103
    140: 176
    242: 132
    310: 113

### Call 56

Command:
    git show HEAD:AGENTS.md | awk 'length>100{print NR": "length}'; sed -n 12p AGENTS.md; sed -n 138,142p AGENTS.md; sed -n 240,243p AGENTS.md; sed -n 308,311p AGENTS.md
Exit: 0
Output:
    12: 103
    stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    **Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Its merge is
    preceded by the pull, which refuses a base diverged from the remote's. Every git step is one git
    refuses when something would be lost, and a rerun resumes where a failed step stopped; a refused push, deploy or cleanup never fails a close: the change has landed. The `Close`
    commit removes the folder and files and retires the change's register entries in the same commit
    (`_close_commit()`), so its first parent is still the change's commit, and close holds
    block the host changed is never proposed. `status`'s nudge (`setup_nudge()`) and `complete` share
    one rule (`setup_nudge()`'s docstring), so a release that changed nothing leaves no nudge but the
    landing question's. `breaking` is only what the plugin would now misread: rename or drop a config key, or make the script read a new
    template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the same change.
    `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py` runs a `claude` session
    only through `_claude()`, and `claude` otherwise only to read (`_claude()`'s docstring), and
    `_run_check()` is the one place it runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]`
    commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every

### Call 57

Command:
    awk 'length>100{print NR": "length}' AGENTS.md; uv run --group dev ruff check tests scripts plugins/factory/scripts | tail -2; uv run --group dev ruff format --check tests scripts plugins | tail -2; uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_factory_docs.py tests/test_factory_seed.py::test_seed_commands_are_documented tests/test_host_cases.py::test_the_docs_name_a_hosts_cases tests/test_skills.py tests/test_feature_map.py -n 4 2>&1 | grep -E "^FAILED|passed|failed" | cut -c1-200; wc -l AGENTS.md
Exit: 0
Output:
    12: 103
    141: 176
    243: 126
    311: 109

    Found 3 errors.
    315 files already formatted
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 1060 passed in 6.52s
         422 AGENTS.md

### Call 58

Command:
    cat > /tmp/695reflow.py <<'EOF'
    import sys, textwrap
    from pathlib import Path
    p = Path(sys.argv[1]); heads = sys.argv[2:]
    paras = p.read_text().split("\n\n")
    for i, para in enumerate(paras):
        if any(para.startswith(h) for h in heads) and any(len(l) > 100 for l in para.splitlines()):
            out = textwrap.fill(" ".join(para.split()), 100, break_long_words=False, break_on_hyphens=False)
            bad = [l for l in out.splitlines()[1:] if l[:1] in "-#*>|" or l[:2].rstrip(".").isdigit()]
            assert not bad, bad
            paras[i] = out
    p.write_text("\n\n".join(paras), newline="\n")
    EOF
    python3 /tmp/695reflow.py AGENTS.md "**Closing:" "**Setup:" "**The factory:"; awk 'length>100{print NR": "length}' AGENTS.md; git diff --stat AGENTS.md
Exit: 0
Output:
    Traceback (most recent call last):
      File "/tmp/695reflow.py", line 9, in <module>
        assert not bad, bad
               ^^^^^^^
    AssertionError: ["--commit`, which commits `.sdlc/factory.toml` alone through `sdlc`'s own `setup-commit`, behind"]
    12: 103
    141: 176
    243: 126
    311: 109
     AGENTS.md | 174 +++++++++++++++++++++-----------------------------------------
     1 file changed, 59 insertions(+), 115 deletions(-)

### Call 59

Command:
    sed -i '' 's/l\[:1\] in "-#\*>|"/l[:2] in ("- ", "# ", "* ", "> ") or l[:1] == "|"/' /tmp/695reflow.py && python3 /tmp/695reflow.py AGENTS.md "**Closing:" "**Setup:" "**The factory:"; awk 'length>100{print NR": "length}' AGENTS.md; git diff --stat AGENTS.md; uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py tests/test_factory_seed.py::test_seed_commands_are_documented tests/test_modules.py -n 4 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    12: 103
     AGENTS.md | 223 +++++++++++++++++++++++---------------------------------------
     1 file changed, 83 insertions(+), 140 deletions(-)
    251 passed in 4.73s
    [This command modified 1 file you've previously read: AGENTS.md. Call Read before editing.]

### Call 60

Command:
    uv run --group dev ruff check tests scripts plugins/factory/scripts 2>&1 | grep -E "^\S+:\d+|-->|^[A-Z]+[0-9]+" | head
Exit: 0
Stages: 1 0 0
Output:
    E501 Line too long (103 > 100)
        --> tests/test_modules.py:1283:101
    E501 Line too long (114 > 100)
        --> tests/test_modules.py:1413:101
    E501 Line too long (119 > 100)
        --> tests/test_modules.py:1478:101

### Call 61

Command:
    sed -n '1281,1285p;1411,1415p;1476,1480p' tests/test_modules.py
Exit: 0
Output:
    def test_the_docs_point_to_the_evidence_module() -> None:
        """292 R10: the factory README names `evidence.py` (695: AGENTS.md points there), and both
        leave its rules to its docstring: neither names a function it defines but `evidence_problems()`."""
        functions = set(_functions(_tree(EVIDENCE_PY))) - {"evidence_problems"}
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    def test_the_docs_point_to_the_holding_module() -> None:
        """338 R9: the factory README names `holding.py` (695: AGENTS.md points there), and both leave
        the hold's rules to its docstring: neither names a function it defines but `waits_on()` and `spend_hold()`."""
        functions = set(_functions(_tree(HOLDING_PY))) - {"waits_on", "spend_hold"}
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    def test_the_docs_point_to_the_machine_pool_module() -> None:
        """491 R11: the factory README names `machine_pool.py` (695: AGENTS.md points there), and both
        leave the machine's rules to its docstring: neither names a function it defines but the eight they named before."""
        functions = set(_functions(_tree(MACHINE_PY))) - MACHINE_DOC_NAMES
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):

### Call 62

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_each_write_before_a_wait_says_so" "tests/test_modules.py::test_each_write_with_no_wait_says_so" "tests/test_modules.py::test_the_docs_point_to_the_new_modules" 2>&1 | grep -E "^E  +AssertionError|passed|failed" | cut -c1-220
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: no 'a write before its WAIT, by a named exception' in ['factory.py: cmd_spike']
    E       AssertionError: no 'a write with no WAIT, state like the main lock' in ['ci_reading.py: CI_CACHE']
    E       AssertionError: CONTRIBUTING.md's Layout has no row for ['board.py']
    3 failed in 1.04s

### Call 63

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_each_write_before_a_wait_says_so" "tests/test_modules.py::test_each_write_with_no_wait_says_so" "tests/test_modules.py::test_the_docs_point_to_the_new_modules" tests/test_factory_docs.py::test_the_reference_names_every_core_agent 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    4 passed in 1.75s

### Call 64

Command:
    grep -n "Every core" AGENTS.md
Exit: 0
Output:
    282:`passes` part names (`_passes_report()`) are more core agents and the behaviour check. Every core

### Call 65

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py::test_the_reference_names_every_core_agent 2>&1 | grep -E "^E  +Assert|passed|failed" | cut -c1-160
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'Every core agent, one `agents/*.md` each and named in REFERENCE.md' in '# AGENTS.md This file provides guidance to coding agents
    1 failed in 0.09s

### Call 66

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py::test_the_reference_names_every_core_agent 2>&1 | tail -1; git diff HEAD --stat; wc -l AGENTS.md
Exit: 0
Output:
     docs/CONTRIBUTING.md                 |   6 +-
     plugins/factory/scripts/autopilot.py |   5 +-
     plugins/factory/scripts/factory.py   |  31 +++--
     plugins/factory/scripts/landing.py   |   3 +-
     scripts/ci_reading.py                |   2 +
     scripts/closing.py                   |   3 +-
     scripts/land_change.py               |  14 +++
     scripts/pr_reading.py                |   2 +
     scripts/pull_review.py               |   2 +
     scripts/register_github.py           |   2 +
     scripts/retro.py                     |  12 +-
     scripts/sdlc.py                      |  21 ++--
     scripts/updates.py                   |   2 +
     scripts/upstream.py                  |   2 +
     tests/test_factory_docs.py           |  10 +-
     tests/test_factory_seed.py           |  10 +-
     tests/test_modules.py                | 157 ++++++++++++++++--------
     tests/test_skills.py                 |  20 +++-
     19 files changed, 298 insertions(+), 229 deletions(-)
         421 AGENTS.md

### Call 67

Command:
    git show HEAD:AGENTS.md > /tmp/695old.md && python3 - <<'EOF'
    import re,subprocess
    old=open("/tmp/695old.md").read(); new=open("AGENTS.md").read()
    toks=sorted(set(re.findall(r"`([^`\n]+)`",old))-set(re.findall(r"`([^`\n]+)`",new)))
    print(len(toks))
    for t in toks:
        r=subprocess.run(["git","grep","-lF",t,"--","docs","scripts","plugins/factory/README.md","plugins/factory/scripts","tests/test_skills.py","tests/test_modules.py"],capture_output=True,text=True).stdout.split()
        print(f"{t!r}: {len(r)} {' '.join(r[:3])}")
    EOF
Exit: 0
Output:
    'sdlc:docs': 3 docs/FEATURES.md docs/REFERENCE.md tests/test_skills.py
    'sdlc:security': 2 docs/REFERENCE.md tests/test_skills.py
    'sdlc:ui': 2 docs/REFERENCE.md tests/test_skills.py
    'sdlc:ux': 2 docs/REFERENCE.md tests/test_skills.py
    'setup-commit': 8 docs/FEATURES.md docs/PROCESS.md docs/REFERENCE.md
    'shipping_of()': 2 scripts/board.py scripts/sdlc.py
    'spec': 32 docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md
    'spend_hold()': 2 plugins/factory/scripts/factory.py tests/test_modules.py
    'spike': 13 docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md
    'start --for build': 3 plugins/factory/README.md plugins/factory/scripts/factory.py plugins/factory/scripts/patch_round.py
    'survey': 6 docs/FEATURES.md docs/PROCESS.md docs/REFERENCE.md
    'sweep': 6 docs/CONTRIBUTING.md docs/FEATURES.md plugins/factory/README.md
    'triage': 10 docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md
    'tune': 12 docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md
    'tune --commit': 2 docs/FEATURES.md plugins/factory/scripts/factory.py
    'tuning.py': 4 docs/CONTRIBUTING.md plugins/factory/README.md plugins/factory/scripts/factory.py
    'uninstall': 7 docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md
    'update': 34 docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md
    'updates.py': 3 docs/CONTRIBUTING.md scripts/sdlc.py tests/test_modules.py
    'upstream.py': 4 docs/CONTRIBUTING.md scripts/sdlc.py scripts/updates.py

### Call 68

Command:
    git grep -n -iE "six writes|eleven (writes|above)|the eleven|writes made with no WAIT|four more core agents" -- README.md docs plugins/factory/README.md scripts plugins/factory/scripts agents skills plugins/factory/skills plugins/factory/agents | cut -c1-200
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 69

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 70

Command:
    git grep -n "test_agents_md_names_every_state_write\|test_agents_md_names_every_core_agent" -- ':!.sdlc/work' ; echo "exit $?"
Exit: 0
Output:
    exit 1

### Call 71

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 695 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 89.163 tests/test_release_pull_request.py
    remote-gate-time 10.498 tests/test_resolve.py
    remote-gate-time 0.263 tests/test_risk.py
    remote-gate-time 0.328 tests/test_session_temp.py
    remote-gate-time 3.286 tests/test_ship_marker.py
    remote-gate-time 3.641 tests/test_ship_rounds.py
    remote-gate-time 18.636 tests/test_surface.py
    remote-gate-time 17.280 tests/test_train_lifecycle.py
    remote-gate-time 1.768 tests/test_upstream.py
    remote-gate-time 19.197 tests/test_windows.py
    remote-gate-time 4.351 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_pr_reading.py::test_the_record_stays_close_s - AssertionError: land_change.py
    Remote gate red (red at gate (1): pytest): run 52793701761

### Call 72

Command:
    uv run --group dev pytest -q tests/test_pr_reading.py::test_the_record_stays_close_s 2>&1 | grep -E "^E |def test|\"\"\"" | head; grep -n "def test_the_record_stays_close_s" -A20 tests/test_pr_reading.py
Exit: 0
Output:
    491-    """R7: `status` writes nothing of close's, close never names the cache, and a reading older
    492-    than close's own is neither shown nor made again."""
    493-    record = proposed / ".git" / "sdlc-proposals.json"
    494-    before = record.read_bytes()
    495-    _line(proposed, capsys, monkeypatch)
    496-    assert record.read_bytes() == before
    497-    for name in ("closing.py", "land_change.py"):
    498-        closing = (pr.ROOT / "scripts" / name).read_text(encoding="utf-8")
    499-        assert not [w for w in ("pr_reading", "PR_CACHE", CACHE) if w in closing], name
    500-    was = _views(fake)
    501-    _aged(proposed, 60)
    502-    _entry_seen(proposed, at=datetime.now(UTC).isoformat(timespec="seconds"))
    503-    line = _line(proposed, capsys, monkeypatch)
    504-    assert line.startswith(f"waiting on review: {WAIT}  https://"), line
    505-    assert _views(fake) == was
    506-
    507-
    508-# ---------------------------------------------------------------- teammates' pull requests
    509-
    510-THEIRS = "012-sort-drafts"

### Call 73

Command:
    uv run --group dev pytest -q tests/test_pr_reading.py::test_the_record_stays_close_s 2>&1 | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 695 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    1 passed in 1.11s

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 74

Command:
    ls .sdlc/work/695-*/build/; git status --short | head -30
Exit: 0
Stages: 0 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/ci_reading.py
     M scripts/closing.py
     M scripts/land_change.py
     M scripts/pr_reading.py
     M scripts/pull_review.py
     M scripts/register_github.py
     M scripts/retro.py
     M scripts/sdlc.py
     M scripts/updates.py
     M scripts/upstream.py
     M tests/test_factory_docs.py
     M tests/test_factory_seed.py
     M tests/test_modules.py
     M tests/test_skills.py
    ?? .sdlc/work/

