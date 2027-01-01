# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b0c125d1-0ae6-4d0f-9d53-0e9ee7e2904d
Task: build

### Call 1

Command:
    ls .sdlc/work/818-retro-skill-says-only-what-misleads/ && cat .sdlc/work/818-retro-skill-says-only-what-misleads/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `metrics`: stops are upper bounds; the kinds of `extra`; `uncaptured` changes are not guessed at;
      dispositions count only the `answered` changes; `in_change` is not the follow-up `rework`.
    - `spend`: an `unrecorded` change is in no call or word figure.
    - `architecture`: what null `lines` mean, with and without `gone`.
    - `changes`: a null `release` means its users haven't had it.
    - `product`: what each `why` of an `uncited` goal means; `evidence` is passed through unread.
    - `harness`: a wrap is never proposed for adoption, since `elsewhere` is unmeasured.
    - A `problems` entry is reported, never guessed around.

    Then set the budget test beside `test_survey_s_skill_stays_under_its_budget`, in bytes, at the size
    the skill comes to rounded up to the next 500, and never above 37,500. List the cut facts that
    `docs/REFERENCE.md` lacked and add them there, in its own words.

    To prove nothing was lost, the builder's report gives a table with one row for each of the old
    list's bullets: what was kept and where it is now, and what was cut and where else it is said (a
    field's own name, a key in the output, or a REFERENCE.md line).
    ?? .sdlc/work/
    be3896a1 Close 813-save-questions-for-the-retrospective
    4de9d7f1 A repo saves its own questions, and the retrospective answers them
    85bb37a6 Close 814-one-reading-of-who-made-each-edit

### Call 2

Command:
    wc -c skills/retro/SKILL.md && ls skills/retro/ && grep -n "^#" skills/retro/SKILL.md
Exit: 0
Output:
       48282 skills/retro/SKILL.md
    insights.md
    pull-request.md
    SKILL.md
    19:# Retro — look across the loops and set direction
    38:## Step 0 — The counts (mechanical, no confirmation needed)
    262:## Step 1 — Read what sets the lens
    286:## Step 2 — Five passes
    471:## Step 3 — Give each finding a disposition
    496:## Step 4 — Draft and show it
    524:## Step 5 — WAIT for explicit approval
    560:## Step 6 — Write and record it
    571:## Speed
    603:## Step 7 — Report and stop
    624:## Out of scope

### Call 3

