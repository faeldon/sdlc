# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0957773a-b8e4-4837-bccb-77db93e827ba
Task: land-review

### Call 1

Command:
    cat .sdlc/work/661-*/intent.md; ls .sdlc/work/661-*; git diff 508f115f4ebc1198dbf29e4cb9e574746be6f998...HEAD --stat; cat .sdlc/work/661-*/build/round-*.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 494.1s, ended 2026-12-28T09:51:14Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 48c8e2953e24e2b97fa71b707c59645662cde67a
    Changed: bcbc499164d184ef57fac12b2cdb9f6c7d95556d2532df13d6e004dfd7258d55
    Remote: round_remote
    Build: b13bce56e102c15e
    Exit: 0

### Call 2

Command:
    git diff 508f115f4ebc1198dbf29e4cb9e574746be6f998...HEAD -- scripts/ ; ls .sdlc/work/661-*/checks.md; export SDLC_CPUS=2; uv run --group dev pytest -q tests/test_next_up.py tests/test_board.py -k "taken or free or held or startable or seeds" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    @@ -13055,13 +13060,15 @@ def _next_themes(
         grouped = []
         for t in themes:
             name = None if t["theme"] == NO_THEME else t["theme"]
    -        rows = [i for i in items if i["id"] and i["theme"] == name]
    +        rows = [{**i} for i in items if i["id"] and i["theme"] == name]
             rows += [{"rule": "nit", "label": f"nit {n['cost'] or '?'}", "title": n["title"],
                       "id": n["id"], "kind": "nit", "theme": name,
                       "age_days": _age_days({"created": n["raised"]}, today),
                       "cost": n["cost"], "issues": [], "after": [],
                       "command": nits_command(n["theme"])}
                      for n in nits if (n["theme"] or None) == name]  # fmt: skip
    +        for r in rows:
    +            r["taken_by"] = taken.get(r["id"])
             # A theme taken as one change: its ideas and bugs, ranked, then its nits, as
             # `/sdlc-factory:build` takes a group. Entries with no theme share nothing, so they are
             # never offered together.
    (eval):1: no matches found: .sdlc/work/661-*/checks.md
    ..........................................                               [100%]
    42 passed, 767 deselected in 2.80s

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py status 2>&1 | head -5; python3 -I - <<'E'
    import importlib.util,sys
    from pathlib import Path
    def load(n,p):
        s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);sys.modules[n]=m;s.loader.exec_module(m);return m
    E
    sed -n 1,40p .sdlc/work/661-*/reviews/round-2/behaviour.md
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/661-register-shows-what-is-free/.sdlc/work — 2 open, 7 total   today: 2026-12-28
    ■ Factory: enabled

    ■ Planned: 0

    VERDICT: PASS

    The change kept last round is fixed. `seedsView()` in `scripts/board.html:1349` now shows "nothing free to start: All shows what holds each open seed" when the Not taken filter is empty but open seeds exist. It keeps "no open seeds" for an

    ## Notes
    - `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
    - The gate record `build/round-2.gate.md` is green (`Scope: round`). I didn't rerun the gate.
    - I found nothing else the rework could have broken. The REFERENCE.md edit is docs only.

    ## Evidence
    - **Code read:** the `seedsView` empty-state branch. A register with no open seeds still says "no open seeds". The Not taken pill counts rows with no `taken_by`, as the spec says.
    - **Test run:** I ran `tests/test_board.py` with `-k "not_taken or filter_picked or held"`, one worker, and got 31 passed.
    - **Tests that cover the fix:** `test_not_taken_says_nothing_is_free_when_every_seed_is_held` runs `seedsView` in node. It checks that a register whose only seed is held gives the "nothing free to start…" text, and an empty register gives "

