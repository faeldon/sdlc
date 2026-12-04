# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b21fe81d-e050-4999-85b0-8e23844821bd
Task: review

### Call 1

Command:
    cd .sdlc/work/249-cited-part-of-a-command && ls . build; cat intent.md; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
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
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    fb4aa2a File 2026-12-04-24
    5741041 Drop 247-guard-factory-code-for-autopilot
    62e29f4 Record why 247-guard-factory-code-for-autopilot was dropped
     plugins/factory/README.md          |   7 ++-
     plugins/factory/scripts/factory.py | 110 ++++++++++++++++++++++++++++++++++++-
     tests/test_evidence_record.py      | 104 +++++++++++++++++++++++++++++++++++
     3 files changed, 219 insertions(+), 2 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/249-cited-part-of-a-command && git diff HEAD~0 --stat | tail -1; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py; ls .sdlc/work/ | head; 
Exit: 0
Output:
             shown = " ".join(command.split())
    +        part = _part_run(calls, key) if call is None else None
    +        if part is not None:
    +            call, known = part
    +            whole = " ".join(call["command"].split())
    +            if call["exit"] is None:
    +                problems.append(f"{where}: `{shown}`: its last run has no exit ({call['why']})")
    +            elif role in RUNS_THE_CHANGE:
    +                continue
    +            elif known is None:
    +                problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
    +                                "exit doesn't tell for it: run it on its own")  # fmt: skip
    +            elif known:
    +                problems.append(f"{where}: `{shown}`: its last run exited {known}")
    +            continue
             if call is None:
                 first = key.split()[0] if key else ""
                 alike = [k for k in dict.fromkeys(reversed(last)) if k.split()[:1] == [first]]
    249-cited-part-of-a-command
    inbox.md

### Call 3

Command:
    grep -n "RUNS_THE_CHANGE" plugins/factory/scripts/factory.py | head; sed -n 2170,2260p plugins/factory/scripts/factory.py
Exit: 0
Output:
        text = before + run
        _vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    NO_DECISION = (
        "decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the "
        "only answer it gives)"
    )


    def read_decision(folder: Path, exhausted: bool = False) -> tuple[str | None, str | None]:
        """The approver's decision, or what's wrong with it. After a run whose rounds ran out with
        changes still kept, or that stopped early (`early_stop()`), only an ESCALATE that asks the
        person to reconsider the approach will do."""
        path = folder / "decision.md"
        if not path.is_file():
            return None, None

### Call 4

Command:
    cat .sdlc/work/249-cited-part-of-a-command/build/round-1.md | head -40; git diff $(git merge-base HEAD main) --stat -- tests; uv run --group dev pytest tests/test_evidence_record.py -q 2>&1 | tail -5
Exit: 0
Output:
    **Runs:** the three behaviour tests failed before the fix with "the session never ran it", and the splitting test failed because `command_parts` didn't exist yet. After the fix, `tests/test_evidence_record.py` passes 25/25. `test_nothing_lo

    `notes.md`: nothing left.

    - DECISION: [default] A behaviour check's cited `pytest …` that ran only inside `pytest … | tail` counts as run, as the intent's draft answer says. Going ahead unless told otherwise.
      - OPTION: counts — matches how behaviour checks are judged today: their exits never stop a run, only commands that never ran or have no exit; a failure hidden by the pipe can't be seen
      - OPTION: refuse it like the builder's — stricter, but a behaviour check gets stopped for how it wrote down a command it did run, which is the bug being fixed
      - WHY: the intent's Outcome and its draft answer to the open question
    - DECISION: [default] Leave the builder, resolver and behaviour prompts unchanged: no new line asking them to cite the call exactly as they ran it. Going ahead unless told otherwise.
      - OPTION: unchanged — the prompts already say "exactly as you ran it" and "unpiped" (pinned by `test_the_evidence_prompts_ask_for_citations`); no extra cost on every run
      - OPTION: add a line — belt and braces, but every run pays for it
      - WHY: the prompts already ask for it; this change makes the script tolerant where they slip
    - DECISION: [default] A cited part matches with or without a `2>&1` the call had (`pytest -q t.py` cites `pytest -q t.py 2>&1 | tail`). Going ahead unless told otherwise.
      - OPTION: drop `2>&1` when matching — it only merges output, so it doesn't change which command ran; agents leave it out when they cite
     tests/test_evidence_record.py | 104 ++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 104 insertions(+)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........................                                                [100%]
    25 passed in 3.26s