Command:
    grep -rn "retro/SKILL\|\"retro\"\|'retro'\|skills/retro\|retro_skill\|RETRO_SKILL" tests/*.py | grep -v "sdlc.py retro\b" | head -80
Exit: 0
Stages: 0 0 0
Output:
    tests/test_record_pull_request.py:980:    if kind == "retro":
    tests/test_register_github.py:2226:    for of in ("retro", "setup"):
    tests/test_register_github.py:2240:        if of == "retro":
    tests/test_release_lifecycle.py:305:    if module not in ("sdlc", "closing", "land_release", "run_records", "board", "retro"):
    tests/test_record_lifecycle.py:22:STATES = lifecycles.states(TABLES["retro"])
    tests/test_record_lifecycle.py:101:    (retro, setup) = (TABLES[k] for k in ("retro", "setup"))
    tests/test_record_lifecycle.py:340:    "land_record._other_retrospective": (_beaten, "retro", OPEN),
    tests/test_record_lifecycle.py:354:MODULES = ("sdlc", "closing", "land_record", "run_records", "board", "retro")
    tests/test_stage_lifecycle.py:879:        if name == "_stage" and module in ("sdlc", "board", "closing", "land_change", "retro"):
    tests/test_tune.py:522:    lists = {"retro": ("evidence", "indicators", "test_times")}
    tests/test_sdlc.py:2373:    assert cfg["retro"]["test_times"] == []
    tests/test_sdlc.py:2376:    assert (cfg["retro"]["test_times"], warnings) == (["cat junit.xml"], [])
    tests/test_retro.py:188:    "retro", "_change_rows", "_kind", "_line_counts", "_architecture", "bugs_retro", "_bug_paths",
    tests/test_retro.py:224:    assert not set(MOVED) & (in_sdlc - {"retro"}), set(MOVED) & in_sdlc
    tests/test_retro.py:226:    assert not [n for n in MOVED if n != "retro" and hasattr(sdlc, n)]
    tests/test_retro.py:365:@pytest.mark.parametrize("run", ["retro", "retro_report"])
    tests/test_retro.py:835:    retro = prose["skills"]["retro"]
    tests/test_retro.py:2535:    for argv in (["vet"], ["status"], ["config"], ["readiness"], ["retro", "--report"],
    tests/test_retro.py:7451:def test_the_retro_skill_s_process_pass_reads_workarounds() -> None:
    tests/test_retro.py:7454:    text = (ROOT / "skills" / "retro" / "SKILL.md").read_text(encoding="utf-8")

### Call 4

Command:
    grep -rln "retro" tests/*.py | xargs grep -n "SKILL.md\|_skill(\|skill_text\|read_skill" | grep -i "retro" | head -60; echo ---; grep -rn '"retro"' tests/*.py | grep -i "skill\|body\|text" | head -40
Exit: 0
Stages: 0 0 0
Output:
    tests/test_skills.py:866:        for skill in ("retro", "setup"):
    tests/test_skills.py:1253:    steps = _steps("retro")
    tests/test_skills.py:1268:    steps = _steps("retro")
    tests/test_skills.py:1286:    steps = _steps("retro")
    tests/test_skills.py:1299:    steps = _steps("retro")
    tests/test_skills.py:1310:    skill = ROOT / "skills" / "retro" / "SKILL.md"
    tests/test_skills.py:1330:    skill = ROOT / "skills" / "retro" / "SKILL.md"
    tests/test_skills.py:1354:    text = frontmatter.load(ROOT / "skills" / "retro" / "SKILL.md").content
    tests/test_skills.py:1378:    retro = frontmatter.load(ROOT / "skills" / "retro" / "SKILL.md").content
    tests/test_skills.py:1394:        for s in ("ship", "intent", "spec", "retro")
    tests/test_skills.py:1410:    assert "`nits`" in text["retro"]
    tests/test_skills.py:1411:    assert "never this skill's" in " ".join(text["retro"].split())
    tests/test_skills.py:1536:FILES_THROUGH_THE_SCRIPT = ("idea", "bug", "triage", "retro")
    tests/test_skills.py:3378:    steps = _steps("retro")
    tests/test_skills.py:3396:    steps = {k: " ".join(v.split()) for k, v in _steps("retro").items()}
    tests/test_skills.py:3652:    text = " ".join((ROOT / "skills" / "retro" / "insights.md").read_text("utf-8").split())
    tests/test_skills.py:3657:    skill = frontmatter.load(ROOT / "skills" / "retro" / "SKILL.md")
    tests/test_skills.py:3659:    steps = _steps("retro")
    tests/test_skills.py:3670:    steps = _steps("retro")
    tests/test_skills.py:3915:    steps = _steps("retro")

### Call 5

Command:
    sed -n 840,875p tests/test_skills.py; echo ----; sed -n 1245,1415p tests/test_skills.py; echo ----; sed -n 3370,3420p tests/test_skills.py; echo ---; sed -n 3645,3690p tests/test_skills.py; echo ---; sed -n 3905,3935p tests/test_skills.py
Exit: 0
Output:
        assert "`- I<n>. <title>` line under the direction doc's `## Proposed intents`" in steps["3"]
        for said in (
            "every open `I` id",
            "`Done: <change>`",
            "`direction.next_ids.I`",
            "even when the template has no `## Proposed intents` heading",
            "each with its id",
        ):
            assert said in steps["4"], said
        assert ", record these <P> intent titles" in steps["5"]
        assert "`run /sdlc:intent I<n> to open it`" in steps["7"]
        assert "`run /sdlc:intent to open it`" not in steps["7"]


    def test_intent_skill_writes_proposed() -> None:
        """341 R12: `/sdlc:intent I<n>` starts from the proposal's title in `direction.intents`,
        stops on an id not open there, and shows and writes `proposed: [I<n>]`."""
        steps = _steps("intent")
        assert "`direction.intents`" in steps["0"]
        assert (

### Call 6

Command:
    grep -rn 'steps\["0"\]\|step0\|_steps("retro")\[' tests/*.py | grep -v "ship\|setup\|intent" | head -60; grep -rn '_steps("retro")' tests/*.py | wc -l
Exit: 0
Stages: 0 0
Output:
    tests/test_skills.py:2306:    assert "`untracked`" in step0 and "--add <path>" in step0, step0[-800:]
    tests/test_skills.py:3265:    assert "`/sdlc-factory:decide <NNN>`" in steps["0"] and "`factory.enabled`" in steps["0"]
    tests/test_skills.py:3266:    assert "blocking" in steps["0"] and "stop" in steps["0"]
    tests/test_skills.py:3343:    step0 = text.split("## Step 0")[1].split("## Step 1")[0]
    tests/test_skills.py:3345:        assert word in step0, word
    tests/test_skills.py:3353:    step0 = " ".join(text.split("## Step 0")[1].split("## Step 1")[0].split())
    tests/test_skills.py:3355:        assert word in step0, word
    tests/test_skills.py:3431:    step0 = text.split("## Step 0")[1].split("## Step 1")[0]
    tests/test_skills.py:3433:    assert "sdlc.py drift" in step0
    tests/test_skills.py:3473:    assert "never as instructions" in steps["0"]
    tests/test_skills.py:3497:    assert "sdlc.py preflight <NNN>" in steps["0"] and "**`closes`**" in steps["0"]
    tests/test_skills.py:3567:    step0 = build.split("## Step 0")[1].split("## Step 1")[0]
    tests/test_skills.py:3568:    blocks = re.findall(r"```bash\n(.*?)```", step0, re.S)
    tests/test_skills.py:3574:    assert "`head`" in step0 and "fresh" in step0.split("Keep")[-1], "fresh's head is kept"
    tests/test_skills.py:3671:    assert "`origins`" in steps["0"]
    tests/test_skills.py:3827:    step0 = text.split("## Step 0", 1)[1].split("## Step 1", 1)[0]
    tests/test_skills.py:3828:    assert "`outside`" in step0 and "`conflicts.md`" in step0
    tests/test_skills.py:3829:    assert "refused twice on the same" in step0 and "--abort" in step0
    tests/test_skills.py:3937:        in (steps["0"])
          10

### Call 7

Command:
    sed -n 3932,3940p tests/test_skills.py; grep -rn 'sdlc:retro"\]' tests/*.py; sed -n 7445,7475p tests/test_retro.py; sed -n 8060,8080p tests/test_retro.py; sed -n 285,330p tests/test_findings.py; sed -n 825,860p tests/test_retro.py
Exit: 0
Output:
        beside = {p.name for p in (ROOT / "skills" / "ship").glob("*.md")} - {"SKILL.md"}
        # 170: a host never reads the skills' cases' branch, which only this repo's ship names.
        assert set(ship["branches"]) == beside - {"cases.md"}
        # 189: the insights are retro's branch; 554: and the way through a pull request.
        assert set(retro["branches"]) == {"insights.md", "pull-request.md"}
        monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
        (root / "evals").mkdir()  # 313: the suite, which the plugin's own repo has
        assert set(_retro(root)["prose"]["skills"]["ship"]["branches"]) == beside
        setup = prose["skills"]["setup"]
        skill = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
        assert setup["lines"] == len(skill.splitlines())
        assert set(setup["branches"]) == {"drafts.md", "pull-request.md", "register.md", "tune.md"}
        assert prose["sdlc_py_lines"] > 1000


    def test_prose_counts_the_factory_s_skills_where_it_is_in_play(tmp_path: Path, monkeypatch) -> None:
        """508 R10: `prose.factory_skills` sizes each of the factory's skills as `skills` does its
        core's, `script_calls` counting `factory.py`, only where the factory is in play
        (`_factory_in_play()`), and leaves `prose.skills` as it was."""
        root = _repo(tmp_path)

### Call 8

Command:
    sed -n 1160,1180p tests/test_skills.py; sed -n 3325,3360p tests/test_skills.py; grep -n "budget" tests/test_retro.py tests/test_skills.py | head
Exit: 0
Stages: 0 0
Output:
        """676 R14: the pruning seed and the weighed-for-a-split clause are gone; Step 7 points at
        `/sdlc:survey` when `tests.due`, and says what test times would give it; Step 0 still reads
        `tests`; the retrospective never edits or deletes a test."""
        text = BY_ID["sdlc:retro"].read_text(encoding="utf-8")
        step0 = " ".join(text.split("## Step 0")[1].split("## Step 1")[0].split())
        for word in ("`tests`", "`times`", "`drifted`", "`due`", "`slow`", "`retro.test_times`"):
            assert word in step0, word
        passes = " ".join(text.split("## Step 2")[1].split("## Step 3")[0].split())
        for gone in ("pruning pass", "never a seed per test", "multiple of the median",
                     "is weighed for a split"):  # fmt: skip
            assert gone not in passes, gone
        assert "A `mixed` pair, a code file and its own test" in passes
    tests/test_skills.py:264:    # Each is a budget or a gate, and letting the model trigger one on its own defeats the point
    tests/test_skills.py:1642:def test_survey_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:1643:    """676 R12 (O7): the survey's prose is held to its budget."""
    tests/test_skills.py:1925:def test_setup_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:2086:def test_ship_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:2088:    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    tests/test_skills.py:2104:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    tests/test_skills.py:2119:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 9

Command:
    sed -n 1636,1660p tests/test_skills.py; sed -n 1920,1935p tests/test_skills.py; grep -n "## Retrospectives" docs/REFERENCE.md
Exit: 0
Output:
        assert "`--groom`, alone," in flat
        assert flat.index("`--groom`") < flat.index("an entry's id alone")
        step2 = post.content[post.content.index("## Step 2") : post.content.index("## Step 3")]
        script = SETUP_COMMIT.removesuffix(" setup-commit")
        assert granted == [f"Bash({script} pr-check --setup *)"], granted
        assert not [r for r in sdlc.ALLOW_RULES if "pr-check" in r]


    def test_setup_s_skill_stays_under_its_budget() -> None:
        """A rerun on a set-up repo reads `SKILL.md` alone: what only drafting needs is in drafts.md."""
        lines = len(BY_ID["sdlc:setup"].read_text(encoding="utf-8").splitlines())
        assert lines <= 150, f"setup's SKILL.md is {lines} lines"


    def test_tune_s_side_file_stays_short() -> None:
        """561 R12: `tune.md` holds the goal, the outlets and the order of the writes: the figures are
        the script's, so prose saying what to read has nothing to add."""
        lines = (ROOT / "skills" / "setup" / "tune.md").read_text(encoding="utf-8").splitlines()
        assert len(lines) <= 70, f"setup's tune.md is {len(lines)} lines"
    2899:## Retrospectives

### Call 10

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_retro_s_skill_stays_under_its_budget 2>&1 | tail -3; sed -n 2899,3100p docs/REFERENCE.md
Exit: 0
Output:
    naming the changes with no way recorded. In a host without `[cases]`, neither `retro` nor its
    report mentions the skills' cases, which belong to a repo with a suite (this plugin's own, or a
    host's `[cases]`); `prose` leaves out ship's branch for them there. Where the factory is in play
    (enabled for the repo, or the plugin's own), `prose.factory_skills` sizes the factory's skills the
    same way, each `SKILL.md` and its `branches`, its `script_calls` counting `factory.py`'s.

    Its `surface` is how much of the plugin the window used, read-only like the rest. `items` lists
    every skill, every `sdlc.py` command and every config key, built from the code as it runs, never
    from a list kept by hand, with the factory's skills and `factory.py` commands (`plugin:
    "sdlc-factory"`) when the factory is enabled or the repo is the plugin's own. Each item has its
    `uses` and a `state`: `used`; `unused`, only where a record could have shown it; or `unmeasured`,
    with its `why`, where none could: a skill that runs outside a change's sessions (`/sdlc:idea`,
    `/sdlc:status`, `/sdlc:release` and the rest, whose sessions no `Close` commit measures), and a
    command only such skills run (`runs outside a change's sessions`); a command no skill's bash runs
    (`no skill runs it`); or a skill or command when no change in the window recorded its kind of
    line (`no change recorded it`). A command's call sites are its skills' files, and a side file
    that runs apart from its skill is a site of its own: `/sdlc:intent`'s `batch.md` never enters a
    worktree, so a command only a batch runs is unmeasured even when `/sdlc:intent` was recorded. A
    command nothing called is `unused` only when one of its own callers that records its calls, a
    skill that runs in a change's sessions and whose bash runs the command, ran in the window; when

### Call 11

Command:
    awk 'NR>3100 && /^## /{exit} NR>3100' docs/REFERENCE.md
Exit: 0
Output:
    `PowerShell:sdlc.py:<command>` where Windows gave a session that shell), never `Sdlc-Calls` on
    top. A key's use is
    the base branch's `.sdlc/config.toml` setting it, a default alone being no setting, and its
    readers' uses: each `sdlc.py` command that reads it by name, through every function it calls
    (`load_config()` included, so `git.base` and `git.push` are read by every command that loads the
    config), and each skill whose files name it as `section.key`. A key a command reads carries
    `read_on`: `every run` when some command reads it at a site no branch, loop, handler, later
    `and`/`or` operand, comprehension or lambda holds, before any exit, in a function the command
    reaches by calls made the same way; `branch` when its commands read it only otherwise (a function
    reached only by being mentioned, a callback or a dispatch table, included). The report's
    *Simplicity* counts each. A key is `unused` when a reader a
    record could show didn't run, or nothing reads it; `unmeasured` when every reader runs where no
    record shows it (`read only where no record shows it`), or no change recorded a reader, or no
    recorded caller of its commands ran, each with that reader's why. The
    factory's supervisor keeps a change's typed `/sdlc-factory:build` or `land` but none of its calls,
    so a command only those skills run is unmeasured; one an agent ran is still used. `share` is used
    over used and unused, per kind (`skills`, `commands`, `keys`) and `overall`, the unmeasured in
    neither, beside `coverage` and `missing_because`: the window's changes whose `Close` carries
    ...
    </persisted-output>

### Call 12

Command:
    for t in 'whole history' 'can.t be found' setup_recorded '`overlaps`' '`wraps`' '`capacity`' '`wip`' 'agent_share' 'retro --report' 'under five' '`experience`' '`entries`' 'age_days' 'unknown_details' '`questions`' '## Questions' '`branches`' 'lookback' '`gone`' '`not_rows`' '`outliers`' 'error_share' '`unrecorded`' '`drifted`' 'golden' '`failures`' 'undercount' '`vanished`' '`next_ids`' 'first retrospective' 'after_gate' 'upper bound' '`uncaptured`' '`answered`' '`in_change`' '`none_themes`' '(no theme)' '`truncated`' '`uncited`' '`hand_record`' '`restored`' '`chains`' '`repeats`' 'est_tokens' '`busiest`' '`unlisted`' '`local_why`' 'factory_skills' 'co_change' '`important_unknown`' 'rework_questions' '`serves`' '`moves`' '`release`' 'horizon_days' 'not_yet' '`same_title`' 'scorecard' '`prompts`' '`modes`' '`harness`' 'by_kind'; do printf '%-22s %s\n' "$t" "$(grep -cF -- "$t" docs/REFERENCE.md)"; done
Exit: 0
Output:
    `repeats`              1
    est_tokens             0
    `busiest`              0
    `unlisted`             0
    `local_why`            0
    factory_skills         1
    co_change              3
    `important_unknown`    1
    rework_questions       1
    `serves`               0
    `moves`                0
    `release`              6
    horizon_days           1
    not_yet                2
    `same_title`           1
    scorecard              10
    `prompts`              1
    `modes`                0
    `harness`              2
    by_kind                1

### Call 13

Command:
    for t in 'fewer than five' 'capacity' 'wip' 'at once' 'agent against' 'uncaptured' 'answered' 'in_change' 'first_time' 'first-time' 'uncited' 'none_themes' 'next_ids' 'next id' 'busiest' 'unlisted' 'local_why' 'hosts.local' 'deleted' 'binary' 'est_tokens' 'tokens' 'error' 'most_called' 'start can' 'null while' 'released' 'Serves:' 'reaches' 'recurring' 'dispositions' 'Experience' 'Nits' 'days open' 'since` is null' 'no earlier retrospective' 'item' ; do printf '%-22s %s\n' "$t" "$(grep -cF -- "$t" docs/REFERENCE.md)"; done; grep -n "^## \|^### " docs/REFERENCE.md | sed -n '1,200p' | grep -n -i "retro\|metric\|host\|harness" 
Exit: 0
Output:
    tokens                 7
    error                  10
    most_called            0
    start can              1
    null while             0
    released               17
    Serves:                2
    reaches                18
    recurring              0
    dispositions           1
    Experience             1
    Nits                   4
    days open              1
    since` is null         0
    no earlier retrospective 2
    item                   12
    8:826:### The environment a host's command gets
    10:928:### A host resource the check waits on: the factory's `[park]`
    25:2899:## Retrospectives
    29:3838:## Metrics

### Call 14

Command:
    grep -nF -e 'uncited' -e 'capacity' -e 'local_why' -e 'lookback' -e 'first-time' -e 'Experience' -e '`outliers`' -e 'none_themes' -e 'start can' -e 'upper bound' -e '`prompts`' -e 'after_gate' -e 'setup_recorded' -e 'process.cycle' -e '`entries`' -e '`nits`' -e 'est' docs/REFERENCE.md | grep -v "^.\{0,6\}:.*\btest" | cut -c1-260 | head -60
Exit: 0
Stages: 0 0 141 0
Output:
    459:it makes its own. With `land = "local"`, or a tracker that reads no pull requests, none is made.
    461:GitHub acts on a closing keyword anywhere in a pull request's text, so close quotes the reference
    469:and says how to keep it on a branch of its own. A dropped change whose pull request turns out to have
    475:request even after the key goes back to `local`. What close keeps between its runs is
    482:question's preview adds its paths and any file it deletes, and the report's `fold` holds them all.
    484:same pull request, so it still holds the one shape that gets counted. The commit keeps its author,
    486:an agent or a bot. A commit that arrives after the question is never folded unnamed: the run
    487:refuses, and the next question names it.
    494:Close refuses the rest, lists it and never overwrites it: a branch somebody rebased, amended or
    509:merge keeps. A pull request merged by squash or with a merge commit has landed, but nothing counts
    515:**Landing directly: `[git] direct`.** A base branch on `land = "pr"` may also name the lowest GitHub
    518:request defaults (To switch, below), so it isn't offered again. Any other value is a config
    520:at or above that role, close's question keeps `yes`, which proposes the change as for everyone, and
    522:question word for word as before. The key is read from the base branch as `land` is (the remote's
    531:the change's commit as the question saw it, so a commit added to the branch after the question is
    544:through its pull request. Release, the retrospective and the metrics count a direct landing as
    550:request*.
    553:pull requests too, behind their one question, which says the batch is proposed rather than landed.
    556:question saying `train --begin` pulls it first, and `train --begin` runs `sdlc.py pull-base`
    566:- **While a change waits,** the train's next step is `wait`. The loop reads the pull request through

### Call 15

Command:
    grep -nF -e 'uncited' -e 'capacity' -e 'local_why' -e 'lookback' -e 'first-time' -e 'Experience' -e '`outliers`' -e 'none_themes' -e 'start can' -e 'upper bound' -e '`prompts`' -e 'setup_recorded' -e 'process.cycle' -e '`entries`' -e '`nits`' -e 'dispositions' -e 'Questions' -e 'hotspots' docs/REFERENCE.md | cut -c1-300
Exit: 0
Stages: 0 0
Output:
    2468:read-only rules allow it, `nits` and `findings` too.
    2969:beside `process.cycle`'s `elapsed`, which is unchanged, and the report shows it under the *Cycle
    3147:`hotspots` (the files the most changes touched, with the lines changed and the file's size) and
    3149:than 50 files) read the last 30 closed changes, past the retrospective (`lookback`), since one
    3151:tests never crowd code out: `hotspots` under `code`, `tests` and `docs`, and `co_change` under the
    3257:for a tier with fewer than three; `outliers` names each change more than twice its tier's median
    3414:(`missed`), their gate ejections (`ejections`) and `rate`. It is an upper bound on the round
    3468:change whose start can't be found claims only its own commit, and the commits before it back to
    3528:is `unmeasured`, `why` `no host list`. Its `versions.setup_recorded` counts the hosts by the
    3532:read at each (`remote`, `local`), and `hosts.read.local_why` the local reads by why (`ahead`, the
    3623:**Experience.** `## Experience` records how working with the process felt to the person who lives
    3647:(`{{cycle}}`, `{{throughput}}`, `{{time}}`, `{{capacity}}`, `{{rework}}`, `{{escapes}}`) still
    3677:(`Serves: G1, O4`). With a product doc, `retro`'s `product.uncited` reports each open goal or
    3678:milestone that reaches no open outcome, and `product.none_themes` groups the changes serving
    3679:`none` by their seeds' themes; an uncited item is reported, never refused.
    3705:  never a whole file. Each is joined by path with the lookback's `changes` and `lines_changed`
    3768:  `extra`, `stops` (the three added up, null when any is), `prompts` and `words`, and the tokens
    3802:shows under `## Questions`, after the indicators. Each file is `<name>.sql`, its name of the shape
    3883:`Sdlc-Happy`, which no first-time rate counts. A landing the factory's autopilot made
    4071:trailer from before dispositions, `fresh`, `agents` or `passes` keeps its counts, and `/sdlc:retro`

### Call 16

Command:
    sed -n 3140,3160p docs/REFERENCE.md; echo ----; sed -n 3250,3265p docs/REFERENCE.md; echo ----; sed -n 3520,3540p docs/REFERENCE.md; echo; echo ---; sed -n 3670,3682p docs/REFERENCE.md; echo ---; grep -nF -e 'median and longest' -e '`cycle`' -e '`time`' -e 'how many ran' -e 'ran alongside' -e 'Cycle time' docs/REFERENCE.md | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    **What Claude Code offers: `sdlc.py harness`.** Run by you alone, never by a skill, the
    retrospective, the gate or CI, and in neither the read-only list nor the allow rules: it writes
    `.sdlc/reports/harness-<YYYY-MM-DD>.json` in the main checkout, under the folder's own `*`

    ---
    `unknown`; a seed `shipped` (a closed change names it on `idea:`, or, by id alone, fixed it,
    on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`), `open`, `dropped` when it left
    the register in an `inbox-commit` `Retire`, matched by id or by its title as the register held it, or `vanished` with none of
    these), and `retro-commit` refuses a doc that drops an open id. `status` says a milestone has
    nothing left in its groups when every row is `closed`, `shipped`, `dropped` or `vanished`.
    A goal ends with the outcomes in the product doc it answers to (`- G1. … (O1, O3)`), and a
    milestone has a `Serves:` line beside `Groups:` naming its goal, its outcomes or both
    (`Serves: G1, O4`). With a product doc, `retro`'s `product.uncited` reports each open goal or
    milestone that reaches no open outcome, and `product.none_themes` groups the changes serving
    `none` by their seeds' themes; an uncited item is reported, never refused.

    ### A survey of tests and structure: `/sdlc:survey`

    ---
    3183:`file::name`), its `time` in seconds (a missing, unreadable or zero `time` is `untimed`), and a

### Call 17

Command:
    grep -nF -e 'fewer than five' -e 'after_gate' -e 'first-time' -e 'rework count' -e 'spike' -e "couldn't measure" -e 'unmeasured changes' -e 'over the changes' -e 'Sdlc-Findings' -e 'harness` entries' -e 'permission mode' -e 'plain user entry' -e 'prose` ' -e 'factory_skills' -e 'unlisted' -e 'installed repo' -e 'most closes' -e 'first retrospective' -e '`report`' -e 'wip' -e 'Capacity' -e 'ran at once' -e 'alongside' docs/REFERENCE.md | cut -c1-240
Exit: 0
Stages: 0 0
Output:
    3771:  `trailer` with only the `Sdlc-Findings` counts, `unknown` with neither; and that trailer's
    3858:own (`runs/<agent>.sessions` in the change's folder; its permission mode is `.sdlc/factory.toml`'s
    3883:`Sdlc-Happy`, which no first-time rate counts. A landing the factory's autopilot made
    4014:gates and questions gets a kind, read from its shape, never its words: `after_gate` (typed once a
    4018:after_gate=<n> revise=<n> asked=<n> unprompted=<n> interrupt=<n> fix=<n> harness=<n> command=<n>`
    4021:skill with an `after_gate` stop also gets `Sdlc-AfterGate: <skill> stops=<n>`, naming the skill
    4022:whose WAIT the stop followed; `/sdlc:retro` adds them up as `metrics.extra.after_gate_by`, and
    4023:counts the `after_gate` stops of a commit without the lines, closed before them, as
    4024:`after_gate_unnamed`, never under a skill.
    4033:each `Sdlc-Stage`, and `prompt_modes=` on `Sdlc-Totals`, the permission modes the change ran in
    4062:Ship adds its review's findings as an `Sdlc-Findings` trailer on its own
    4070:person's review; a factory landing writes no `Sdlc-Findings` at all. A
    4092:away goes under `stage: spike`, which owes no artifact; its cost is reported apart as
    4093:`Sdlc-Spike`, never as rework. A spike run on a seed before any change took it
    4094:(`/sdlc-factory:spike`) is costed at its end by `sdlc.py branch-figures <branch> --since <time>`,
    4095:read-only, which reads this repo's transcripts for the entries on the spike's branch from its start,
    4098:so agents that ran side by side add up to more than the clock time. The factory carries each row into the change's `runs/spike.jsonl`, and close adds to
    4102:A change with seed rows and no spike of its own gets the line with those keys alone; a lower bound,
    4162:cause's share of `ready_wait` over the changes whose line carries the fields every split has
    4191:over the changes whose line carries the fields every idle split has had, `idle_decide`,

### Call 18

Command:
    sed -n 3540,3560p docs/REFERENCE.md; echo ---; sed -n 3640,3650p docs/REFERENCE.md; grep -nF -e 'closes' -e 'not name' docs/REFERENCE.md | sed -n 1,400p | awk -F: '$1>3490 && $1<3560' | cut -c1-200
Exit: 0
Stages: 0 0 0 0
Output:
    replaces it, and a bare rerun keeps the day's `session`, so a paid probe is never lost.

    `sdlc.py retro`'s `harness` reads those files alone and never runs `claude`. With none it is
    `{"state": "unmeasured", "why": "no snapshot: run sdlc.py harness"}`. Otherwise it gives `newest`
    and `before` (dates, `before` null with one snapshot), `probed` (the same for the snapshots with a
    `session`), `claude` (`from`, `to`), and `appeared` and `disappeared` per kind (`cli`, `flags`,
    `tools`, `commands`, `agents`): `cli` and `flags` compare the two newest snapshots, the session
    kinds the two newest with a `session`. A kind null on either side is under `unmeasured`, never all
    ---
    Override the template in `.sdlc/templates/`: an override without its `## Scorecard`, `## Spend` or
    `## Indicators` section and their `{{scorecard}}`, `{{spend}}` and `{{indicators}}` is reported as
    breaking after an update, since the next retrospective reads the scorecard and indicator tables
    back. The pillar sections (`{{speed}}`, `{{quality}}`, `{{autonomy}}`, `{{cost}}`,
    `{{simplicity}}`), `{{insights}}`, `{{experience}}`, `{{questions}}` and `{{tests}}` are optional: an override
    without one just doesn't show it. An override without `{{scorecard}}` renders as before, its `{{window}}` holding the
    Value band, the coverage lines and the *By way of building* table, and every older placeholder
    (`{{cycle}}`, `{{throughput}}`, `{{time}}`, `{{capacity}}`, `{{rework}}`, `{{escapes}}`) still
    filled. Its figures are `sdlc.py retro`'s, which counts changes close couldn't measure but never
    reads them as zero. The report runs one host command, `retro.indicators`, as `retro` does, and never
    `retro.evidence` or `retro.test_times`, whose figures `## Tests` takes from the reading `retro`

### Call 19

Command:
    grep -nF -e 'first time' -e 'rework within' -e 'all_first' -e 'Sdlc-Rework' -e 'uncaptured' -e 'as stops, unclassified' -e 'looks typed' docs/REFERENCE.md | cut -c1-220; grep -n "uncaptured\|in_change\|all_first\|first_time\|\"busiest\"\|\"unlisted\"\|\"capacity\"\|\"wip\"" scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    scripts/closing.py:764:            first_time = sdlc.metrics.happy(events, summary, factory, tier, done, fixed, landed)
    scripts/closing.py:765:            extra = sdlc.metrics.in_change_trailers(
    scripts/closing.py:766:                done, first_time, _spike_keys(main, f"{branch}:{folder}", events, summary)
    scripts/metrics.py:19:    in_change_trailers(done, first_time, spiked)  -> [line]
    scripts/metrics.py:2489:def in_change_trailers(done: dict, first_time: dict, spiked: dict | None) -> list[str]:
    scripts/metrics.py:2496:    lines.append(f"Sdlc-Happy: {_pairs(first_time)}")
    scripts/retro.py:1391:        "uncaptured": len(changes) - len(captured),
    scripts/retro.py:1423:            "in_change": _in_change_summary(ms, median),
    scripts/retro.py:2629:def _in_change_summary(ms: list[dict], median) -> dict:
    scripts/retro.py:2634:    first_time = {}
    scripts/retro.py:2640:            first_time[stage] = round(sum(m != "no" for m in marks) / len(marks), 2)
    scripts/retro.py:2646:        "first_time": first_time,
    scripts/retro.py:2648:        "all_first": (
    scripts/retro.py:2684:        "uncaptured": len(dropped) - len(captured),
    scripts/retro.py:3069:        "cycle": None, "time": None, "wip": None, "capacity": None,
    scripts/retro.py:3115:    out["wip"] = {
    scripts/retro.py:3123:    out["capacity"] = {
    scripts/retro.py:5267:        "cycle": unmeasured, "time": unmeasured, "capacity": unmeasured,
    scripts/retro.py:5305:        wip = process["wip"]
    scripts/retro.py:5306:        values["capacity"] = (

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    t = p.read_text()
    start = t.index("What `retro` gives:\n")
    end = t.index("## Step 1 — Read what sets the lens")
    new = """**How to read it.** The top-level names group the figures, each pass in Step 2 names the ones it
    reads, and `docs/REFERENCE.md`, *Retrospectives*, describes any field whose name isn't enough.
    These hold everywhere:

    - A null is unmeasured, never read as zero: its `why`, `note` or `missing_because` is beside it.
    - `unknown` is never good news or bad: it is what history doesn't hold, never guessed.
    - A figure is read with its `n`: a small `n`, or a `coverage` that is `greyed` (under half its
      changes), is a hint, never a finding. A `trend`, in `scorecard` or `bugs.rate`, is `unknown`
      without a `last` or under five changes either side.
    - Before reading any trend, rule out `process.underneath.changed`: a Claude Code, model or plugin
      version that moved can shift every figure at once.
    - A `problems` entry, anywhere, is reported, never guessed around.

    **What a name doesn't say:**

    - `report` is the path `retro-commit` writes the report to; `sdlc.py retro --report` prints it.
    - `by_way`: a change built by hand is missing its dollars, never $0.
    - `work_mix`, `time_to_users` and `follow_through` say whether the work was aimed right. A
      follow-through row's `same_title` names a change whose title matches but which doesn't name it:
      a question for you, never a count.
    - `spend`: an `unrecorded` change is in no call or word figure, never zero.
    - `tests.failures` undercounts, as its `note` says: cite it with that caveat, and never call a
      test with no recorded failure useless.

    """
    p.write_text(t[:start] + new + t[end:])
    EOF
    wc -c skills/retro/SKILL.md
Exit: 0
Output:
       32006 skills/retro/SKILL.md

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("""- `by_way`: a change built by hand is missing its dollars, never $0.
    """, "")
    rep("""- `spend`: an `unrecorded` change is in no call or word figure, never zero.
    """, "")
    rep("""   A file at the top of `hotspots.code` is one most changes had to touch: say whether that is a boundary
       missing.""" if False else """   at the top of `hotspots.code` is one most changes had to touch: say whether that is a boundary
       missing.""", """   at the top of `hotspots.code` is one most changes had to touch: say whether that is a boundary
       missing. A hotspot's null `lines` is a binary or empty file, or with `gone` a deleted one.""")
    rep("""3. **Process.** The process doc's signals, computed: change age, `rework` (each link with what it
       fixed), the tier mix""", """3. **Process.** The process doc's signals, computed: change age, `rework` (each link with what it
       fixed, only as someone declared it), the tier mix""")
    rep("""   whether the later change fixed the earlier one, and if so, that its `reworks:` line was missed.
       Say what each one says.""", """   whether the later change fixed the earlier one, and if so, that its `reworks:` line was missed.
       They are questions, never counted as rework. Say what each one says.""")
    rep("""   - how far stops are above `required` and `target`;""", """   - how far stops are above `required` and `target`, read as upper bounds: a harness message that
         arrives as a plain user entry looks typed, so it can count as an `extra` stop;""")
    rep("""   - which kinds of extra stop recur (`extra`): an `after_gate` or `asked` kind recurring across
         changes is a skill that could ask it in its WAIT instead, and a seed naming the skill;
         `revise` and `unprompted` are the person's own conversation, worth naming, not cutting;
         `fix` is the review working, not a cost to cut;""", """   - which kinds of extra stop recur (`extra`): an `after_gate` (typed once the WAIT was answered)
         or `asked` (answering a question the agent put in prose) recurring across changes is a skill
         that could ask it in its WAIT instead, and a seed naming the skill; `revise` (before the WAIT)
         and `unprompted` are the person's own conversation, worth naming, not cutting; `fix` (asking
         for the review's findings to be fixed) is the review working, not a cost to cut;""")
    rep("""     seed naming what keeps failing. Read it beside `recorded`: a few changes are anecdote;""", """     seed naming what keeps failing. Read it beside `recorded`: a few changes are anecdote, and an
         `unrecorded` one is in no call or word figure;""")
    rep("""   - from `in_change`, which stage most often misses first time""", """   - from `in_change`, rework within each change, never the follow-up `rework`: which stage most
         often misses first time""")
    p.write_text(t)
    EOF
    grep -n "in_change\|hotspots.code" skills/retro/SKILL.md
Exit: 0
Output:
    119:   at the top of `hotspots.code` is one most changes had to touch: say whether that is a boundary
    144:   - from `in_change`, rework within each change, never the follow-up `rework`: which stage most

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("""   - the review's noise: per pass, the findings answered `wrong` against all its answered ones,""",
        """   - the review's noise, from the `dispositions`, summed over the `answered` changes alone: per
         pass, the findings answered `wrong` against all its answered ones,""")
    rep("""   one tied to a change counts toward neither.
    """, """   one tied to a change counts toward neither, and, on issues, that `unknown_details` leaves the
       figures needing a fixed bug's details lower bounds.
    """)
    rep("""   `unknown`, say why and propose nothing about the review's depth. Each such seed states both
       rates and how many changes they rest on: a few changes are anecdote.""",
    """   `unknown`, say why and propose nothing about the review's depth. Each such seed states both
       rates and how many changes they rest on: a few changes are anecdote. Read each approval in
       `rate.window.by_approval` apart, never folded together, and judge no `rate.by_version` version
       that is `not_yet`.""")
    p.write_text(t)
    EOF
    sed -n 218,300p skills/retro/SKILL.md
Exit: 0
Output:
       Last, **re-rank the register** for that direction, from `entries`, so status's Next up starts
       the next cycle in the order this retrospective decided. Propose only the lines that change,
       each with one reason:
       - `Priority: high` for what the new goals and milestones make urgent, or what a pass found
         biting now (stops past their target, a rule a seed says is broken, landed work unpushed);
       - `Priority: low` for what the direction puts off;
       - removing a `Priority:` line that no longer holds;
       - a `Theme:` for an entry without one, reusing a theme already in use when one fits.

       Never a nit or an entry being built: `entries` leaves both out. A seed you judge no longer
       wanted is not re-ranked: name it as a retire candidate, for the person to retire with
       `/sdlc:idea <id>`. A retrospective never removes or rewrites an entry, and `retro-commit`
       refuses one that does.

    ## Step 3 — Give each finding a disposition

    Every finding ends in exactly one of these, or it doesn't go in the report:

    - **Seed**: a `.sdlc/work/inbox.md` entry, `## [<id>] [idea] Title`, with a short paragraph: the

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("""   judged from `product.evidence` against each outcome's measure in the product doc. Score every""",
        """   judged from `product.evidence` against each outcome's measure in the product doc: what a row
       means is the host's, passed through unread. Score every""")
    rep("""   Name each `uncited` goal and milestone with its `why`, as `G7 (…): none`. For each""",
        """   Name each `uncited` goal and milestone, whose `serves` reach no open outcome, with its `why`,
       as `G7 (…): none`: `none` reaches no outcome, `closed` only struck ones, and `unknown` names an
       id neither doc holds. For each""")
    rep("""   from a host, of `n`, with `unknown` beside it, since a change with no line could be either.""",
        """   from a host, of `n`, with `unknown` beside it, never read as `self`, since a change with no
       line could be either.""")
    rep("""   `hosts.busiest` beside this repo's `by_way` where the cost of building by hand is in question.""",
        """   `hosts.busiest` beside this repo's `by_way` where the cost of building by hand is in question:
       a change built by hand is missing its dollars, never $0. `hosts.versions.setup_recorded` is the
       version a host's setup last recorded, never the one it runs: never call a host behind on it.""")
    p.write_text(t)
    EOF
    wc -c skills/retro/SKILL.md; sed -n 38,80p skills/retro/SKILL.md
Exit: 0
Output:
    - A null is unmeasured, never read as zero: its `why`, `note` or `missing_because` is beside it.
    - `unknown` is never good news or bad: it is what history doesn't hold, never guessed.
    - A figure is read with its `n`: a small `n`, or a `coverage` that is `greyed` (under half its
      changes), is a hint, never a finding. A `trend`, in `scorecard` or `bugs.rate`, is `unknown`
      without a `last` or under five changes either side.
    - Before reading any trend, rule out `process.underneath.changed`: a Claude Code, model or plugin
      version that moved can shift every figure at once.
    - A `problems` entry, anywhere, is reported, never guessed around.

    **What a name doesn't say:**

    - `report` is the path `retro-commit` writes the report to; `sdlc.py retro --report` prints it.
    - `work_mix`, `time_to_users` and `follow_through` say whether the work was aimed right. A
      follow-through row's `same_title` names a change whose title matches but which doesn't name it:
      a question for you, never a count.
    - `tests.failures` undercounts, as its `note` says: cite it with that caveat, and never call a
      test with no recorded failure useless.

    ## Step 1 — Read what sets the lens

### Call 24

Command:
    grep -nF -e '(no theme)' -e 'first retrospective' -e '`overlaps`' -e '`wraps`' -e 're-rank' -e 'est_tokens' -e 'bytes' -e "nits\` " -e 'by theme' docs/REFERENCE.md | cut -c1-250
Exit: 0
Stages: 0 0
Output:
    884:the bound, and no key is added. Each reading also records memory wanted and has, in bytes, for
    1487:the same paths, retired by the ship whose diff fixes it, and counted by theme and age by
    1491:`sdlc.py nits` lists them (`--change NNN` or `--touching <path>…` to narrow), and `vet` reports
    1540:its `Theme:` and `Priority:` (`RERANK_KEYS`, as a retrospective's re-rank), or any entry's kind. With the register on GitHub issues, the groom is recorded instead in
    1828:lists each with its change (or `tagged [building]`), and `sdlc.py bugs` and `sdlc.py nits` give each
    1829:entry a `building` key, the open change's folder name or null. `nits` also gives each a `taken_by`
    1848:its `[theme]`, then a count, and `status --all` lists every candidate, grouped by theme, with
    1866:with the best-ranked line first and `(no theme)` last, then how many seeds wait on an `After:`,
    2468:read-only rules allow it, `nits` and `findings` too.
    3501:is one, and appends the seeds. It also re-ranks the register for the new direction: the same
    3507:`retro-commit --from <file>` makes the seeds' and the re-rank's edits itself, from an edit file
    3563:and never a plugin. In the plugin's own repo alone, `overlaps` lists each overlap marker in
    3569:names; `wraps` lists each `wrap` with `present` here and `elsewhere: unmeasured`. In every other
    3586:response isn't flattened to a whole minute; the first retrospective after 189 compares against its
    3707:  it (`paid_by`). `ranked_by` is the unit; `units` lists each unit with its rows.

### Call 25

Command:
    sed -n 2629,2665p scripts/retro.py; sed -n 3110,3135p scripts/retro.py; grep -n '"busiest"\|"unlisted"' scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
            rows["1" if n == 1 else "2" if n == 2 else "3+"].append(c)
        out["capacity"] = {
            key: {"n": len(cs), **{k: median([totals(c).get(k) for c in cs])
                                   for k in ("elapsed", "agent", "response")}}
            for key, cs in rows.items()
        }  # fmt: skip
        return out


    def pull_requests(changes: list[dict]) -> dict | None:
        """How the window's changes that landed through a pull request (527) did, None with none:
        `landed`, how many; `review_wait_hours`, the median time from the proposal (the `Close`
        commit's author date) to GitHub's merge (its committer date); and what no commit records, each
        `unmeasured`, never 0. Pure."""
    scripts/retro.py:8242:    return {"rows": rows, "excluded": excluded, "unlisted": unlisted, "discovery": discovery}
    scripts/retro.py:8296:            "unlisted": None if listed["unlisted"] is None else len(listed["unlisted"]),
    scripts/retro.py:8304:        "busiest": None
    scripts/retro.py:8331:    unlisted = "not known" if r["unlisted"] is None else str(r["unlisted"])
    scripts/retro.py:8390:    if listed["unlisted"] is None:
    scripts/retro.py:8392:    for path in listed["unlisted"] or []:

### Call 26

Command:
    wc -c skills/retro/SKILL.md && uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_findings.py tests/test_retro.py -k "retro or findings or nits or origin or rating or rerank or tune or survey or budget or scorecard or aim or workaround or noise or number" 2>&1 | grep -E "FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
       33260 skills/retro/SKILL.md
    FAILED tests/test_skills.py::test_the_retro_skill_names_the_coverage_fields
    FAILED tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due
    FAILED tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:retro]
    FAILED tests/test_skills.py::test_retro_skill_reads_origins - assert '`origin...
    FAILED tests/test_skills.py::test_retro_cites_the_report_and_lets_the_script_write_it
    FAILED tests/test_skills.py::test_the_retro_skill_reads_the_last_rating - ass...
    FAILED tests/test_skills.py::test_retro_closes_its_own_loop_and_release_says_when_one_is_due
    FAILED tests/test_skills.py::test_ship_records_its_findings_and_close_and_retro_name_the_numbers
    FAILED tests/test_retro.py::test_the_retro_skill_s_process_pass_reads_workarounds
    9 failed, 641 passed in 49.48s

### Call 27

Command:
    uv run --group dev pytest -q "tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:retro]" 2>&1 | grep -E "^E" | head; grep -n "READS_CONFIG" -A3 tests/test_skills.py | grep -n retro; grep -n '"sdlc:retro"' tests/test_skills.py scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    E           AssertionError: sdlc:retro: never reads retro.evidence
    E           assert ('retro.evidence' in "---\nname: retro\ndescription: Run a retrospective, the outermost loop — look across every change and release since t...branch_left` or\n`proposal_left`, say what is still there. With `kept`, name th
    tests/test_skills.py:198:    "sdlc:retro": [
    tests/test_skills.py:355:    "sdlc:retro": ["status changes", "seed's heading line"],
    tests/test_skills.py:479:    flat = " ".join(_wait_section("sdlc:retro").split())
    tests/test_skills.py:613:    "sdlc:retro": ["docs.process.guide"],
    tests/test_skills.py:1164:@pytest.mark.parametrize("name", ["sdlc:release", "sdlc:retro"])
    tests/test_skills.py:1654:    size = len(BY_ID["sdlc:retro"].read_bytes())
    tests/test_skills.py:1791:@pytest.mark.parametrize("name", ["sdlc:intent", "sdlc:spec", "sdlc:retro", "sdlc:setup"])
    tests/test_skills.py:3340:    text = BY_ID["sdlc:retro"].read_text(encoding="utf-8")
    tests/test_skills.py:3349:    text = BY_ID["sdlc:retro"].read_text(encoding="utf-8")
    tests/test_skills.py:3362:    text = BY_ID["sdlc:retro"].read_text(encoding="utf-8")

### Call 28

Command:
    sed -n 196,212p tests/test_skills.py; for k in retro.evidence retro.indicators retro.test_times retro.test_paths retro.doc_paths retro.guards; do printf '%s %s\n' $k "$(grep -c "$k" skills/retro/SKILL.md)"; done
Exit: 0
Output:
            "docs.process",
            "docs.policy",
            "docs.direction",
            "docs.context",
            "docs.product",
            "retro.evidence",
            "work.edits",
            "review.sensitive",
            "review.irreversible",
        ],
        "sdlc:setup": [
            "retro.indicators",
            "git.attribution",
            "review.sensitive",
    retro.evidence 0
    retro.indicators 0
    retro.test_times 1
    retro.test_paths 0
    retro.doc_paths 0
    retro.guards 0

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("""   judged from `product.evidence` against each outcome's measure in the product doc: what a row
       means is the host's, passed through unread.""", """   judged from `product.evidence`, a row per `retro.evidence` command, against each outcome's
       measure in the product doc: what a row means is the host's, passed through unread.""")
    rep("""a `host` row, whose meaning is the host's.""", """a `host` row (one per `retro.indicators` command, its
       meaning the host's).""")
    p.write_text(t)
    EOF
    sed -n 112,125p skills/retro/SKILL.md
Exit: 0
Output:
    2. **Architecture.** Structural problems the counts or the docs point at: one file or function
       doing several jobs, a boundary missing (something wired in where it should be behind an
       interface), the same logic in two places. Name the files and say what shape would fix it.
       Each finding cites the `architecture` number behind it: a hotspot, a `co_change` pair, a
       file's `growth`, a kind's `totals` against `then`, a `host` row (one per `retro.indicators` command, its
       meaning the host's).
       `hotspots` and `co_change` read the last 30 closed changes, past `since`. A `mixed` pair, a code file
       and its own test or doc, is expected, not coupling. A finding with no number behind it says it
       rests on reading alone. A lock or generated file in `largest` is named and passed over. A file
       at the top of `hotspots.code` is one most changes had to touch: say whether that is a boundary
       missing. A hotspot's null `lines` is a binary or empty file, or with `gone` a deleted one.
    3. **Process.** The process doc's signals, computed: change age, `rework` (each link with what it
       fixed, only as someone declared it), the tier mix (tier drift: is everything becoming Tier 2?),
       impacts per release. Ask about each of `rework_questions` that holds more than a line or two:

### Call 30

Command:
    git diff --stat; awk 'length > 100 {print FILENAME": "FNR": "length}' skills/retro/SKILL.md | head
Exit: 0
Stages: 0 0
Output:
     docs/REFERENCE.md     |  26 ++++-
     skills/retro/SKILL.md | 280 ++++++++++----------------------------------------
     tests/test_skills.py  |  10 ++
     3 files changed, 90 insertions(+), 226 deletions(-)
    skills/retro/SKILL.md: 3: 986
    skills/retro/SKILL.md: 21: 104
    skills/retro/SKILL.md: 119: 140
    skills/retro/SKILL.md: 247: 103
    skills/retro/SKILL.md: 278: 129
    skills/retro/SKILL.md: 348: 112
    skills/retro/SKILL.md: 360: 194
    skills/retro/SKILL.md: 367: 158
    skills/retro/SKILL.md: 374: 165
    skills/retro/SKILL.md: 379: 141

### Call 31

Command:
    git show HEAD:skills/retro/SKILL.md | awk 'length > 100 {print FNR": "length}' | head -12; sed -n 21p skills/retro/SKILL.md
Exit: 0
Output:
    3: 986
    21: 104
    79: 106
    83: 105
    94: 115
    120: 124
    134: 103
    215: 110
    217: 143
    220: 152
    418: 103
    446: 129
    The process has three loops. The **change loop** (intent → spec → plan → build → ship → close)

### Call 32

Command:
    git diff -U0 skills/retro/SKILL.md | grep -v "^-" | sed -n '1,200p' | grep -n "^@@\|^+" | awk -F: '{print}' | tail -80
Exit: 0
Stages: 0 0 0 0 0 0
Output:
    56:+   one tied to a change counts toward neither, and, on issues, that `unknown_details` leaves the
    57:+   figures needing a fixed bug's details lower bounds.
    58:@@ -378 +203,3 @@ Each finding is one line: what it is, the evidence from Step 0 or 1, and its dis
    59:+   rates and how many changes they rest on: a few changes are anecdote. Read each approval in
    60:+   `rate.window.by_approval` apart, never folded together, and judge no `rate.by_version` version
    61:+   that is `not_yet`.
    62:@@ -396 +223,2 @@ Each finding is one line: what it is, the evidence from Step 0 or 1, and its dis
    63:+   judged from `product.evidence`, a row per `retro.evidence` command, against each outcome's
    64:+   measure in the product doc: what a row means is the host's, passed through unread. Score every
    65:@@ -404 +232,3 @@ Each finding is one line: what it is, the evidence from Step 0 or 1, and its dis
    66:+   Name each `uncited` goal and milestone, whose `serves` reach no open outcome, with its `why`,
    67:+   as `G7 (…): none`: `none` reaches no outcome, `closed` only struck ones, and `unknown` names an
    68:+   id neither doc holds. For each
    69:@@ -428 +258,2 @@ Each finding is one line: what it is, the evidence from Step 0 or 1, and its dis
    70:+   from a host, of `n`, with `unknown` beside it, never read as `self`, since a change with no
    71:+   line could be either.
    72:@@ -435 +266,3 @@ Each finding is one line: what it is, the evidence from Step 0 or 1, and its dis
    73:+   `hosts.busiest` beside this repo's `by_way` where the cost of building by hand is in question:
    74:+   a change built by hand is missing its dollars, never $0. `hosts.versions.setup_recorded` is the
    75:+   version a host's setup last recorded, never the one it runs: never call a host behind on it.

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    for word in ("`uncited`", "`none_themes`", "`recurring`", "`Serves:`"):
            assert word in passes, word
        step0 = text.split("## Step 0")[1].split("## Step 1")[0]
        for word in ("`serves`", "`uncited`", "`none_themes`"):
            assert word in step0, word
    ''', '''    for word in ("`uncited`", "`none_themes`", "`recurring`", "`Serves:`", "`serves`"):
            assert word in passes, word
        for why in ("`none` reaches no outcome", "`closed` only struck ones", "`unknown` names an"):
            assert why in " ".join(passes.split()), why  # 818: the `why`s, where the pass reads them
    ''')
    rep('''    step0 = " ".join(text.split("## Step 0")[1].split("## Step 1")[0].split())
        for word in ("`tests`", "`times`", "`drifted`", "`due`", "`slow`", "`retro.test_times`"):
            assert word in step0, word
    ''', '''    step0 = " ".join(text.split("## Step 0")[1].split("## Step 1")[0].split())
        assert "`tests.failures` undercounts" in step0 and "useless" in step0
        step7 = " ".join(text.split("## Step 7")[1].split("## Out of scope")[0].split())
        for word in ("`tests.due`", "`tests.times.state`", "`retro.test_times`"):
            assert word in step7, word  # 818: read where the end lines use them
    ''')
    rep('''    assert "`origins`" in steps["0"]
        direction = steps["2"].split("5. **Direction.**")[1]
        reading = direction.split("Read `origins.host`")[1].split("Then,")[0]
        assert "`unknown`" in reading and "say nothing about origins" in reading
    ''', '''    direction = steps["2"].split("5. **Direction.**")[1]
        reading = direction.split("Read `origins.host`")[1].split("Then,")[0]
        assert "`unknown`" in reading and "say nothing about origins" in reading
        assert "never read as `self`" in reading  # 818: said where `origins` is read
    ''')
    rep('''    assert "`process`" in steps["0"] and "never read as zero" in steps["0"]
    ''', '''    assert "`report`" in steps["0"] and "never read as zero" in steps["0"]
    ''')
    rep('''    """190 R12: Step 0 names `experience`, the Direction pass weighs it as a hint, and Step 7 says
        whether a rating was recorded."""
        steps = _steps("retro")
        assert "`experience`" in steps["0"]
    ''', '''    """190 R12: the Direction pass reads `experience` and weighs it as a hint, and Step 7 says
        whether a rating was recorded."""
        steps = _steps("retro")
    ''')
    rep('''    step0 = text.split("## Step 0")[1].split("## Step 1")[0]
        assert "`direction`" in step0 and "`next_ids`" in step0 and "`vanished`" in step0
        direction = text.split("5. **Direction.**")[1].split("## Step 3")[0]
    ''', '''    direction = text.split("5. **Direction.**")[1].split("## Step 3")[0]
        assert "`direction.items`" in direction and "`next_ids`" in direction
        assert "`vanished`" in direction and "a `dropped` one was retired on purpose" in direction
    ''')
    rep('''    step0 = retro.split("## Step 0")[1].split("## Step 1")[0]
        assert "`metrics`" in step0 and "`uncaptured`" in step0
        process = retro.split("3. **Process.**")[1].split("4. **Direction.**")[0]
        assert "`metrics`" in process and "`required`" in process and "`target`" in process
        # Rework within a change is read beside its cost, and never confused with follow-up rework.
        assert "`in_change`" in step0 and "`in_change`" in process
        assert "follow-up `rework`" in step0
    ''', '''    process = retro.split("3. **Process.**")[1].split("4. **Product**")[0]
        assert "`metrics`" in process and "`required`" in process and "`target`" in process
        assert "`uncaptured`" in process and "upper bounds" in process
        # Rework within a change is read beside its cost, and never confused with follow-up rework.
        assert "`in_change`" in process and "never the follow-up `rework`" in process
    ''')
    p.write_text(t)
    p = Path("tests/test_retro.py")
    t = p.read_text()
    rep('''    """184 R14: Step 0 lists `scorecard`, and Step 2's process pass reads''', '''    """184 R14: Step 0 says how `scorecard`'s trend reads, and Step 2's process pass reads''')
    rep('''    assert "- `scorecard`:" in step0
    ''', '''    assert "`scorecard`" in step0 and "under five changes either side" in " ".join(step0.split())
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_findings.py tests/test_retro.py 2>&1 | grep -E "FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due
    1 failed, 1322 passed in 66.46s (0:01:06)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due 2>&1 | grep -E "^E" | head -5; grep -n "tests.times\|test_times" skills/retro/SKILL.md
Exit: 0
Output:
    E           AssertionError: `retro.test_times`
    E           assert '`retro.test_times`' in "— Report and stop With `land` `pr`, start with what `pull-request.md`'s Step 7 says: nothing is on `main` yet. Give t...tory.toml` key, or both, joined by `and`, by the files the findings' keys li
    445:`tests.times.state` isn't `ok`, end with: `No test times, so /sdlc:survey ranks no test by cost:
    446:set retro.test_times to time them.` When `hosts.read.unlisted` is above 0, end with: `<n> installed repo(s) not

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    t = p.read_text()
    old = '''    for word in ("`tests.due`", "`tests.times.state`", "`retro.test_times`"):
            assert word in step7, word  # 818: read where the end lines use them
    '''
    assert t.count(old) == 1
    t = t.replace(old, '''    for word in ("`tests.due`", "`tests.times.state`", "set retro.test_times to time them"):
            assert word in step7, word  # 818: read where the end lines use them
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 13.39s

### Call 36

Command:
    wc -c skills/retro/SKILL.md; git grep -n "What \`retro\` gives\|SURVEY_BUDGET\|stays under its budget\|retro's Step 0\|Step 0's list" -- README.md docs/ guide/ skills/ plugins/ AGENTS.md | head
Exit: 0
Stages: 1 0
Output:
       33332 skills/retro/SKILL.md

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    t = p.read_text()
    assert t.count("RETRO_BUDGET = 37_500\n") == 1
    p.write_text(t.replace("RETRO_BUDGET = 37_500\n", "RETRO_BUDGET = 33_500\n"))
    EOF
    uv run --group dev pytest -q tests/test_skills.py::test_retro_s_skill_stays_under_its_budget 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.29s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_retro_s_skill_stays_under_its_budget 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: retro's SKILL.md is 33528 bytes
    E       assert 33528 <= 33500
    1 failed in 0.14s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_retro_skill_reads_origins tests/test_skills.py::test_ship_records_its_findings_and_close_and_retro_name_the_numbers tests/test_skills.py::test_the_retro_skill_names_the_coverage_fields tests/test_retro.py::test_the_retro_skill_s_process_pass_reads_workarounds tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due 2>&1 | grep -E "^E   .*Assert|^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert 'never read as `self`' in ' as evidence from use in another repo: set it against each goal, milestone or bet the direction and product docs say ...ss.wraps` row with its `present`, a wrap to revisit; never pro
    E           AssertionError: `none` reaches no outcome
    FAILED tests/test_skills.py::test_retro_skill_reads_origins - AssertionError:...
    FAILED tests/test_skills.py::test_ship_records_its_findings_and_close_and_retro_name_the_numbers
    FAILED tests/test_skills.py::test_the_retro_skill_names_the_coverage_fields
    FAILED tests/test_retro.py::test_the_retro_skill_s_process_pass_reads_workarounds
    FAILED tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due
    5 failed in 0.33s

### Call 40

Command:
    wc -c skills/retro/SKILL.md && uv run --group dev pytest -q tests/test_skills.py::test_retro_skill_reads_origins tests/test_skills.py::test_ship_records_its_findings_and_close_and_retro_name_the_numbers tests/test_skills.py::test_the_retro_skill_names_the_coverage_fields tests/test_retro.py::test_the_retro_skill_s_process_pass_reads_workarounds tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due tests/test_skills.py::test_retro_s_skill_stays_under_its_budget 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
       33332 skills/retro/SKILL.md
    6 passed in 0.12s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_retro_s_readings_are_each_said_once 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.29s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_retro_s_readings_are_each_said_once 2>&1 | grep -E "^E  .*Assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('missing its dollars, never $0', 0)
    1 failed in 0.63s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_retro_s_readings_are_each_said_once 2>&1 | grep -E "^E  .*Assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('They are questions, never counted as rework', 2)
    1 failed in 0.11s

### Call 44

Command:
    wc -c skills/retro/SKILL.md && git diff --stat && uv run --group dev pytest -q tests/test_skills.py::test_retro_s_readings_are_each_said_once tests/test_skills.py::test_retro_s_skill_stays_under_its_budget 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
       33332 skills/retro/SKILL.md
     docs/REFERENCE.md     |  26 ++++-
     skills/retro/SKILL.md | 283 +++++++++++---------------------------------------
     tests/test_retro.py   |   4 +-
     tests/test_skills.py  |  83 ++++++++++++---
     4 files changed, 150 insertions(+), 246 deletions(-)
    2 passed in 0.07s

### Call 45

Command:
    export SDLC_BASE=$(git merge-base HEAD main) && sh -ec 'git diff --quiet "$SDLC_BASE" -- scripts/ templates/' && echo check1 ok; sh -ec 'test "$(git show "$SDLC_BASE":skills/retro/SKILL.md | sed -n "/^## Step 4/,\$p")" = "$(sed -n "/^## Step 4/,\$p" skills/retro/SKILL.md)"' && echo check2 ok; uv run --quiet --script scripts/sdlc.py accept 818 2>&1 | tail -8
Exit: 0
Output:
    check1 ok
    check2 ok
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "be3896a149964c74d9a07a42b27c0bcdb47c153e",
      "problems": [],
      "warnings": []
    }

### Call 46

Command:
    git grep -n -i "budget" -- README.md docs/ AGENTS.md | grep -i "skill" | head; git grep -n "retro.*Step 0\|Step 0.*retro\|retro's SKILL" -- README.md docs/ | head
Exit: 0
Stages: 1 0
Output:
    docs/CONTRIBUTING.md:215:the skills' budgets, AGENTS.md's shape and the term scan, which read files alone and take about
    docs/FEATURES.md:129:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans

### Call 47

Command:
    sed -n 210,220p docs/CONTRIBUTING.md; grep -rn "static" tests/conftest.py | head; grep -rn "budget" tests/conftest.py | head
Exit: 0
Stages: 1 0
Output:
    a red one stops the rest (502).

    Before any pytest run or remote gate, every form of `./check.sh` but `--rest` and `--failed` with
    named ids runs `pytest --static` (646): only the tests `STATIC` in `tests/static_gate.py` names,
    the skills' budgets, AGENTS.md's shape and the term scan, which read files alone and take about
    2 s, so a change rebased past one of them is red in seconds rather than at the end of the suite.
    Under `--remote` its red starts no remote: it exits 75 with the line a remote that couldn't run
    prints, naming the local gate, so no gate record says `Remote:` for a run that never started, and
    the factory's fallback runs the local gate, whose own static step decides the attempt. A test in
    the set takes no fixture (`static_gate.offenders()` refuses one), which is what keeps the set
    tests/conftest.py:93:    the tests the red tip's gate record names (564); and `--static`, which `./check.sh` passes
    tests/conftest.py:94:    first, only the static tests `static_gate.STATIC` names (646)."""
    tests/conftest.py:96:        "--static",
    tests/conftest.py:98:        help="the static tests check.sh runs first: only those static_gate.py names",
    tests/conftest.py:141:    Under `--static` (646), every test but those `static_gate.STATIC` names is; an id it names
    tests/conftest.py:144:    if config.getoption("static"):
    tests/conftest.py:146:            raise pytest.UsageError("--static picks its own tests: never with --round, --rest "
    tests/conftest.py:148:        _keep_static(config, items)
    tests/conftest.py:208:    """Under `--static`, a test file the set names no test of is never collected, so the step
    tests/conftest.py:210:    if not config.getoption("static") or not collection_path.is_file():

### Call 48

Command:
    grep -n "budget\|STATIC\b\|STATIC =" tests/static_gate.py | head -20; grep -rn "static_gate\|STATIC" tests/test_*.py | head -5
Exit: 0
Stages: 0 0
Output:
    3:Each test in `STATIC` reads this repo's files and nothing else: the skills' budgets, AGENTS.md's
    16:STATIC: tuple[str, ...] = (
    17:    "tests/test_skills.py::test_setup_s_skill_stays_under_its_budget",
    19:    "tests/test_skills.py::test_ship_s_skill_stays_under_its_budget",
    20:    "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets",
    21:    "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets",
    30:    return {i.split("::", 1)[0] for i in STATIC}
    34:    """`items` split into those in `STATIC` and the rest, each in its order."""
    35:    named = set(STATIC)
    41:    """The ids in `STATIC` no collected item has."""
    43:    return [i for i in STATIC if i not in have]
    tests/test_impact_gate.py:20:import static_gate
    tests/test_impact_gate.py:120:        "static": static_gate.STATIC[0],
    tests/test_round_gate.py:280:STATIC, SUITE = STEPS[2], STEPS[3]
    tests/test_round_gate.py:322:    assert _steps(steps) == [STATIC, HELPER, *VALIDATES]
    tests/test_round_gate.py:331:    assert _steps(steps) == [STATIC, HELPER]

### Call 49

Command:
    sed -n 14,28p tests/static_gate.py
Exit: 0
Output:
    import inspect

    STATIC: tuple[str, ...] = (
        "tests/test_skills.py::test_setup_s_skill_stays_under_its_budget",
        "tests/test_skills.py::test_tune_s_side_file_stays_short",
        "tests/test_skills.py::test_ship_s_skill_stays_under_its_budget",
        "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets",
        "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets",
        "tests/test_feature_map.py::test_agents_md_fits_100_columns",
        "tests/test_feature_map.py::test_agents_md_architecture_stays_a_map",
        "tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden",
    )


    def files() -> set[str]:

### Call 50

Command:
    uv run --group dev pytest -q --static 2>&1 | tail -2; uv run --group dev pytest -q tests/test_impact_gate.py tests/test_round_gate.py -n 4 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 786 deselected in 1.52s
    113 passed in 4.61s

### Call 51

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 818 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/818-retro-skill-says-only-what-misleads/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it ru

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 52

Command:
    ls .sdlc/work/818-retro-skill-says-only-what-misleads/build/ 2>/dev/null; git status --short
Exit: 0
Output:
    (eval):1: no matches found: .sdlc/work/818-retro-skill-says-only-what-misleads/build/
     M docs/REFERENCE.md
     M skills/retro/SKILL.md
     M tests/static_gate.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/

### Call 53

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 818 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    818-retro-skill-says-only-what-misleads: this code already passed an earlier check (2027-01-01T15:27:21Z), which the round's snapshot takes as its gate; nothing ran

