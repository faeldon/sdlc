# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e11e290f-d9f3-4d15-a7ea-80079333778a
Task: review

### Call 1

Command:
    cd .sdlc/work/514-tests-502-left && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
    Waited: 25.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    aab61523 Close 512-product-doc-horizon
    86dd32d8 A Horizon section in the product doc for long-term ideas
    eef812fe Close 511-checks-know-their-base

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/514-tests-502-left && git status --short | head; git diff --stat main -- . 2>/dev/null | tail -8; git diff main -- plugins/factory/scripts/factory.py scripts/board.html; grep -n "^## " .sdlc/work/514-tests-502-left/notes.md
Exit: 0
Output:
    +        text, spec, out, check, setup=setup, waits=waits or None, notes=out["notes"],
    +        sensitive=sensitive,
    +    )  # fmt: skip
         if out["fable"]:
             out["fable"]["preview"] = out["preview"]
         shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
    @@ -13433,10 +13436,9 @@ def cli_autopilot(root: Path, args) -> int:
         "land-check",
         "the batch to land, its signals, and whether clear",
         arg("ids", nargs="*"),
    -    arg("--asking", action="store_true", help="the question is being asked: record what it shows"),
     )
     def cli_land_check(root: Path, args) -> int:
    -    return landing.cmd_land_check(root, args.ids, args.asking)
    +    return landing.cmd_land_check(root, args.ids)


     @command(
    8:## Board page-text tests
    84:## Built

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_seed.py tests/test_factory_docs.py -k "docs_round or docs_reviewers_session or seeds_preview" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 3.77s

### Call 4

Command:
    git diff $(git merge-base HEAD main) --stat -- scripts/board.html; sed -n 1,84p .sdlc/work/514-tests-502-left/notes.md | cut -c1-260; grep -c "^| \`" .sdlc/work/514-tests-502-left/notes.md
Exit: 0
Output:
    | `test_the_strip_reads_cpu_and_memory_alike` | rewritten | Its text check that `mem ok` is gone is dropped: the exact headlines it asserts pin it. kept part: contract: the CSS `.m-mem.critical`. mutation: machineLine: the `m-mem critical`
    | `test_one_bar_fills_to_what_binds` | kept: contract | CSS: each theme colours both fills, each fill has its rule, and no `.cpu-bar` is left; its bars already run under node. |
    | `test_the_bar_and_the_meter_end_together` | kept: contract | The CSS sizes of `.m-gauge`, `.meter`, `.machine-bar` and `.meter .cell`; its gauge already runs under node. |
    | `test_the_bands_keep_their_place` | kept: contract | The static markup's order of the bands under the header, and the `.focus-panel` and `body.autopilot` CSS. |
    | `test_the_subtitle_names_no_base_branch` | kept: outside the harness | `render()`'s header subtitle. |
    | `test_a_strip_row_never_breaks_a_word` | kept: contract | The CSS `.rows .row` and `.rows .row .why`. |
    | `test_a_cards_state_is_its_stripe_alone` | kept: contract | The CSS `.card.<column>` stripes. |
    | `test_a_running_deploy_card_is_in_landing` | kept: outside the harness | `render()`'s split of running deploys into Landing and the rest into the band; its `deployCard()` part already runs under node. |
    | `test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on` | rewritten | Its check that `OWED_HINT`, `DEPLOY_WORDS`, `owed-hint` and `deploy-steps` are gone is dropped: its node runs assert that no hint or steps words are shown. mutati
    | `test_the_deploy_drawer_is_built_by_h` | kept: outside the harness | `openDeploy()`, `paintDeploy()`, `closeDrawer()`, the card's click handler and the poll's repaint; with them, the no-`innerHTML` rule for the deploy builders, AGENTS.md
    | `test_icons_are_built_never_parsed` | kept: contract | AGENTS.md, *The board*: one builder makes every SVG node, every icon has a label, and no sink is used. |
    | `test_no_card_shows_the_decision_pill` | rewritten | Its text check that `decisionWord` is gone is replaced by a run of `drawerHead()`. mutation: card: the mode badge's `factory ? "factory" : "by hand"` → `c.decision or it` → `assert badg
    | `test_the_new_colours_meet_contrast` | kept: contract | The CSS colours of the three theme blocks. |
    | `test_a_card_draws_its_action_row` | rewritten | Its `ICONS` names are now read through `_run_cards()`, never by regex. mutation: ICONS: the `wrench` line deleted → `assert all(shapes)` |
    | `test_machine_line_names_the_culprit` | rewritten | Its regex over `machineLine()`'s body is dropped: its node runs assert the class. kept part: contract: the CSS `.m-culprit` and `.m-culprit.stale`. mutation: machineLine: the culprit's `

    - [ ] 11 board page-text tests are kept: outside the harness, and 4 rewritten ones keep a part outside the harness (the table above). They read `render()`, `poll()`, `say()`, `columnOrder()`, `trapTab()`, `paint()`, `show()` and the drawer'

    ## Built
    58

### Call 5

Command:
    git diff $(git merge-base HEAD main) --stat | tail -8
Exit: 0
Output:
     plugins/factory/scripts/factory.py |  21 +-
     tests/test_board.py                | 578 +++++++++++++++++++++++--------------
     tests/test_factory_docs.py         |  45 +++
     tests/test_factory_seed.py         |  34 +++
     4 files changed, 447 insertions(+), 231 deletions(-)

## Run 2

Session: d8f099eb-4239-4d73-a60f-5d8f5c30bcc8
Task: mend
Replaced: cfa353f5ecfa18d5

### Call 1

Command:
    ls .sdlc/work/514-tests-502-left .sdlc/work/514-tests-502-left/build .sdlc/work/514-tests-502-left/reviews 2>&1; wc -c .sdlc/work/514-tests-502-left/*.md
Exit: 75
Output:
    514-tests-502-left: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    git diff $(git merge-base HEAD main) --stat
Exit: 75
Output:
    514-tests-502-left: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 3

Command:
    ls .sdlc/work/514-tests-502-left
Exit: 0
Output:
    build
    checks.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

### Call 4

Command:
    git merge-base HEAD main
Exit: 0
Output:
    aab61523a9867ee139726d9a36cf616879f76683

### Call 5

Command:
    git diff aab61523a9867ee139726d9a36cf616879f76683 --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py |  21 +-
     tests/test_board.py                | 578 +++++++++++++++++++++++--------------
     tests/test_factory_docs.py         |  45 +++
     tests/test_factory_seed.py         |  34 +++
     4 files changed, 447 insertions(+), 231 deletions(-)

### Call 6

Command:
    git diff aab61523a9867ee139726d9a36cf616879f76683 --stat -- scripts/board.html
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    ls .sdlc/work/514-tests-502-left/build; cat .sdlc/work/514-tests-502-left/build/round-1.gate.md | head -30
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 254.2
    Waited: 25.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 8

Command:
    uv run --group dev pytest tests/test_factory_seed.py tests/test_factory_docs.py -q -n 2 -k "docs_round or session_prompt"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 3.09s

### Call 9

Command:
    grep -n "Board page-text\|^- \[" .sdlc/work/514-tests-502-left/notes.md | cut -c1-300; grep -c '^| `' .sdlc/work/514-tests-502-left/notes.md
Exit: 0
Output:
    8:## Board page-text tests
    82:- [ ] 11 board page-text tests are kept: outside the harness, and 4 rewritten ones keep a part outside the harness (the table above). They read `render()`, `poll()`, `say()`, `columnOrder()`, `trapTab()`, `paint()`, `show()` and the draw
    58

### Call 10

Command:
    git diff aab61523a9867ee139726d9a36cf616879f76683 -- plugins/factory/scripts/factory.py
Exit: 0
Output:
         out["waits_on"] = waits
         out["warnings"] += warned
         if out["waits_on"]:
    -        run = run_digest(_run_fields(main, tier, folder, fable), check, _sensitive(main, base),
    +        run = run_digest(_run_fields(main, tier, folder, fable), check, sensitive,
                              _base_command(main, base, "round_check"))  # fmt: skip
             long, out["hold"] = holding.held_question(
                 long, out["waits_on"], f"NNN-{out['slug']}", seed=True,
    @@ -12495,8 +12497,9 @@ def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None
             eye += holding.held_lines(out["waits_on"], out["hold"])
         out.update(ask_fields(long, opening, eye, out["hold"]))
         out["preview"] = seed_preview(
    -        text, spec, out, check, setup=setup, waits=waits or None, notes=out["notes"]
    -    )
    +        text, spec, out, check, setup=setup, waits=waits or None, notes=out["notes"],
    +        sensitive=sensitive,
    +    )  # fmt: skip
         if out["fable"]:
             out["fable"]["preview"] = out["preview"]
         shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,

### Call 11

Command:
    uv run --group dev pytest tests/test_board.py -q -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ss.........ss..................................s.sssssssss..s........... [ 11%]
    .............s......................................ss.........ss.....s. [ 22%]
    ........ss...............ss......sssssssss..s................sssss.ss..s [ 33%]
    ......sss..s.....sss..s.....sss..s...sss..s..sss..s..ss..s..s........... [ 45%]
    ........................................................................ [ 56%]
    ........................................................................ [ 67%]
    .............s.......................................................... [ 78%]
    ........................................................................ [ 90%]
    ..............................................................           [100%]
    570 passed, 68 skipped in 53.70s

### Call 12

Command:
    node --version
Exit: 75
Output:
    514-tests-502-left: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 13

Command:
    node --version
Exit: 0
Output:
    v20.0.0

### Call 14

Command:
    uv run --group dev pytest tests/test_board.py -q -n 2 -rs
Exit: 75
Output:
    514-tests-502-left: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 15

Command:
    uv run --group dev pytest tests/test_board.py -q -n 2 -rs
Exit: 0
Output:
    SKIPPED [1] tests/test_board.py:1703: defaults to confirm and spec waits set different stages
    SKIPPED [1] tests/test_board.py:1703: defaults to confirm and upgraded set different stages
    SKIPPED [1] tests/test_board.py:1703: look pending and factory building set different stages
    SKIPPED [1] tests/test_board.py:1703: look pending and spec running set different stages
    SKIPPED [1] tests/test_board.py:1703: look pending and spec waits set different stages
    SKIPPED [1] tests/test_board.py:1703: look pending and upgraded set different stages
    SKIPPED [1] tests/test_board.py:1703: gate owed and factory building set different stages
    SKIPPED [1] tests/test_board.py:1703: gate owed and spec running set different stages
    SKIPPED [1] tests/test_board.py:1703: gate owed and spec waits set different stages
    SKIPPED [1] tests/test_board.py:1703: gate owed and upgraded set different stages
    SKIPPED [1] tests/test_board.py:1703: approver decided and factory building set different stages
    SKIPPED [1] tests/test_board.py:1703: approver decided and spec running set different stages
    SKIPPED [1] tests/test_board.py:1703: approver decided and spec waits set different stages
    SKIPPED [1] tests/test_board.py:1703: approver decided and upgraded set different stages
    SKIPPED [1] tests/test_board.py:1703: factory building and spec running set different stages
    SKIPPED [1] tests/test_board.py:1703: factory building and spec waits set different stages
    SKIPPED [1] tests/test_board.py:1703: factory building and upgraded set different stages
    SKIPPED [1] tests/test_board.py:1706: spec running and spec waits are two readings of one record
    SKIPPED [1] tests/test_board.py:1706: landing conflict and landing stopped are two readings of one record
    570 passed, 68 skipped in 55.99s