### Call 5

Command:
    ls tests/fixtures | grep evidence-part; uv run --group dev pytest tests/test_evidence_record.py -q -k 248 2>&1 | tail -2
Exit: 0
Output:
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md
    .                                                                        [100%]
    1 passed, 24 deselected in 0.09s

## Run 2

Session: dc8cbaf4-f829-4fbf-8b6c-0d84c1b1f0ce
Task: mend

### Call 1

Command:
    cat .sdlc/work/249-cited-part-of-a-command/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/249-cited-part-of-a-command/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/249-cited-part-of-a-command/intent.md; ls .sdlc/work/249-cited-part-of-a-command
Exit: 0
Output:
    `evidence_problems()`, when a cited key matches no call, look for a call one of whose parts has
    that key. For roles outside `RUNS_THE_CHANGE` such a match counts as run. For the builder and the
    resolver it counts only where the call's exit speaks for that part (the last part of a pipeline, or
    the only part, or any part of an all-`&&` chain that exited 0); otherwise it is refused with a new
    message saying why ("ran only as part of `…`, whose exit doesn't tell for it: run it on its own").
    Tests for each shape, the quoted `|`, and the failed-pipeline case, with 248's round-2
    `behaviour.md` as the fixture to check against.

    ## Open questions

    - Should a behaviour check's or reviewer's cited `pytest …` inside `pytest … | tail` count, when
      its exit can't be known? The draft says yes, since only `RUNS_THE_CHANGE` roles are judged on
      exit today.
    - Should the builder's prompt also ask it to cite the call exactly as it ran? Belt and braces, but
      each prompt line costs every run.
    build
    decisions.md
    intent.md
    reviews
    runs

### Call 3

Command:
    git diff $(git merge-base HEAD main) --stat
Exit: 0
Output:
     plugins/factory/README.md          |   7 ++-
     plugins/factory/scripts/factory.py | 110 ++++++++++++++++++++++++++++++++++++-
     tests/test_evidence_record.py      | 104 +++++++++++++++++++++++++++++++++++
     3 files changed, 219 insertions(+), 2 deletions(-)

### Call 4

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py tests/test_evidence_record.py
Exit: 0
Output:
    +    assert _parted(tmp_path, "./check.sh", [tail]) == []
    +    assert "doesn't tell" in _parted(tmp_path, "make", [tail])[0]
    +    mixed = _call("a && ./check.sh; b", 0)
    +    assert "doesn't tell" in _parted(tmp_path, "./check.sh", [mixed])[0]
    +    exact = _call("./check.sh", 0)
    +    assert _parted(tmp_path, "./check.sh", [exact, _call("./check.sh | tail", 0)]) == [], (
    +        "a run of the whole command is judged first"
    +    )
    +
    +
    +def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:
    +    """249: the behaviour check that stopped 248, its citations parts of piped and chained calls,
    +    reports no evidence problem from its own record."""
    +    reply = (FIXTURES / "evidence-part-behaviour.md").read_text(encoding="utf-8")
    +    calls = factory.read_evidence_record(
    +        (FIXTURES / "evidence-part-behaviour.evidence.md").read_text(encoding="utf-8")
    +    )
    +    assert len(calls) > 3
    +    found = _judged(tmp_path, "reviews/round-2/behaviour.md", reply, calls, role="behaviour")
    +    assert found == [], found

### Call 5

Command:
    uv run --group dev pytest tests/test_evidence_record.py -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........................                                                [100%]
    25 passed in 10.38s

### Call 6

Command:
    uv run --group dev pytest tests/test_evidence_record.py -q -k 248
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 24 deselected in 0.12s

