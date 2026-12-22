# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bac9e863-4928-4763-83b8-0ff2107c6d07
Task: patch

### Call 1

Command:
    wc -c plugins/factory/skills/land/SKILL.md; grep -n "33.000\|33_000\|CEILING\|ceiling" tests/test_skills.py; ls -d ../529* ; for f in ../529*/plugins/factory/skills/land/SKILL.md ../../../plugins/factory/skills/land/SKILL.md; do wc -c "$f"; diff plugins/factory/skills/land/SKILL.md "$f"; done; ls .sdlc/work/527-*/build
Exit: 1
Output:
       32916 plugins/factory/skills/land/SKILL.md
    1486:# 508 R8: each ceiling in bytes, the size the split left rounded up to the next 500.
    1487:FACTORY_BUDGETS = {"sdlc-factory:build": 51_000, "sdlc-factory:land": 33_000}
    1495:    for name, ceiling in FACTORY_BUDGETS.items():
    1497:        assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    (eval):1: no matches found: ../529*
    (eval):1: no matches found: ../529*/plugins/factory/skills/land/SKILL.md

### Call 2

Command:
    cat plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    <persisted-output>
    Output too large (32.1KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-527-land-through-a-pull-request/bac9e863-4928-4763-83b8-0ff2107c6d07/tool-results/bjy7ow5dh.txt

    Preview (first 2KB):
    ---
    name: land
    description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried or
    argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
    allowed-tools:
      - Read
      - AskUserQuestion
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    ...
    </persisted-output>

### Call 3

Command:
    diff plugins/factory/skills/land/SKILL.md ../../../plugins/factory/skills/land/SKILL.md; sed -n 24,190p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    ## Step 2 — WAIT for explicit approval

    Only when the batch isn't clear. Run `land-check` once more with `--asking`, recording what this
    question shows so the next leads with what changed:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…> --asking
    ```

    Ask from that run's output alone (`clear` true approves itself, as Step 1 says; a refusal stops).
    Ask its `question` literally, never worded your own: the short form, a line saying what the yes
    does, a `⚠ ` line per fact needing the person's eye (Step 1's signals, `not gated` and why, the
    cases' ceiling), an `Also, typed:` line, then the ask:

    > `Yes lands <n> changes in this order, <NNN-slug, NNN-slug>: each committed, stacked on <base>, gated once at the tip, and closed in order.`
    > `⚠ <NNN-slug>: <signal>; <signal>.`
    > `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`

    `no` is typed, or a dismissed dialog. `details`, the full terms the yes approves, opened or not,
    at their fullest (each clause only when some change has what it names):

### Call 4

Command:
    sed -n 191,420p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    item's `instructions` names a line, show its `id` and `words` with the released change before
    saying it may start. A `released_problem` is said
    as it is worded.

    ## Out of scope

    - A change built by hand: `/sdlc:ship` and `/sdlc:close`.
    - Running a check or a case from this skill's own rules, or by `sdlc.py` directly: only through
      `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
      checks the yes covered or both the list and the approver cleared.
    - Wording a disposition, a confirmation or `How to recover:` the approver didn't propose: a change
      that needs another goes to `/sdlc:ship`.
    - `--force`, a merge that isn't a fast-forward, a stash, or resolving a conflict any way but by
      the train's landing agent, reviewed again.
    - A step the train's reading didn't name, a step the loop is taking, or a second train or
      loop while one is under way.
    - Writing or editing a review, a verification or a decision an agent didn't return.

### Call 5

Command:
    cp plugins/factory/skills/land/SKILL.md /tmp/land527.before.md
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/land/SKILL.md"); s=p.read_text()
    for a,b in [
    ("a refusal there (no `sdlc` installed, or another version) is a stop: say it,\nand stop. `train` says","a refusal there (no `sdlc` installed, or another version) is a stop: say it.\n`train` says"),
    ("does it through a hold, never through the ledger itself. Whether","does it through a hold. Whether"),
    ("at this session's first landing; after a\ncontext summary the factory's hook prints it, so no `Read` is needed then.","at this session's first landing; the\nfactory's hook prints it after a context summary."),
    ("files each nit to file as a `[nit]` entry with its\n  `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the\n  same","files each nit to file as a `[nit]` entry with\n  the same lines (its `filed_nits`, ids from the same"),
    ("Then it sets the impact the person gave, where they gave one, else\n  the approver's,","Then it sets the impact the person gave, else the approver's,"),
    ("The ledger protects against an agent's Edit and Write tools, which work\n  in the change's worktree, not against a shell command that can reach the git common dir.","The ledger protects against an agent's Edit and Write tools, not\n  against a shell command that can reach the git common dir."),
    ("Say whether the WAIT approved itself or the person approved it,","Say whether the WAIT approved itself or the person did,"),
    ]:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    p.write_text(s)
    EOF
    diff /tmp/land527.before.md plugins/factory/skills/land/SKILL.md; wc -c /tmp/land527.before.md plugins/factory/skills/land/SKILL.md
    # stacked on 529: main's text with this change's own edits
    python3 - <<'EOF'
    import os
    g=lambda p: os.path.getsize(p)
    b,n=g("/tmp/land527.before.md"),g("plugins/factory/skills/land/SKILL.md")
    print("saved",b-n,"stacked",33088-(b-n))
    EOF
    grep -n "land_skill\|\"land\" / \"SKILL\|skills/land" -r tests | cut -c1-140 | head -20
Exit: 0
Output:
    < Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
    ---
    > Say whether the WAIT approved itself or the person did, how many times the tip was gated
       32916 /tmp/land527.before.md
       32724 plugins/factory/skills/land/SKILL.md
       65640 total
    saved 192 stacked 32896
    tests/test_holding.py:1329:def test_the_land_skill_reports_released_holds() -> None:
    tests/test_holding.py:1331:    skill = (PLUGIN / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    tests/test_skills.py:847:             ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"]  # fmt: skip
    tests/test_skills.py:1062:        (ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md").read_text().split()
    tests/test_skills.py:1074:    path = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"
    tests/test_skills.py:1490:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    tests/test_skills.py:2101:def test_the_land_skill_names_the_probe_clause() -> None:
    tests/test_skills.py:2122:def test_the_land_skill_asks_for_no_code() -> None:
    tests/test_skills.py:2732:        FACTORY / "skills" / "land" / "SKILL.md",
    tests/test_factory_loop.py:2073:    land = (plugin / "skills" / "land" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_land.py:1842:LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"
    tests/test_land.py:1845:def test_the_land_skill_passes_a_changed_impact_by_value() -> None:
    tests/test_land.py:3052:def test_the_land_skill_runs_accept_only_for_checks_not_passed() -> None:

### Call 6

Command:
    diff -u /tmp/land527.before.md plugins/factory/skills/land/SKILL.md > /tmp/land527.patch; patch -o /tmp/land527.stacked.md ../../../plugins/factory/skills/land/SKILL.md /tmp/land527.patch; wc -c ../../../plugins/factory/skills/land/SKILL.md /tmp/land527.stacked.md plugins/factory/skills/land/SKILL.md; rm -f /tmp/land527.before.md /tmp/land527.patch /tmp/land527.stacked.md /tmp/land527.stacked.md.rej
Exit: 0
Output:
    patching file /tmp/land527.stacked.md (read from ../../../plugins/factory/skills/land/SKILL.md)
    Hunk #2 succeeded at 269 (offset -1 lines).
    Hunk #3 succeeded at 316 (offset -1 lines).
       32978 ../../../plugins/factory/skills/land/SKILL.md
       32786 /tmp/land527.stacked.md
       32724 plugins/factory/skills/land/SKILL.md
       98488 total

### Call 7

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_nothing_local.py tests/test_holding.py::test_the_land_skill_reports_released_holds tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 62%]
    ........................................................................ [ 75%]
    ........................................................................ [ 87%]
    .......................................................................  [100%]
    575 passed in 15.43s

### Call 8

Command:
    test "$(wc -c < plugins/factory/skills/land/SKILL.md)" -le 32912
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    sed -n 2060,2085p tests/test_factory_loop.py; grep -rn "land.*SKILL\|SKILL.md" tests/*.py | grep -v "test_skills.py" | grep -i "glob\|land" | cut -c1-150 | head; ls .sdlc/work/527-*/build
Exit: 0
Output:
    tests/test_factory_loop.py:2073:    land = (plugin / "skills" / "land" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_holding.py:1313:    side = sorted(p for p in skill.parent.glob("*.md") if p.name != "SKILL.md")
    tests/test_holding.py:1331:    skill = (PLUGIN / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    tests/test_land.py:1842:LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"
    tests/test_land.py:3773:    assert L.recover_subjects("skills/{intent,spec,plan}/SKILL.md") == [
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 10

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py tests/test_factory_loop.py::test_the_person_line_is_documented tests/test_holding.py -k "docs or map or documented or skill"
Exit: 0
Output:
    ...............................................................          [100%]
    63 passed, 79 deselected in 5.72s

