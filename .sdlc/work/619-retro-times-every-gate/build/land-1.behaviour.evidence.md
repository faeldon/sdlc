# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d522d1e7-b8d7-455b-a305-de7798156428
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/619-retro-times-every-gate; ls .sdlc/work/619-retro-times-every-gate .sdlc/work/619-retro-times-every-gate/build; git diff dd0e17d8fbdbf25fa78749651c5b66dddd679f06...HEAD --stat; cat .sdlc/work/619-retro-times-every-gate/intent.md; cat .sdlc/work/619-retro-times-every-gate/checks.md
Exit: 1
Output:
    ## Open questions

    - Should `/sdlc:ship`'s gate run by hand be timed too? Nothing records it today, and timing it
      would mean ship runs `commands.check` through a script. Proposed: no, leave it to its own seed.
    - Should a bisect's attempts get their own figure, rather than only a count? Proposed: no; a
      bisect runs part of `check`, and its count already says how often it ran.

    ## Approach

    In `run_records.py`, `gate_kind()` names `patch` for `patch-<k>.gate.md` and `build` for
    `land-<n>.build.md`, and `pipeline_counts()` reads their attempts as it reads the others; readers
    that match on `kind` keep `round` and `land` exact. `sdlc.py accept`'s record writer adds
    `, <s>s` to each check's line (`- <name>: exit 0, passed, 0.7s`), and a reader in
    `run_records.py` parses it back, None for a line without. In `retro.py`, `_gate_spreads()` covers
    `patch` and `build` as it covers `round` (seconds, wait, `core_seconds`, `by_class`, the trend by
    `_gate_seconds()`), and a new `accepts` figure gives the per-check median, the `checks` step's
    median from `runs/land-times.jsonl`, and the slowest checks by name; `_pipeline_speed_text()`
    prints a line for each. REFERENCE.md's *Retrospectives* names the new figures.
    [31m[bat error][0m: '.sdlc/work/619-retro-times-every-gate/checks.md': No such file or directory (os error 2)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/619-retro-times-every-gate; cat .sdlc/work/619-retro-times-every-gate/build/round-1.gate.md; git diff dd0e17d8fbdbf25fa78749651c5b66dddd679f06...HEAD -- scripts plugins/factory/scripts docs | head -500
Exit: 0
Stages: 0 0
Output:
    +
    +# A check's line in `LAND_ACCEPT` (`factory.py`'s `_accept_attempt()`): its name, how it ended,
    +# and since 619 its seconds; the output under it is indented, so never one.
    +ACCEPT_CHECK_RE = re.compile(
    +    r"^- (.+): (?:exit \S+, (?:passed|failed)|timed out after \d+s)(?:, (\d+(?:\.\d+)?)s)?"
    +    r"(?:, left .*)?$"
    +)
    +
    +
    +def accept_check_times(text: str) -> list[dict]:
    +    """Each check line of `LAND_ACCEPT`'s `text`, every attempt's, oldest first, as `{"name",
    +    "seconds"}`: seconds None for a line written before they were kept (619), never 0."""
    +    found = []
    +    for m in map(ACCEPT_CHECK_RE.match, text.splitlines()):
    +        if m:
    +            found.append({"name": m.group(1), "seconds": float(m.group(2)) if m.group(2) else None})
    +    return found


     def gate_seconds(text: str) -> list[float]:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/619-retro-times-every-gate; sed -n 12618,12650p plugins/factory/scripts/factory.py; grep -n '"seconds"' scripts/sdlc.py | head; grep -n "_kind_attempts" -A22 scripts/retro.py | head -50; ls .sdlc/work/619-retro-times-every-gate/reviews/round-1; cat .sdlc/work/619-retro-times-every-gate/build/round-1.behaviour.evidence.md | head -60
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Output:
        Scope: round
        Worktree: c43a3e8b7ac0b489af9187e13b46d660c6dc071d
        Changed: eb50daf5fc57ca6a62544ea2cdd0ed4af30642ea1e0e975b470e251edfa67fc0
        Build: 7e9e30c5daf04abb
        Exit: 0
        Python: <home>/.local/share/mise/installs/python/latest/bin/python
        14:2197:def _accepts(window: list[dict]) -> dict:
        16:2246:    the acceptance checks' times (`accepts`, 619);
        18:2322:        "accepts": _accepts(window),
        23:2349:                "total": sum(c["accepts"] for c in lands),
        24:2350:                "changes": sum(1 for c in lands if c["accepts"]),
        25:2351:                "per_change": _share(sum(c["accepts"] for c in lands), n),
        27:2385:                "accepts": c["counts"]["accepts"],
        38:3619:        *_accepts_text(pipeline.get("accepts")),
        39:3648:def _accepts_text(accepts: dict | None) -> list[str]:
        40:3652:    if not accepts:
        41:3654:    untimed = accepts["untimed"]
        42:3659:        for r in accepts["slowest"]

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/619-retro-times-every-gate; sed -n 4665,4685p scripts/sdlc.py; uv run --group dev pytest -q -n 2 tests/test_retro.py tests/test_board.py tests/test_land.py -k "patch or accept or gate_kind or slow or build or 619" 2>&1 | tail -8
    cat > /tmp/e2e619.py <<'E'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("rr","scripts/run_records.py");m=importlib.util.module_from_spec(s);sys.modules["rr"]=m;s.loader.exec_module(m)
    print(m.gate_kind("patch-1.gate.md"),m.gate_kind("land-2.build.md"),m.gate_kind("land-2.gate.md"),m.gate_kind("round-1.gate.md"),m.gate_kind("gate.md"))
    t="- a: exit 0, passed, 0.7s\n    out\n- b: exit 1, failed\n- c: timed out after 30s, 30.1s\n- d: exit 0, passed, 2s, left x\n- problem: nope\n"
    print(m.accept_check_times(t))
    E
    uv run --script /dev/null 2>/dev/null; python3 -I /tmp/e2e619.py
Exit: 0
Output:
                    "passed": code == 0 and not left,
                    "timed_out": timed_out,
                    "timeout": limit,
                    "timeout_set": check["timeout_set"],
                    "seconds": seconds,
                    "left": left,
                    "output": "\n".join(output.splitlines()[-CHECK_OUTPUT_LINES:]),
                }
            )
        passed = not found["problems"] and all(r["passed"] for r in results)
        slow = not passed and not found["problems"] and all(
    bringing up nodes...
    bringing up nodes...

    ..............sss..........s...s.s.....sss..s.......sssssssss..s....s..s [ 42%]
    ssss.ss..s.............................................................. [ 85%]
    .........................                                                [100%]
    140 passed, 29 skipped in 25.31s
    patch build land round None
    [{'name': 'a', 'seconds': 0.7}, {'name': 'b', 'seconds': None}, {'name': 'c', 'seconds': 30.1}, {'name': 'd', 'seconds': 2.0}]

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/619-retro-times-every-gate; grep -rn "gate_kind(" scripts plugins --include=*.py | grep -v "def gate_kind"
Exit: 0
Output:
    scripts/board.py:1292:            if (kind := sdlc.run_records.gate_kind(gate)) in gates:
    scripts/run_records.py:23:both here and in a factory script for different things (`landing()`, `gate_kind()`,
    scripts/run_records.py:2714:    retrospective's `pipeline` (175): `gates`, each gate attempt (`gate_kind()`: a round's, a
    scripts/run_records.py:2739:        kind = gate_kind(parts[1]) if len(parts) == 2 else None
    scripts/run_records.py:3102:    `Seconds:` and `Waited:` summed over the round gate files (`gate_kind()`'s `round`) of the
    scripts/run_records.py:3131:        if gate_kind(name) != "round" or not number.isdigit() or int(number) > last:
    scripts/retro.py:1952:# The gate kinds the pipeline gives figures for: `run_records.gate_kind()`'s, a patch round's and
    plugins/factory/scripts/factory.py:6137:        elif run_records.gate_kind(str(row.get("record")).removeprefix("build/")) == "round":
    plugins/factory/scripts/landing.py:3902:    `Sdlc-Landed:` line given `gate=<kind>` (`gate_kind()`) in the same amend, written last, any
    plugins/factory/scripts/landing.py:3907:    kind = gate_kind(root, folder)

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/619-retro-times-every-gate; sed -n 2733,2758p scripts/run_records.py
Exit: 0
Output:
            kind = gate_kind(parts[1]) if len(parts) == 2 else None
            if kind is None:
                continue
            attempts = read_gate_attempts(show(path) or "")
            gates += [
                {"kind": kind, "seconds": a["seconds"], "waited": a["waited"], "verdict": a["verdict"],
                 "scope": a["scope"], "remote": a["remote"], "source": a["source"]}
                for a in attempts
            ]  # fmt: skip
            if kind == "round" and attempts:
                builds.append(any(a["verdict"] == "FAIL" for a in attempts))
        step_text = show(LAND_STEP.as_posix())
        land = read_land_step(step_text or "")
        ejections: dict[str, int] = {}
        for row in _json_rows(show(EJECTIONS.as_posix()) or ""):
            cause = str(row.get("cause") or "refusal")
            ejections[cause] = ejections.get(cause, 0) + 1
        train_text = (show(LAND_TRAIN.as_posix()) or "").splitlines()
        train = [
            (int(m.group(1)), m.group(2), m.group(3), m.group(4))

