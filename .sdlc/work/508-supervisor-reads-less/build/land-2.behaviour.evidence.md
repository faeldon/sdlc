# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 201276f7-fae0-4d39-97fb-d7239553880d
Task: land-review

### Call 1

Command:
    cd .sdlc/work/508-supervisor-reads-less && ls && cat intent.md | head -80 && cat checks.md && git diff a7faaa9f8d328c32a7cf58153780924b4ed3e648...HEAD --stat
Exit: 0
Output:
     plugins/factory/skills/build/SKILL.md              |  724 +---
     plugins/factory/skills/build/answers.md            |   90 +
     plugins/factory/skills/build/hold.md               |   96 +
     plugins/factory/skills/build/park.md               |   52 +
     plugins/factory/skills/build/patch-round.md        |   79 +
     plugins/factory/skills/build/rerun.md              |  100 +
     plugins/factory/skills/build/seed.md               |  162 +
     plugins/factory/skills/build/words.md              |  140 +
     plugins/factory/skills/land/SKILL.md               |  120 +-
     plugins/factory/skills/land/cases.md               |   33 +
     plugins/factory/skills/land/resume.md              |   84 +
     scripts/retro.py                                   |   44 +-
     skills/retro/SKILL.md                              |    2 +-
     tests/test_factory_docs.py                         |   21 +-
     tests/test_factory_seed.py                         |   21 +-
     tests/test_holding.py                              |   11 +-
     tests/test_retro.py                                |   26 +
     tests/test_skills.py                               |   56 +-
     tests/test_supervisor.py                           |   47 +-
     68 files changed, 7220 insertions(+), 899 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook | head -20; echo EXIT $?
