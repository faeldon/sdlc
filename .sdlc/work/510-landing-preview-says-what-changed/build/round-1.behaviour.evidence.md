# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c32e7859-5f9e-474e-a4d5-6932b2c064ce
Task: review

### Call 1

Command:
    cd .sdlc/work/510-landing-preview-says-what-changed && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null
Exit: 75
Output:
    510-landing-preview-says-what-changed: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/510-landing-preview-says-what-changed && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null
Exit: 0
Output:
    `show the details` and the text fallback never run `land-check` again. Step 0 and Step 1's rerun stay without the flag. The skill's existing `Bash(… factory.py land-check *)` rule covers the call. `test_skills.py`'s `PREVIEW_NAMES["sdlc-fac

    R10. The docs say what the code now does:
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The docs name the landing's shown record

    The factory README names the record, and AGENTS.md's WAIT invariant names `land-check`'s
    `preview` where it named its `shown` (510 R10): sentences only a deliberate revert would undo.

    ```sh
    grep -q "sdlc-factory-land-shown" plugins/factory/README.md && grep -q "land-check\`'s \`preview\`" AGENTS.md && ! grep -q "land-check\`'s \`shown\`), and as text" AGENTS.md
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed && sed -n 80,140p .sdlc/work/510-landing-preview-says-what-changed/spec.md; head -20 .sdlc/work/510-landing-preview-says-what-changed/build/round-1.gate.md; git status --short | head -20
Exit: 75
Output:
    510-landing-preview-says-what-changed: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 4

Command:
    uv run --group dev pytest tests/test_land.py -q -k "shown or asking or changed or preview" -n 2
Exit: 5
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 1.01s

### Call 5

Command:
    grep -rln "test_land_check_names_a_line_gained_between_two_questions\|land-shown" tests plugins | head; git status --short | head
Exit: 0
Output:
    ugrep: warning: tests: No such file or directory
    ugrep: warning: plugins: No such file or directory
     M ../../../AGENTS.md
     M ../../../plugins/factory/README.md
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/scripts/landing.py
     M ../../../plugins/factory/skills/land/SKILL.md
     M ../../../tests/test_autopilot.py
     M ../../../tests/test_land.py
     M ../../../tests/test_skills.py
    ?? ./

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed && uv run --group dev pytest tests/test_land.py -q -k "shown or asking or changed or preview" -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 8.49s

### Call 7

Command:
    grep -c "sdlc-factory-land-shown" plugins/factory/README.md; grep -n "land-check.*preview\|land-check.*shown" AGENTS.md | head; grep -n "^def test_.*\(without_asking\|only_a_question\|keeps_each\|names_a_line\|who_joined\|same_with_a_record\|leads_with\|refused_to_an_agent\|broken_shown\)" tests/test_land.py
Exit: 75
Output:
    510-landing-preview-says-what-changed: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 8

Command:
    grep -c "sdlc-factory-land-shown" plugins/factory/README.md; grep -n "land-check.*preview\|land-check.*shown" AGENTS.md | head; grep -n "^def test_.*\(without_asking\|only_a_question\|keeps_each\|names_a_line\|who_joined\|same_with_a_record\|leads_with\|refused_to_an_agent\|broken_shown\)" tests/test_land.py
Exit: 0
Output:
    2
    559:  `agent`'s `preview` and `land-check`'s `preview`), and as text, right after the preview's text,
    7475:def test_land_check_without_asking_writes_nothing(tmp_path, capsys) -> None:
    7494:def test_the_terms_are_the_same_with_a_record(tmp_path, capsys) -> None:
    7513:def test_a_broken_shown_record_is_a_warning_never_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    7545:def test_asking_records_only_a_question_asked(tmp_path, capsys) -> None:
    7567:def test_the_shown_record_keeps_each_change_until_it_is_gone(tmp_path, capsys) -> None:
    7595:def test_land_check_names_a_line_gained_between_two_questions(tmp_path, capsys) -> None:
    7618:def test_changed_names_who_joined_and_who_left(tmp_path, capsys) -> None:
    7643:def test_the_preview_leads_with_what_changed_and_names_its_file(tmp_path, capsys) -> None:
    7695:def test_asking_is_refused_to_an_agent_and_to_autopilot(tmp_path, capsys, monkeypatch) -> None:

