# Evidence: build/patch-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8e3ff8d-e9c5-4492-aa0a-88dbcac94ac7
Task: patch

### Call 1

Command:
    wc -c plugins/factory/skills/land/SKILL.md; grep -rn "33000\|33_000\|33,000\|SKILL_BYTES\|st_size\|len(.*encode" tests/test_skills.py | head
Exit: 0
Output:
       33962 plugins/factory/skills/land/SKILL.md
    tests/test_skills.py:1422:FACTORY_BUDGETS = {"sdlc-factory:build": 51_000, "sdlc-factory:land": 33_000}
    tests/test_skills.py:1431:        size = BY_ID[name].stat().st_size

### Call 2

Command:
    sed -n 1405,1440p tests/test_skills.py; sed -n 180,232p plugins/factory/skills/land/SKILL.md; sed -n 92,112p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    lines its commit will carry) and `nits` (each agent nit `carry` recorded to file, at most five a
    change, with its `title`, `text`, `theme`, `paths`, `cost`, `value`, `pass`, `role`, `round` and
    `shown` line), each empty when it has none, and `probe`, its host probe's signal, there only
    when it has one; `excluded`, the changes only
    `/sdlc:ship` can land, and why (an irreversible path with no `- RECOVER:` line in `decision.md`,
    or a bug proposed on a severity that isn't the process doc's, with no paths, or on an item that
    isn't `pre-existing:`); `over_limit`, those past `batch`; `question`, the batch's question in its
    short form, worded by the script, `details`, the full terms its yes approves, and `typed`, the
    answers the dialog leaves out; `shown`, what that question calls `as shown`, rendered by the script for the dialog
    (each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's
    `- SHOWN:` notes, information it gives the person to see, which the yes records as seen and the
    commit carries under `Shown at landing:`, `Findings to read`, its `findings` part: each finding
    an agent raised (`- FINDING:`) still open in its ledger, by `id`, who raised it (`by`) and its
    `text`, which the yes records as seen (`→ decided: seen at landing`) and the commit carries under
    `Findings seen:`, and `Looks filed:`, each look the person answered `file
    as seed: …` or `file as bug: …` in `/sdlc-factory:decide`, with the entry it is held as);
    `changed`, what differs from each change's last landing question, item by item under its part's
    head (`+` added, `−` gone, a change new to the batch, one that left it), null on a first showing;
    `preview`, the dialog's text, `changed` then `shown`, cut past 40 lines (`--asking`, run only in

### Call 3

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "factory_build_and_land_skills_stay_under" 2>&1 | grep -E "^E |passed|failed" | head -3; ls plugins/factory/skills/land/; grep -n 'sdlc-factory:land\|land\.content\|land_text\|_skill_text(BY_ID\["sdlc-factory:land' tests/*.py | cut -c1-120 | head -40
Exit: 0
Output:
    tests/test_board.py:3118:        "the landing stopped at close: fix what it names, then /sdlc-factory:land 030, or "
    tests/test_board.py:3126:    assert card["next"].endswith("/sdlc-factory:land 031, or /sdlc:ship 031 by hand")
    tests/test_board.py:3308:        "/sdlc-factory:decide 041 for D1, then /sdlc:ship, or /sdlc-factory:land with the other
    tests/test_board.py:3578:        "waiting to stack on 030: wait for it, or /sdlc-factory:land 031 if its session ended"
    tests/test_board.py:3767:    its branch's tip, and no `Close` commit for it on the base) names `/sdlc-factory:land NNN`
    tests/test_board.py:3777:    assert f"033  {'draft-back':<28} → /sdlc-factory:land 033\n" in out, out
    tests/test_board.py:3780:    assert cards["033-draft-back"]["next"] == "/sdlc-factory:land 033"
    tests/test_board.py:6167:    `sdlc.py deployed <NNN>` to copy and `/sdlc-factory:land` while a train holds it; a crashed
    tests/test_board.py:6180:    assert _copies(trained) == ["sdlc.py deployed 291", "/sdlc-factory:land"]
    tests/test_board.py:6673:    assert card["next"] == "/sdlc-factory:build 052 builds them, then /sdlc-factory:land"
    tests/test_board.py:6677:    assert card["next"] == "/sdlc-factory:build 052 builds them, then /sdlc-factory:land", card
    tests/test_deploy.py:633:    none) and its own last line; `/sdlc-factory:land` after `deployed` while a train holds it.
    tests/test_deploy.py:641:        assert trained == said + ", then /sdlc-factory:land"
    tests/test_feature_map.py:446:    for skill in ('fbuild["/sdlc-factory:build', 'land["/sdlc-factory:land'):
    tests/test_land.py:6624:        assert "yes, with a change" not in text and "/sdlc-factory:land" not in text, (why, text
    tests/test_metrics.py:562:@pytest.mark.parametrize("skill", ["sdlc-factory:build", "sdlc-factory:land"])
    tests/test_metrics.py:1035:# A factory change landed by `/sdlc-factory:land`: no ship or close skill of its own.
    tests/test_metrics.py:1039:    stage(7, "test"), skill(8, "sdlc-factory:land"),
    tests/test_metrics.py:1136:    """The supervisor's `/sdlc-factory:land 012 013` opens each change's span, so a dialog na
    tests/test_metrics.py:1140:        cmd(0, "sdlc-factory:land", "12 13", "main"),

### Call 4

Command:
    grep -rn "step2\|Step 2" tests/*.py | grep -i "land\|in step2\|in wait" | cut -c1-200 | head -40
Exit: 0
Output:
    tests/test_skills.py:1001:    assert "its agents' nits filed as shown" in land.split("## Step 2")[1].split("## Step 3")[0]
    tests/test_skills.py:1303:        assert question in step2, f"the profile round asks {question}"
    tests/test_skills.py:1304:    assert 'target = "none"' in step2, "a local repo mirrors nothing"
    tests/test_skills.py:1307:    assert "`config` item is `missing`" in step2
    tests/test_skills.py:1795:    wait = " ".join(w for w in step2.split() if w != ">")  # the quoted question, unwrapped
    tests/test_skills.py:2033:    step1 = " ".join(land.split("## Step 1")[1].split("## Step 2")[0].split())
    tests/test_skills.py:2042:    """365 R9: the land skill lists the host's probe among Step 1's signals, and Step 2's fullest
    tests/test_skills.py:2045:    step1 = " ".join(land.split("## Step 1")[1].split("## Step 2")[0].split())
    tests/test_skills.py:2047:    step2 = land.split("## Step 2")[1].split("## Step 3")[0]
    tests/test_skills.py:2048:    wait = " ".join(w for w in step2.split() if w != ">")
    tests/test_skills.py:2072:    assert "`yes, with a change` approves the batch too, with another impact" in step2, step2
    tests/test_skills.py:2073:    assert "it never asks for code" in step2, step2
    tests/test_skills.py:2150:    assert "a `patch` round" in step2

### Call 5

Command:
    sed -n 1785,1810p tests/test_skills.py; sed -n 2140,2155p tests/test_skills.py; grep -rn "land-check.*details\|show the details\|typed" tests/test_skills.py | cut -c1-160 | head -15
Exit: 0
Output:
        said = (
            "`- [x] R<n> (person, patch): <their words, as they gave them>`",
            "factory.py patch <NNN> --words <R1>", "factory.py patch-verdicts <NNN>",
            "patch-verdicts <NNN> --record", "gate <NNN> --patch", "--task patch`",
            "--task patch-fix", "--task patch-review --role <role>",
            "--task patch-mend --role <role>", "(yes / yes, <words> / show the details / no)",
            "(yes, <words> / show the details / no)", "Autopilot never opens or steps a patch round",
        )  # fmt: skip
        assert [s for s in said if s not in patch] == [], patch
        step2 = build.content.split("## Step 2")[1].split("\n## ")[0]
        assert "a `patch` round" in step2


    def test_land_reports_an_ungated_landing() -> None:
        """217 R8: Step 3 names the loop's `ungated` key, and Step 4 reports it, in the script's
        words, beside how many times the tip was gated."""
    tests/test_skills.py:274:# The factory skills' quotes of a question's details (499 R8): the full terms `show the details`
    tests/test_skills.py:303:    assert "Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves" in flat, name
    tests/test_skills.py:2145:        "--task patch-mend --role <role>", "(yes / yes, <words> / show the details / no)",
    tests/test_skills.py:2146:        "(yes, <words> / show the details / no)", "Autopilot never opens or steps a patch round",

### Call 6

Command:
    sed -n 270,300p tests/test_skills.py; grep -n "def test_.*details\|show the details" tests/test_skills.py tests/test_*.py | cut -c1-150 | head
Exit: 0
Output:
    @pytest.mark.parametrize("name", sorted(GATED))
    def test_every_wait_asks_in_a_dialog(name: str) -> None:
        """The gate is the plugin's main moment, and a line of text at the end of a draft is its least
        prominent; on a phone its answers aren't even offered. Each WAIT asks in a dialog, approves
        only on an explicit yes, and falls back to the text where no dialog can be shown. Its yes
        options carry what the yes writes as their `preview`, so a draft that never reached the screen
        is never approved unseen (210): past 40 lines, the preview keeps its approving part and names
        where the rest is, and the text fallback asks right after what the preview holds."""
        wait = _wait_section(name)
    tests/test_skills.py:274:# The factory skills' quotes of a question's details (499 R8): the full terms `show the details`
    tests/test_skills.py:2145:        "--task patch-mend --role <role>", "(yes / yes, <words> / show the details / no)",
    tests/test_skills.py:2146:        "(yes, <words> / show the details / no)", "Autopilot never opens or steps a patch round",
    tests/test_factory_depth.py:590:        "(yes / show the details / change the reviewers or rounds / no)"
    tests/test_factory_depth.py:600:OFFERED = "(yes / yes, on Fable / show the details / change the reviewers or rounds)"
    tests/test_factory_depth.py:601:RECOMMENDED = "(yes, on Fable / yes / show the details / change the reviewers or rounds)"
    tests/test_factory_seed.py:1649:        "(yes, draft the spec once 009 land / show the details / draft the spec now / edit the "
    tests/test_holding.py:257:        "show the details",
    tests/test_holding.py:275:        "show the details",
    tests/test_metrics.py:563:def test_show_the_details_is_never_the_approval(tmp_path, skill) -> None:

### Call 7

Command:
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33270 plugins/factory/skills/land/SKILL.md

### Call 8

Command:
    awk '/^## Step 2/,/^## Step 3/' plugins/factory/skills/land/SKILL.md | grep -v '^> '
Exit: 0
Output:
    Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each
    answer in them an option in that order, labelled as written, `header` the skill's name, and
    `land-check --asking`'s `preview` (`shown`, led by what changed since the last question, cut by
    the script), as printed, as the `preview` of each yes option, so what the yes approves is in the
    dialog itself. A preview past 40 lines keeps its approving part and ends
    "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a
    chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
    refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
    right after what the preview holds, and stop.

    **Do nothing until the person says yes.** Approval is for this batch only. `leave one out` is
    the person naming which: run Step 0 again with the rest, and ask again. To change a proposed
    disposition, leave that change out and ship it with `/sdlc:ship`. `yes, with a change` approves
    the batch too, with another impact for one or more changes than its approver's; it never asks for
    code. A change that needs code changed goes back to `/sdlc-factory:build <NNN>`, whose patch round
    builds it on the same branch, and lands after. Take each change and its impact (`major`,
    `minor`, `patch` or `none`) from what they typed, asking as plain text when either is unclear:
    no second approval, and nothing is written until Step 3. Then Step 3, with `--by person`.

    ## Step 3 — The train, unattended

### Call 9

Command:
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33130 plugins/factory/skills/land/SKILL.md

### Call 10

Command:
    wc -c plugins/factory/skills/land/SKILL.md && awk '/^## Step 2/,/^## Step 3/' plugins/factory/skills/land/SKILL.md | grep -v '^> ' | awk 'length($0) > 100 {print length($0)": "$0}'
Exit: 0
Output:
       33090 plugins/factory/skills/land/SKILL.md

### Call 11

Command:
    wc -c plugins/factory/skills/land/SKILL.md && awk '/^## Step 2/,/^## Step 3/' plugins/factory/skills/land/SKILL.md | grep -v '^> ' | awk 'length($0) > 100 {print length($0)": "$0}'
Exit: 0
Output:
       33033 plugins/factory/skills/land/SKILL.md

### Call 12

Command:
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33011 plugins/factory/skills/land/SKILL.md

### Call 13

Command:
    wc -c plugins/factory/skills/land/SKILL.md && awk '/^## Step 2/,/^## Step 3/' plugins/factory/skills/land/SKILL.md | grep -v '^> ' | awk 'length($0) > 100 {print length($0)": "$0}'
Exit: 0
Output:
       32985 plugins/factory/skills/land/SKILL.md
    102: ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet.

### Call 14

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 62%]
    ........................................................................ [ 75%]
    ........................................................................ [ 87%]
    ........................................................................ [100%]
    576 passed in 3.06s

### Call 15

Command:
    uv run --group dev pytest -q -n 1 tests/test_metrics.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 25%]
    ........................................................................ [ 50%]
    ........................................................................ [ 75%]
    .......................................................................  [100%]
    287 passed in 4.61s