Exit: 0
Output:
    EXIT 0

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && wc -c plugins/factory/skills/build/*.md plugins/factory/skills/land/*.md; grep -n "factory_skills" scripts/retro.py | head
Exit: 0
Output:
        6070 plugins/factory/skills/build/answers.md
        6360 plugins/factory/skills/build/hold.md
        2388 plugins/factory/skills/build/park.md
        4907 plugins/factory/skills/build/patch-round.md
        5912 plugins/factory/skills/build/rerun.md
       11203 plugins/factory/skills/build/seed.md
       50565 plugins/factory/skills/build/SKILL.md
        8320 plugins/factory/skills/build/words.md
        2292 plugins/factory/skills/land/cases.md
        5063 plugins/factory/skills/land/resume.md
       32892 plugins/factory/skills/land/SKILL.md
      135972 total
    174:    same way in `factory_skills`, their script calls `factory.py`'s (508)."""
    201:        {"factory_skills": sized(sdlc.PLUGIN_DIR / FACTORY_DIR / "skills", "factory.py", {})}

### Call 4

Command:
    grep -n "def cmd_instruct_hook" -A40 plugins/factory/scripts/factory.py | head -70
Exit: 0
Output:
    7625-            out.append("Your open instructions, ranked first:" if lines else
    7626-                       "No open instructions.")  # fmt: skip
    7627-            for line in lines:
    7628-                rank = f" #{line['rank']}" if line["rank"] is not None else ""
    7629-                if line.get("name"):  # name-led, as `status` prints it (504)
    7630-                    out.append(f"- {line['id']}{rank}: {line['name']}")
    7631-                    out += [f"  {w}" for w in line["words"].splitlines()]
    7632-                else:
    7633-                    out.append(f"- {line['id']}{rank}: {line['words']}")
    7634-            out += [f"- problem: {p}" for p in problems]
    7635-    except Exception as e:  # noqa: BLE001 - a hook never fails the session it starts
    7636-        out.append(f"- problem: couldn't read the supervisor ledger: {e}")
    7637-    with suppress(OSError, ValueError):
    7638-        print("\n".join(out))
    7639-    return 0
    7640-
    7641-
    7642-@memo_call
    7643-def cmd_instruct_close(root: Path, ident: str) -> int:
    7644-    """`instruct --close S<n>` (434 R5): append a `close` row, `why: said`, for an open line;

### Call 5

Command:
    grep -n "^AGENT_SESSION_ENV" plugins/factory/scripts/factory.py; env | grep -i -E "SDLC|AGENT" | cut -d= -f1
Exit: 0
Output:
    5377:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    AI_AGENT
    CLAUDE_CODE_AGENT
    CLAUDE_CODE_CHILD_NOTES_DIR
    PWD
    SDLC_CPUS
    SDLC_MACHINE_HELD
    SDLC_FACTORY_AGENT_SESSION
    OLDPWD

### Call 6

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook | head -8; echo; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook | grep -n "open instructions"
Exit: 0
Output:
    After a context summary, the factory's <path-to-clone>/.claude/worktrees/508-supervisor-reads-less/plugins/factory/prompts/orienting.md again, whole:
    # Keeping the person oriented

    > This file covers one of the supervisor's duties, keeping the person oriented: knowing where the
    > work stands, picking what comes next, and telling the person both after every turn that did
    > work. Running the agents stays in the build and land skills, which name this file; nothing here
    > starts, stops or approves a step. The supervisor reads it at the session's first build or
    > landing, and after every context summary the factory's hook prints it whole, so no `Read` is

    220:(`instruct --hook`) prints this file whole, then the open instructions, so no `Read` of it is
    223:No open instructions.

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py retro --help 2>&1 | head -20; SDLC_FACTORY_AGENT_SESSION= uv run --quiet --script scripts/sdlc.py retro --json 2>/dev/null | python3 -c "
    import json,sys
    d=json.load(sys.stdin)
    def f(o,p=''):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='prose' or 'factory_skills' in k: print(p+k, json.dumps(v)[:1500])
                else: f(v,p+k+'.')
    f(d)"
Exit: 1
Output:
    usage: sdlc.py retro [-h] [--metrics] [--report] [--insights]

    options:
      -h, --help  show this help message and exit
      --metrics   each change's measured numbers too, from its Close commit's
                  trailers
      --report    the report retro-commit would write, as Markdown
      --insights  each synthesis question with its pillar's figures, as JSON; runs
                  no host command
    Traceback (most recent call last):
      File "<string>", line 3, in <module>
      File "/opt/homebrew/anaconda3/lib/python3.9/json/__init__.py", line 293, in load
        return loads(fp.read(),
      File "/opt/homebrew/anaconda3/lib/python3.9/json/__init__.py", line 346, in loads
        return _default_decoder.decode(s)
      File "/opt/homebrew/anaconda3/lib/python3.9/json/decoder.py", line 337, in decode
        obj, end = self.raw_decode(s, idx=_w(s, 0).end())
      File "/opt/homebrew/anaconda3/lib/python3.9/json/decoder.py", line 355, in raw_decode
        raise JSONDecodeError("Expecting value", s, err.value) from None
    json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py retro --report 2>&1 | grep -n -i -E "factory_skills|factory skills|branches" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    uv run --quiet --group dev pytest -q tests/test_retro.py -k "factory or prose" 2>&1 | tail -5
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 404 deselected in 37.89s

## Run 2

Session: 3558d386-e209-4d6f-b212-66170f16064d
Task: land-mend
Replaced: 5049db08b02e6e37

### Call 1

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook | head -20; echo EXIT $?
Exit: 0
Output:
    EXIT 0

### Call 2

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    env | grep -i -E "sdlc|agent" | cut -c1-80; grep -n "def cmd_instruct_hook" -A30 plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    7615-    path = PROMPTS_DIR / "orienting.md"
    7616-    try:
    7617-        out = [f"After a context summary, the factory's {path.as_posix()} again, whole:",
    7618-               path.read_text(encoding="utf-8")]  # fmt: skip
    7619-    except (OSError, UnicodeDecodeError) as e:
    7620-        out = [f"After a context summary, read {path.as_posix()} again.",
    7621-               f"- problem: couldn't read {path.as_posix()}: {e}"]  # fmt: skip
    7622-    try:
    7623-        if _slot_dir(root) is not None:
    7624-            lines, problems = open_instructions(root)
    7625-            out.append("Your open instructions, ranked first:" if lines else
    7626-                       "No open instructions.")  # fmt: skip
    7627-            for line in lines:
    7628-                rank = f" #{line['rank']}" if line["rank"] is not None else ""
    7629-                if line.get("name"):  # name-led, as `status` prints it (504)
    7630-                    out.append(f"- {line['id']}{rank}: {line['name']}")
    7631-                    out += [f"  {w}" for w in line["words"].splitlines()]
    7632-                else:
    7633-                    out.append(f"- {line['id']}{rank}: {line['words']}")
    7634-            out += [f"- problem: {p}" for p in problems]

### Call 4

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
Exit: 0
Output:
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

    No open instructions.

### Call 5

Command:
    uv run --quiet --group dev pytest -q tests/test_retro.py -k "factory or prose"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 404 deselected in 7.74s

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py retro --report
Exit: 75
Output:
    508-supervisor-reads-less: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py retro --report
Exit: 0
Output:
    ## Window

    From 2026-12-20 to 2026-12-21: 28 changes closed (tier 1: 14, tier 2: 14), 0 dropped. 28 of them were measured, and the timed views rest on those alone; 0 weren't.

    ## Scorecard

    Work mix: debt 13 (46%), fix 7 (25%), capability 7 (25%), process 1 (4%), of 28 classed changes; 0 not classed.

    Time to users: a median 0.5 days from landing to release, over 23 changes; 5 not yet released. 1 releases in the window.

    Follow-through on the retrospective of 2026-12-20: 13 of 15 done or dropped (87%), seeds 10 of 12, milestones 3 of 3 and intents 0 of 0.

    Outcomes moved: scored by the retrospective's product pass, in the direction doc, not here.

    | Pillar | Role | Figure | Unit | Value | n | Last retrospective | Trend | Note |
    |---|---|---|---|---|---|---|---|---|
    | Speed | headline | Median lead time, factory | minutes | 120 | 28 | 182 | down |  |
    | Speed | headline | Median lead time, by hand | minutes | — | 0 | — | unknown | no manual change in the window |
    ...
    </persisted-output>

### Call 8

Command:
    grep -n -i -E "factory_skills|factory skills|branches" <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-508-supervisor-reads-less/3558d386-e209-4d6f-b212-66170f16064d/tool-results/bf0sd21wb.txt | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py retro --help
Exit: 0
Output:
    usage: sdlc.py retro [-h] [--metrics] [--report] [--insights]

    options:
      -h, --help  show this help message and exit
      --metrics   each change's measured numbers too, from its Close commit's
                  trailers
      --report    the report retro-commit would write, as Markdown
      --insights  each synthesis question with its pillar's figures, as JSON; runs
                  no host command

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py retro > /tmp/508-retro.json; echo done
Exit: 0
Output:
    done

### Call 11

Command:
    python3 -I -c "
    import json
    d=json.load(open('/tmp/508-retro.json'))
    def f(o,p=''):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='prose' or 'factory_skills' in k: print(p+k, json.dumps(v)[:1500])
                else: f(v,p+k+'.')
    f(d)"
Exit: 0
Output:
    prose {"estimate": "est_tokens is bytes / 4", "skills": {"bug": {"lines": 267, "bytes": 15733, "est_tokens": 3933, "commands": 8, "script_calls": 8}, "close": {"lines": 221, "bytes": 16210, "est_tokens": 4052, "commands": 3, "script_calls":

### Call 12

Command:
    python3 -I -c "
    import json
    d=json.load(open('/tmp/508-retro.json'))
    def f(o):
        if isinstance(o,dict):
            for k,v in o.items():
                if 'factory' in k: print(k, json.dumps(v)[:2500])
                else: f(v)
    f(d)"
Exit: 0
Output:
    factory.py:check 216
    factory.py:config 1
    factory.py:decisions 3
    factory.py:defuse 1
    factory.py:fresh 11
    factory.py:gate 167
    factory.py:hold 19
    factory.py:land 1
    factory.py:land-check 2
    factory.py:land-verdicts 2
    factory.py:open-seed 45
    factory.py:precheck 10
    factory.py:ready 5
    factory.py:seed 34
    factory.py:snapshot 2
    factory.py:stage 27
    factory.py:start 102
    factory.py:tell 2
    factory.py:train 191
    factory.py:verdicts 26

### Call 13

Command:
    wc -c plugins/factory/skills/build/*.md plugins/factory/skills/land/*.md; git diff a7faaa9f8d328c32a7cf58153780924b4ed3e648...HEAD --stat | tail -25
Exit: 0
Output:
     plugins/factory/skills/build/SKILL.md              |  724 +---
     plugins/factory/skills/build/answers.md            |   90 +
     plugins/factory/skills/build/hold.md               |   96 +
     plugins/factory/skills/build/park.md               |   52 +
     plugins/factory/skills/build/patch-round.md        |   79 +
     plugins/factory/skills/build/rerun.md              |  100 +
     plugins/factory/skills/build/seed.md               |  162 +
     plugins/factory/skills/build/words.md              |  140 +
     plugins/factory/skills/land/SKILL.md               |  120 +-
     plugins/factory/skills/land/cases.md               |   33 +
     plugins/factory/skills/land/resume.md              |   84 +
     scripts/retro.py                                   |   44 +-
     skills/retro/SKILL.md                              |    2 +-
     tests/test_factory_docs.py                         |   21 +-
     tests/test_factory_seed.py                         |   21 +-
     tests/test_holding.py                              |   11 +-
     tests/test_retro.py                                |   26 +
     tests/test_skills.py                               |   56 +-
     tests/test_supervisor.py                           |   47 +-
     68 files changed, 7220 insertions(+), 899 deletions(-)

### Call 14

Command:
    grep -n -i -E "two thirds|half|ceiling|R8|R10" .sdlc/work/508-supervisor-reads-less/spec.md | head -20; grep -n "^## " .sdlc/work/508-supervisor-reads-less/checks.md
Exit: 0
Output:
    64:`tests/test_skills.py`, fails when build's `SKILL.md` grows past its ceiling in bytes or land's
    65:grows past its own. The plan sets each ceiling from the size the split leaves, rounded up to the
    77:R10. `retro`'s `prose` gains `factory_skills`, which has the same shape as `skills` (`lines`,
    178:  and land don't show in `prose` at all. R10 adds them, because the intent measures the change
    348:  order of picks, the part this change rewrites, is in the first half.
    353:  per the process doc's *Acceptance* makes it a `checks.md` section. The size ceiling is a suite
    362:- **Move land's *What the loop does* too, to reach about two thirds.** The supervisor reads it on
    382:  under its ceiling (expected 30 to 45 KB, from about 90 KB), and land's under its own (expected
    10:## The order of picks
    59:## orienting.md trimmed
    115:## Build's side files
    146:## Land's side files
    170:## Side files are read whole
    203:## The WAITs are unchanged
    247:## Frontmatter unchanged
    273:## Every command said once
    310:## No assertion lost
    343:## The skills say the hook prints it
    353:## No doc says the hook points
    363:## The rules for conversations

### Call 15

Command:
    sed -n 60,70p .sdlc/work/508-supervisor-reads-less/spec.md; sed -n 358,366p .sdlc/work/508-supervisor-reads-less/spec.md; sed -n 378,386p .sdlc/work/508-supervisor-reads-less/spec.md; sed -n 115,170p .sdlc/work/508-supervisor-reads-less/checks.md
Exit: 0
Output:
    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import sys
    from pathlib import Path

    folder = Path("plugins/factory/skills/land")
    names = sorted(p.name for p in folder.glob("*.md") if p.name != "SKILL.md")
    flat = " ".join((folder / "SKILL.md").read_text(encoding="utf-8").split())
    pointers = [
        "**When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before the question: it says how its cases run before the question, and again before the train begins.",
        "**When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.",
    ]
    problems = [] if names == ["cases.md", "resume.md"] else [f"side files: {names}"]
    problems += [f"no pointer: {p[:60]}" for p in pointers if p not in flat]
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```

    ## Side files are read whole

### Call 16

Command:
    grep -n "stay_under_their_budgets" -A32 tests/test_skills.py | head -60; git show a7faaa9f8d328c32a7cf58153780924b4ed3e648:plugins/factory/skills/build/SKILL.md | wc -c; git show a7faaa9f8d328c32a7cf58153780924b4ed3e648:plugins/factory/skills/land/SKILL.md | wc -c
Exit: 0
Output:
    1440-    step0 = text.split("## Step 0", 1)[1].split("## Step 1", 1)[0]
    1441-    assert "`untracked`" in step0 and "--add <path>" in step0, step0[-800:]
    1442-    step6 = text.split("## Step 6", 1)[1].split("## Step 7", 1)[0]
    1443-    assert "--add <path>" in step6 and "--leave <path>" in step6
    1444-    for said in ("stages everything else the checkout has uncommitted",
    1445-                 "stages every path the checkout has uncommitted"):  # fmt: skip
    1446-        assert said not in text, said
    1447-
    1448-
    1449-def test_the_rule_matcher_can_fail() -> None:
    1450-    rule = _rule_regex("Bash(git diff *)")
    1451-    assert rule.match("git diff") and rule.match("git diff --stat HEAD")
    1452-    assert not rule.match("git difftool") and not rule.match("git commit -m x")
    1453-
    1454-
    1455-def test_manifest_names_the_plugin_and_its_license() -> None:
    1456-    data = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    1457-    assert data["name"] == "sdlc", "the manifest name is what namespaces every skill"
       90474
       38696

### Call 17

Command:
    grep -n "FACTORY_BUDGETS" -B2 -A6 tests/test_skills.py | head -30; grep -n -i -E "45,000|31,000|50,565|budget" .sdlc/work/508-supervisor-reads-less/*.md | head -20; ls .sdlc/work/508-supervisor-reads-less/
Exit: 75
Output:
    508-supervisor-reads-less: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 18

Command:
    grep -n "FACTORY_BUDGETS" -A4 tests/test_skills.py | head -14; grep -rn -i -E "45,000|31,000|50,565" .sdlc/work/508-supervisor-reads-less --include=*.md | head -12
Exit: 0
Output:
    1425-def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1426-    """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
    --
    1430:    for name, ceiling in FACTORY_BUDGETS.items():
    1431-        size = BY_ID[name].stat().st_size
    1432-        assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    1433-
    1434-
    .sdlc/work/508-supervisor-reads-less/plan.md:84:  past R8's "never above 45,000" and "31,000". The ceilings are the sizes left, 50,565 and 32,892
    .sdlc/work/508-supervisor-reads-less/spec.md:66:next 500 bytes, never above 45,000 for build or 31,000 for land. The test's docstring records the
    .sdlc/work/508-supervisor-reads-less/decision.md:3:**Why:** The directed rules (R1 a–d, built as R18) are in `orienting.md` and match the person's words. All four reviewers passed, and the round-1 gate record is green. I ran nothing. The on
    .sdlc/work/508-supervisor-reads-less/decision.md:11:- ESCALATED: D1: The build exceeds R8's ceilings (51,000 and 33,000 against "never above 45,000 / 31,000"). Build comes out at 56% of its old size rather than under half. Only the person c
    .sdlc/work/508-supervisor-reads-less/decision.md:23:  - RISK: low: the guard is looser than the spec says, so regrowth between 45,000 and 51,000 bytes would go unflagged.
    .sdlc/work/508-supervisor-reads-less/decisions.md:5:- [x] D1 (builder round 1, default): Set R8's ceilings to the sizes the split left, 51,000 bytes for build and 33,000 for land, above the spec's "never above 45,000 / 31,000"? Going ahead
    .sdlc/work/508-supervisor-reads-less/decisions.md:21:  - RISK: low: the guard is looser than the spec says, so regrowth between 45,000 and 51,000 bytes would go unflagged.
    .sdlc/work/508-supervisor-reads-less/build/round-1.md:1:The split is built and the full gate passed, with one exception to the spec: neither `SKILL.md` gets under R8's size cap. The full run was 7,577 passed, 69 skipped, ruff clean, both pl
    .sdlc/work/508-supervisor-reads-less/build/round-1.md:40:- **R8:** I padded build's `SKILL.md` past its ceiling; the test failed with "51150 bytes, past its 51000". Removing the padding put it back at 50,565 bytes, green.
    .sdlc/work/508-supervisor-reads-less/build/round-1.md:57:- DECISION: [default: spec] Set R8's ceilings to the sizes the split left, 51,000 bytes for build and 33,000 for land, above the spec's "never above 45,000 / 31,000"? Going ahead with
    .sdlc/work/508-supervisor-reads-less/reviews/land-2/behaviour.md:9:- **Size of the files.** `SKILL.md` is 50,565 bytes for build and 32,892 for land. These sizes include the other files in each folder, so I did not compare them with the spe
    .sdlc/work/508-supervisor-reads-less/runs/spec-questions.md:20:  split rounded up to 500, at most 45,000 for build and 31,000 for land. `retro` reports it

