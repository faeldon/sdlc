# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: afcfedb3-0a9a-484d-bfc0-4604653c594c
Task: train-resolve

### Call 1

Command:
    git show ce4618397e19f973e7e07a64996dd7d5b783543a:.sdlc/work/516-cards-say-whats-happening/spec.md; git show --stat ce4618397e19f973e7e07a64996dd7d5b783543a; git show --stat dc78378dd5fbb683b8c1f8652f0cccc76232ea99; grep -n '^<<<<<<<\|^=======\|^>>>>>>>\|^|||||||' tests/test_board.py
Exit: 0
Output:
    updated: 2026-12-21
    ---

    # 516 — The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    **The deploy handed to the person**

    R1. `[commands] land_deploy_handover` is a known core key whose default is `[]`. `sdlc.py config` shows `[]` when it's unset and keeps a list like `[77]`. A value that isn't a list of whole numbers from 2 to 125 (`0`, `1`, `126`, `255`, `"7

    R2. `closing._stopped()` takes the handover codes. On exit 0 it returns `done`, as today. On an exit the codes list it returns `state: waiting` with the same `exit`, `line` and `tail` a stopped deploy keeps. On any other exit it returns `st

    ...
    </persisted-output>

### Call 2

Command:
    git show dc78378dd5fbb683b8c1f8652f0cccc76232ea99:.sdlc/work/518-ready-wait-has-a-cause/spec.md; git show dc78378dd5fbb683b8c1f8652f0cccc76232ea99 -- tests/test_board.py
Exit: 0
Output:
    - **`away`, from the person's sessions.** Close reads transcripts only for events naming the change. It knows a factory agent's session only from this change's own `runs/*.sessions`, so other changes' `claude -p` sessions would look like th
    - **`held`, from `runs/held.md`.** A hold stands only while no builder has started (`holding.py`, `HOLDS`), so it is never in a ready window. It would always be 0.
    - **`behind`, another change's landing.** Every factory landing runs as a train, a train of one included (the land skill's `train --begin`), and `train` already claims any train under way.
    - **`told`, from the build skill's *Report it ready to land* or the supervisor's update.** That is a model's words, which the intent's constraints rule out. The handback is the factory's own act: it is what lists the change as ready, second
    - **A mark written when the person looks (`factory.py ready`, `status`, the board).** Each is read-only by contract, and the board writes nothing.
    - **The supervisor ledger's instruction lines naming the change.** The ledger records and reminds, and never acts. A line naming a change (`land A alone first`) isn't a wait on it.
    - **Autopilot run spans.** `AUTOPILOT_STATE` holds only the latest run, with no log, so there is no record to read across changes.
    - **Claiming the late causes before `gate` and `slot`.** That would move those two fields' seconds on the same records, which redefines them.
    - **A dependency with no `Close` commit counted as open, as `summarize()` does.** At close, that dependency was dropped or never existed. It would claim the whole window with nothing behind it.
    - **A new file for the mark.** One more kind of row in the file close already reads is a smaller surface for `sdlc` to read of the factory's, and the existing reader already passes over it.
    - **The subtraction: move `ready` to the handback, or drop `rest`.** Moving `ready` would redefine `idle` and `ready_wait` on every line from now on, against 117 recorded lines that couldn't be compared. `rest` is what keeps the parts summi

    ## Verification

    - `./check.sh`: ruff, the format check and pytest all green, and `claude plugin validate --strict` passes. The new tests above are in the pytest output, and `test_reference_names_every_wait_and_idle_cause` passes.
    - `uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_loop.py -n auto --dist worksteal`: all pass.
    - The `checks.md` section *The handback mark is documented* passes through `sdlc.py accept`.
    - The person's, after it lands:
      - The next factory change's `Close` commit (`git log -1 --format=%B` on the base branch) carries `wait_depends=` and `wait_handed=` between `wait_slot=` and `wait_rest=`, and its `wait_*` fields sum to `ready_wait=`.
      - The next retrospective's *Ready and waiting by cause* names "a change it depends on" and "handed back, no landing started", each with its own `(of n)`. Whether `handed` takes most of what was `rest` is read there, and it says whose wait

### Call 3

Command:
    git diff tests/test_board.py; git show ce4618397e19f973e7e07a64996dd7d5b783543a -- tests/test_board.py
Exit: 0
Output:
    +    assert "builds:" not in _text(plain)
    +
    +
    +@needs_node
    +def test_the_builds_line_names_ids_alone(repo) -> None:
    +    """516 R15: the card names what its patch round builds by id alone: none of the words the
    +    ledger gives D6 or the kept change appears on the card."""
    +    folder = _worktree(repo, "061-patch-ids", 2, "test", factory=True)
    +    _write(folder / "decisions.md", "# Decisions\n\n- [x] D6 (code round 1, default): Page the "
    +           "drafts list at fifty? → decided: a hundred and twenty\n")  # fmt: skip
    +    _patch_at(repo, folder, 1, report=True, gate=RED)
    +    card = _cards(repo)["061-patch-ids"]
    +    assert card["patching"]["label"] == "fixing", card["patching"]
    +    tree = _run_cards("card(input)", card)
    +    text = _text(tree)
    +    assert "P1 builds: D6, R1, land-1 code" in text, text
    +    [pill] = [n for n in _nodes(tree, "span") if n["attrs"].get("class") == "pill"]
    +    assert _text(pill) == "patching · fixing", "a collapsed card says it too"
    +    for words in ("Page the drafts", "hundred and twenty", "say it louder"):
    +        assert words not in text, words

### Call 4

Command:
    git log --oneline -8 HEAD -- tests/test_board.py; git log --oneline -S'def test_rounds_are_labelled_b_and_landings_l' HEAD -- tests/test_board.py; sed -n 3140,3200p tests/test_board.py
Exit: 0
Output:
        """133 round 1: a landing under way, before or after its commit, names the landing as its next
        step, never the hand-run close or ship; a stopped one names the way on, close by hand for a
        change already shipped, and no landing record leaves close as it was."""
        folder = _landing_at(repo, "review")
        card = _cards(repo)["030-draft-land"]
        assert card["next"] == (
            "the factory is landing it, at review: wait for it, or /sdlc-factory:land 030 if its "
            "session ended"
        )
        why = "its commit failed: the landing's output gives git's words; rerun it once fixed"
        out = {"step": "stop", "round": 1, "moves": 0, "limit": 3}
        _write(folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "", "ship", [why]))
        card = _cards(repo)["030-draft-land"]
        assert card["progress"]["after"] == "ship" and card["progress"]["problems"] == [why]
        assert card["next"] == (
            "the landing stopped at ship: fix what it names, then /sdlc-factory:land 030, or "
            "/sdlc:close 030 by hand"
        ), "a shipped change is closed by hand, never shipped again"
        (folder / factory.run_records.LAND_STEP).unlink()
        assert _cards(repo)["030-draft-land"]["next"] == "/sdlc:close 030"

### Call 5

Command:
    git show 446ad5cf --stat --format='%h %s%n%b' -- tests && git show 446ad5cf -- tests/test_board.py | grep -n -B5 -A40 'rounds_are_labelled\|def test_a_landings_notes_say' | head -150; grep -n 'patchRow\|roundRows\|`B\|`L\|\["B1"\|"L1"\|def test_no_round\|R\${' tests/test_board.py scripts/board.html
Exit: 0
Output:
    tests/test_board.py:6611:    got = _run_cards("[roundRows(input[0]), roundRows(input[1])]", [card_two, landing])
    tests/test_board.py:6632:        "roundRows(input)",
    tests/test_board.py:6640:    """455 R20: the drawer's rounds table: `B<n>` then `L<n>` down, the gate, each reviewer seen
    tests/test_board.py:6656:                    ["B1", "PASS", "CHANGES 2", "PASS", "kept 1 · dropped 1"],
    tests/test_board.py:6657:                    ["L1", "FAIL", "CHANGES 1", "–", "–"]], rows  # fmt: skip
    tests/test_board.py:7458:        "input.rows.map((r) => patchRow(r, `P${r.round}`, input.live))",
    tests/test_board.py:7469:    unmarked = _run_cards("patchRow(input, 'P4', null)", running)
    tests/test_board.py:7491:    got = _run_cards("roundRows(input)", c)
    tests/test_board.py:7493:    assert labels == ["B1", "P1", "P2", "L1"], labels
    tests/test_board.py:7500:    plain = _run_cards("roundRows(input)", {**c, "patching": None})
    scripts/board.html:813:// How far a factory run has got (455 R19): one row a round, `B<n>` then a landing's `L<n>`, each
    scripts/board.html:870:function patchRow(r, label, live) {
    scripts/board.html:899:function roundRows(c) {
    scripts/board.html:904:    pastRow(r, `B${r.round}`, i + 1 < all.length || now !== null));
    scripts/board.html:909:    rows.push(h("div", { class: "round-row" }, h("span", { class: "r", title: build.limit ? `of ${build.limit}` : null }, `B${now}`),
    scripts/board.html:914:  for (const r of c.patch_rounds || []) rows.push(patchRow(r, `P${r.round}`, c.patching));
    scripts/board.html:918:    rows.push(pastRow(r, `L${r.round}`, false, land && land.round === r.round ? live : null));
    scripts/board.html:963:// The drawer's rounds table (455 R20): rounds down, `B<n>` then `L<n>`, and across the gate,
    scripts/board.html:966:  const rows = [...(c.rounds || []).map((r) => [`B${r.round}`, r]), ...(c.land_rounds || []).map((r) => [`L${r.round}`, r])];
    scripts/board.html:1132:    factory ? roundRows(c) : null,

### Call 6

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........sss.........ss.................................ss...s.sssssssss. [ 20%]
    .s.........................s..........................................s. [ 30%]
    ..s.s.....sss..s.......sssssssss..s..ss.........ss.....s.........ss..... [ 40%]
    .........ss......sssssssss..s................sssss.ss..s......sss..s.... [ 51%]
    .sss..s....sss..s...sss..s..sss..s..ss..s..s............................ [ 61%]
    ........................................................................ [ 71%]
    ........................................................................ [ 81%]
    ........................................................................ [ 92%]
    .......................................................                  [100%]
    616 passed, 87 skipped in 107.84s (0:01:47)

### Call 7

Command:
    ! grep -nE '^(<<<<<<<|=======|>>>>>>>)|def test_rounds_are_labelled_b_and_landings_l' tests/test_board.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    uv run --group dev pytest -q -rs tests/test_board.py -k "patch or waiting_deploy or deploy_drawer or landings_notes or builds_line"; command -v node
Exit: 0
Output:
    SKIPPED [1] tests/test_board.py:1711: stage missing and patching put back set different stages
    SKIPPED [1] tests/test_board.py:1711: patching and patching put back set different stages
    SKIPPED [1] tests/test_board.py:1711: patching and closed set different stages
    SKIPPED [1] tests/test_board.py:1711: patching and decision pending set different stages
    SKIPPED [1] tests/test_board.py:1711: patching and factory building set different stages
    SKIPPED [1] tests/test_board.py:1711: patching and spec running set different stages
    SKIPPED [1] tests/test_board.py:1711: patching and spec waits set different stages
    SKIPPED [1] tests/test_board.py:1711: patching and upgraded set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and decision pending set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and escalation pending set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and defaults to confirm set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and look pending set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and gate owed set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and approver decided set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and factory building set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and spec running set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and spec waits set different stages
    SKIPPED [1] tests/test_board.py:1711: patching put back and upgraded set different stages
    49 passed, 19 skipped, 635 deselected in 4.68s
    <home>/.nvm/versions/node/v20.0.0/bin/node

### Call 9

Command:
    uv run --group dev ruff check tests/test_board.py && uv run --group dev ruff format --check tests/test_board.py && git log --oneline -S'def test_rounds_are_labelled_b_and_landings_l' HEAD -- tests/test_board.py && uv run --group dev pytest -q tests/test_board.py -k "test_a_patching_card_says_patching_now or test_a_patch_row_says_each_step or test_a_waiting_deploy_card_and_drawer_say_its_yours"
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    446ad5cf The tests 502 left: a seed's preview, the docs reviewer's prompt, and the board's page-text tests
    56040584 The board shows a landing as it really stands, in words a person can act on
    ...                                                                      [100%]
    3 passed, 700 deselected in 23.87s

