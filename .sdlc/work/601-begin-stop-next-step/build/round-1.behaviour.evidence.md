# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 65fb960e-292b-475f-9913-297dbbdc1034
Task: review

### Call 1

Command:
    cd .sdlc/work/601-begin-stop-next-step && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    # Decisions

    - [ ] D1 (builder round 1, default): Start the begin stop's next step with `the landing stopped at begin:`, not the Approach's `the train left it out at begin:`. Going ahead with this unless told otherwise.
      - OPTION: `the landing stopped at begin: <problem>` — the same words as its need under Needs you; begin's problem already starts `left out of the train:`, so the train still gets named
      - OPTION: `the train left it out at begin: <problem>` — the Approach's literal words; reads `the train left it out at begin: left out of the train: …`, saying it twice
      - WHY: the intent's open question recommends that the card and the need agree, and the Approach's prefix repeats the problem's own opening words
      - REASON: spec

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/601-begin-stop-next-step && git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || echo main)...HEAD --stat | tail; git diff main...HEAD -- scripts/board.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    git status --short | head; cat .sdlc/work/601-begin-stop-next-step/build/round-1.files; git diff HEAD -- scripts/board.py tests | head -150
Exit: 0
Output:
    +    out = {"step": "eject", "round": 1, "moves": 1, "limit": 3}
    +    _write(folder / factory.run_records.LAND_STEP,
    +           factory.land_step_text(out, "2000-01-01T00:00:00Z", "begin", []))  # fmt: skip
    +    assert _cards(repo)["030-draft-land"]["next"] == (
    +        "the landing stopped at begin: the train left it out: bring it up to date with "
    +        "/sdlc:ship 030 from its worktree, or sdlc.py resolve, then /sdlc-factory:land 030"
    +    ), "no problem recorded: begin's own way on"
    +    _write(folder / factory.run_records.LAND_STEP,
    +           factory.land_step_text(out, "2000-01-01T00:00:00Z", "begin", ["it broke"]))  # fmt: skip
    +    assert _cards(repo)["030-draft-land"]["next"] == (
    +        "the landing stopped at begin: it broke, then /sdlc-factory:land 030"
    +    ), "a problem that names no landing gets it"
    +    _write(folder / factory.run_records.LAND_STEP,
    +           factory.land_step_text(out, "2000-01-01T00:00:00Z", "gate", ["it broke"]))  # fmt: skip
    +    assert _cards(repo)["030-draft-land"]["next"].endswith(" by hand"), "another stop keeps it"
    +
    +
     @pytest.mark.portable
     def test_a_stopped_landing_is_in_needs_you(repo) -> None:
         """2026-11-18-17: a landing that stopped moves its card to Needs you, before its commit and

### Call 4

Command:
    uv run --group dev pytest tests/test_board.py -q -k "left_out_at_begin or stopped_landing" -p no:cacheprovider 2>&1 | tail -8; grep -n "needs_of" scripts/sdlc.py | head -3
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed, 727 deselected in 8.31s
    3464:    given to `column()` or `needs_of()`. Reads local refs, never the network."""
    5939:    record clears the approver's `gate` reasons while it is current (`needs_of()`)."""
    8847:def needs_of(rec: dict) -> list[str]:

### Call 5

Command:
    grep -n "BEGIN_AFTER" scripts/sdlc.py scripts/run_records.py | head; sed -n 8847,8900p scripts/sdlc.py | grep -n -B3 -A8 BEGIN
Exit: 0
Output:
    scripts/sdlc.py:8886:        if stop.get("after") == run_records.BEGIN_AFTER and stop.get("problems"):
    scripts/run_records.py:278:BEGIN_AFTER = "begin"
    37-        said = f"landing stopped at {stop.get('after') or 'a step'}"
    38-        # Begin's stop names no landing step to fix and rerun: its problem says why, and the way on,
    39-        # without a comma, which `status` joins needs with (583).
    40:        if stop.get("after") == run_records.BEGIN_AFTER and stop.get("problems"):
    41-            said += ": " + stop["problems"][0].replace(", ", "; ").replace(",", ";")
    42-        needs.append(said)
    43-    elif stage in ("test", "shipped") and rec.get("loop_idle"):
    44-        needs.append(f"landing loop not running: rerun /sdlc-factory:land {rec.get('id')}")
    45-    if stage in ("shipped", "dropped"):
    46-        return needs
    47-    pending = [f"decide {d['id']}" for d in rec.get("pending") or []]
    48-    if stage == "build":

