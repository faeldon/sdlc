# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2c40c087-afd2-4d4a-af4a-abd793540df4
Task: land-review

### Call 1

Command:
    ls -R .sdlc/work/521-board-page-tests-under-node; git diff --stat dba2148438a1f85c847b6583ebb9fe1f4759fd7b...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |   24 +
     .../reviews/round-1/code.md                        |   27 +
     .../reviews/round-1/docs.md                        |   17 +
     .../runs/approver.sessions                         |    1 +
     .../runs/builder.sessions                          |    1 +
     .../runs/costs.jsonl                               |    5 +
     .../runs/land-step.md                              |    6 +
     .../runs/machine-use.jsonl                         |   62 +
     .../runs/machine-waits.jsonl                       |   40 +
     .../521-board-page-tests-under-node/runs/owed.md   |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    5 +
     .../521-board-page-tests-under-node/runs/step.md   |    6 +
     tests/test_board.py                                |  923 +++++++---
     tests/test_board_browser.py                        |   11 +-
     29 files changed, 3343 insertions(+), 256 deletions(-)
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/521-board-page-tests-under-node/.sdlc/work/521-board-page-tests-under-node; cat intent.md decisions.md decision.md build/land-1.gate.md reviews/round-1/behaviour.md findings.md; ls checks.md spec.md 2>/dev/null; head -20 build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 2ebe6a599247766b2047b034c113da1a61ad7895
    Changed: 66530f1e54976cd90d6900f4a16a5c6eebc58fa1a0a3e4dc8d0197c3e95d2392
    Build: b988ea5e7bc5511b
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 250.0
    Waited: 55.2
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea

### Call 3

Command:
    git diff dba2148438a1f85c847b6583ebb9fe1f4759fd7b...HEAD -- tests
Exit: 0
Output:
     @pytest.mark.portable
     def test_needs_you_and_stalled_lead_at_every_width() -> None:
    +    """099 (2026-11-17-24): no CSS `order` sets a look the DOM doesn't follow. The DOM's order is
    +    run under node in `test_the_attention_band_leads_the_flow_in_the_dom`."""
    +    css, _ = _page_parts()
    +    assert not re.search(r"(?<![\w-])order:", css), "the DOM is the order"
    +
    +
    +@needs_node
    +def test_the_attention_band_leads_the_flow_in_the_dom() -> None:
         """099 (2026-11-17-24), 450 R6, 455 R10: Needs you, then Stalled, lead the board in the DOM at
         every width, so Tab and a screen reader meet them first, as the eye does: one attention
         section, `col-needs-you`, headed by both counts and holding one gallery, the owed deploys, then
         Needs you's cards, then Stalled's, quiet when both are 0; no `col-stalled`, and both header
    -    links point to the band; no width is tested for the order, and no CSS `order` sets a look the
    -    DOM doesn't follow."""
    -    css, script = _page_parts()
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/521-board-page-tests-under-node && uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" -rxs --durations=8 tests/test_board.py -k "attention_band_leads or tab_cycles_the_open or render_key_holds or rebuild_puts_focus or live_regions_change or empty_column_says or markdown_file_is_rendered or hidden_raw_toggle or border_shows_only or count_opens_the_seeds or machine_lines_are_built or wont_reload or subtitle_names_no or running_deploy_card or deploy_drawer_is_built or closing_a_deploys or needs_you_and_stalled or keeps_tab_inside or aria_live_sits or only_a_markdown or skips_a_hidden or band_shows_only or seeds_view_and_seed_cards"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................x.                                               [100%]
    ============================= slowest 8 durations ==============================
    0.30s call     tests/test_board.py::test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is
    0.10s call     tests/test_board.py::test_a_board_that_wont_reload_says_so_on_the_page
    0.09s call     tests/test_board.py::test_a_running_deploy_card_is_in_landing[running-landing-deploy \xb7 deploying]
    0.09s call     tests/test_board.py::test_a_running_deploy_card_is_in_landing[crashed-needs-you-deploy \xb7 close stopped]
    0.09s call     tests/test_board.py::test_a_running_deploy_card_is_in_landing[stopped-needs-you-deploy \xb7 stopped]
    0.09s call     tests/test_board.py::test_a_running_deploy_card_is_in_landing[never-needs-you-deploy \xb7 stopped]
    0.07s call     tests/test_board.py::test_the_live_regions_change_only_when_their_words_do
    0.07s call     tests/test_board.py::test_a_rebuild_puts_focus_back
    =========================== short test summary info ============================
    XFAIL tests/test_board.py::test_the_deploy_drawer_is_built_by_h - paintDeploy() writes to #d-needs, which the page no longer has, and throws
    25 passed, 1 xfailed in 35.13s

### Call 5

Command:
    git diff --stat dba2148438a1f85c847b6583ebb9fe1f4759fd7b...HEAD -- scripts .github plugins; git grep -nE 'd-needs|d-yours' -- scripts/board.html
Exit: 0
Output:
    scripts/board.html:355:.d-yours { flex: 1 1 100%; font-size: 12px; overflow-wrap: anywhere; }
    scripts/board.html:356:.d-yours:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    scripts/board.html:357:.d-yours h4 { margin: 4px 0 2px; font-size: 12px; text-transform: uppercase; letter-spacing: .04em; color: var(--muted); }
    scripts/board.html:358:.d-yours ul { margin: 2px 0 4px; padding-left: 1.2em; }
    scripts/board.html:359:.d-yours li + li { margin-top: 2px; }
    scripts/board.html:360:.d-yours code { font-size: 12px; overflow-wrap: anywhere; }
    scripts/board.html:523:    <div class="d-yours" id="d-yours" tabindex="-1"></div>
    scripts/board.html:1888:  $("d-yours").replaceChildren(...[yours, table].filter(Boolean));
    scripts/board.html:1894:  if (at === "yours" && yours) $("d-yours").focus();
    scripts/board.html:1907:  $("d-yours").replaceChildren();
    scripts/board.html:1940:  $("d-needs").replaceChildren(d ? h("div", {}, d.said) : "");

