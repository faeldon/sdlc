# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cd3d94b4-33fc-4955-9104-63de22e33e83
Task: review

### Call 1

Command:
    cd .sdlc/work/583-left-out-at-begin-needs-you && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
    `refused`), not a conflict.
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 02894978b2bdcdd97a5279624c0a1d901a484610
    Changed: bef84db6a7a9044a771fb2a7006543b8380083ddc71cccbbcec914e56dd940d1
    Build: 4f5bb209e6eae982
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 494.4s, ended 2026-12-26T02:03:05Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/583-left-out-at-begin-needs-you && git log --oneline -3; git diff main...HEAD --stat | tail -12; git diff main...HEAD -- plugins scripts | head -300
Exit: 0
Output:
    492d2e56 File 2026-12-26-10, 2026-12-26-11
    f24b0679 Close 582-cite-only-unpiped-runs
    05f0cc95 The builder cites only commands whose last run was unpiped

### Call 3

Command:
    git status --short; git diff -- plugins scripts | head -400
Exit: 0
Output:
    +    (`refs`, `run_records.reading()`) is ticked (471); a Tier 2 at `plan` whose `spec.md` is
    +    written but whose stage never moved, its approval; and last, at `test` for either decision
    +    (456 R5): a stopped patch round (`patch`,
         `run_records.patch_reading()`), `patch round <k> stopped: <why>`, and, while no patch round
         runs, the answers the build doesn't follow (`unbuilt`), `build answers D<n>, …`. An open
         finding is never a need (479 R1): it asks nothing, and the landing lists it for the yes."""
    @@ -8879,7 +8880,12 @@ def needs_of(rec: dict) -> list[str]:
             # Ship has it: whose turn it is is ship's, but for the question it asks the person.
             return needs + (["answer ship's question"] if ship.get("step") == "asking" else [])
         if stage in ("test", "shipped") and (stop := rec.get("land_stop")):
    -        needs.append(f"landing stopped at {stop.get('after') or 'a step'}")
    +        said = f"landing stopped at {stop.get('after') or 'a step'}"
    +        # Begin's stop names no landing step to fix and rerun: its problem says why, and the way on,
    +        # without a comma, which `status` joins needs with (583).
    +        if stop.get("after") == run_records.BEGIN_AFTER and stop.get("problems"):
    +            said += ": " + stop["problems"][0].replace(", ", "; ").replace(",", ";")
    +        needs.append(said)
         elif stage in ("test", "shipped") and rec.get("loop_idle"):
             needs.append(f"landing loop not running: rerun /sdlc-factory:land {rec.get('id')}")
         if stage in ("shipped", "dropped"):

### Call 4

Command:
    grep -n "rebase and ship again" -r scripts plugins | head; git diff -- tests | grep '^+.*def test'; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_board.py tests/test_sdlc.py -k "left_out or begin or left" 2>&1 | tail -8
Exit: 0
Output:
    scripts/sdlc.py:15968:        mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"
    +def test_a_change_left_out_at_begin_needs_you(repo, monkeypatch, capsys, stage) -> None:
    +def test_a_change_left_out_at_begin_records_its_stop(tmp_path, capsys, monkeypatch) -> None:
    +def test_a_stop_at_begin_names_its_way_on() -> None:
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 4.63s

### Call 5

Command:
    sed -n 15950,15985p scripts/sdlc.py
Exit: 0
Output:
        mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
        if not mark and rec.get("behind") and not rec.get("needs"):
            mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"
        step = "/sdlc-factory:land" if rec.get("put_back") else "/sdlc:close"
        return f"    {rec['id']}  {rec['slug']:<28} → {step} {rec['id']}{mark}"


    def print_status(a: dict) -> None:
        print(f"{a['work']} — {len(a['open'])} open, {len(a['changes'])} total   today: {a['today']}")
        # What the status skill reads its side file for (524): said only when it is enabled, so a host
        # without the factory is told nothing of it.
        if a.get("factory"):
            print("■ Factory: enabled")

        states = _by_state(a)
        # A landed change's deploy its close still runs is on its way, under Landing; every other
        # open deploy is the person's, under Needs you (488 R9).
        running = [d for d in a.get("deploys") or [] if d.get("running")]
        # The `~` legend once, after the last section that showed one.
        tildes = [k for k, (recs, _) in states.items() if any(r["unfilled"] for r in recs)]

