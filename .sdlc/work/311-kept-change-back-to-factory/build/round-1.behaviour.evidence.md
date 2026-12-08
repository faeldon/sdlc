# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8723c073-f686-4471-ba07-0cad6a7b35f2
Task: review

### Call 1

Command:
    ls .sdlc/work/311-kept-change-back-to-factory .sdlc/work/311-kept-change-back-to-factory/build && git status --short && git log --oneline -5 && git merge-base HEAD main
Exit: 0
Output:
    .sdlc/work/311-kept-change-back-to-factory/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/311-kept-change-back-to-factory/
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    b7b6a5cc24af5b63a069587d893ac5983530b6ab

### Call 2

Command:
    git diff -- plugins tests/test_skills.py && cat .sdlc/work/311-kept-change-back-to-factory/decisions.md .sdlc/work/311-kept-change-back-to-factory/build/round-1.gate.md .sdlc/work/311-kept-change-back-to-factory/notes.md; ls .sdlc/work/311-kept-change-back-to-factory/runs
Exit: 0
Output:
      its landing commit keeps the first train's `Sdlc-Landed: by=auto`, and close refuses a fix under
      `by=auto` (181 R9, `test_a_fix_already_made_is_still_a_signal`). The rerun's train is the
      person's, so the fix is theirs, but nothing reads that over the stale trailer. Raised as D1;
      `test_a_kept_change_lands_through_a_fix_at_its_next_landing` begins its first train by person.
    - [ ] Such a landing's commit says `by=auto` though the person approved its rerun, so the
      retrospective counts it as auto-landed (the spec rules out touching `Sdlc-Landed:`).
    builder.sessions
    costs.jsonl
    held.md
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 3

Command:
    git diff -- tests/test_train.py tests/test_land.py tests/test_autopilot.py; grep -n "by=auto\|approved itself\|LANDING_FIXED" plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
    +        capsys, factory.landing.cmd_train, root, begin=["2"], by="person", fix=["2=R1"]
    +    )
    +    assert code == 0 and out["fixes"] == [{"change": two, "ask": "R1"}], out
    +    readings = drive_train(factory, root, capsys, fix=fix)
    +    last = readings[-1]
    +    assert last["next"] == "done" and last["landed"] == [two] and not last["ejected"], last
    +    steps = [(r["next"], r.get("change")) for r in readings]
    +    at = steps.index(("fix", two))
    +    assert ("gate", two) in steps[at:], steps
    +    reviews = [r["verdict"] for r in readings if r.get("next") == "review"]
    +    assert {v["round"] for v in reviews} == {kept_round + 1}, "a new round, never the ejected one"
    +    assert reviews[0]["fixed"] and set(reviews[0]["missing"]) == set(REVIEWED), reviews[0]
    +    close = next(c for c in _git(root, "log", "--format=%H %s", "main").splitlines()
    +                 if c.endswith(f"Close {two}"))  # fmt: skip
    +    landed = _git(root, "log", "-1", "--format=%B", close.split()[0] + "^")
    +    assert f"Fixed while landing (land-{kept_round + 1}): {offer}" in landed, landed
    +    assert _git(root, "show", f"{close.split()[0]}^:bb.txt") == "bb, and more"
    253:LANDING_FIXED = "a fix was made while landing"
    850:        add("fixed", LANDING_FIXED)
    2016:            why = f"landed by={by_}, and {LANDING_FIXED}: the gate is the person's"

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_land_shown_offers_the_kept_lines tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_land.py::test_a_landing_fix_is_said_in_the_commit tests/test_land.py::test_a_fix_already_made_is_still_a_signal tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder tests/test_skills.py::test_the_land_skill_passes_a_fixs_id_never_its_words tests/test_skills.py::test_land_runs_the_train_unattended
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 107.89s (0:01:47)

### Call 5

Command:
    S=$(mktemp -d) && echo "$S" && python3 - "$S" <<'EOF'
    import sys, re, pathlib
    src = pathlib.Path("tests/test_train.py").read_text()
    body = src[src.index("@needs_uv\ndef test_a_kept_change_lands_through_a_fix_at_its_next_landing"):]
    body = body.replace('_begin(root, capsys, "person")', '_begin(root, capsys, "auto")')
    body = body.replace('    last = readings[-1]\n', '    last = readings[-1]\n    print("PROBE LAST", {k: last.get(k) for k in ("next", "landed", "ejected", "why", "reason", "problems", "refusals", "change")})\n')
    head = "import sys\nfrom pathlib import Path\nfrom test_train import *\nfrom test_train import _three, _folder, _begin, _keeping, _run, _git\n\n"
    pathlib.Path(sys.argv[1], "test_probe_auto.py").write_text(head + body)
    EOF
    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c pyproject.toml "$S/test_probe_auto.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing" 2>&1 | tail -60
Exit: 0
Output:
                elif nxt == "fix":
                    assert fix is not None, out
                    if not out["asked"]:
                        code, done = _run(
                            capsys, factory.landing.cmd_land_fix, tree, num, out["ask"], False
                        )
                        assert code == 0, done
                    fix(tree)
                    code, done = _run(capsys, factory.landing.cmd_land_fix, tree, num, None, True)
                    assert code == 0, done
                elif nxt == "close":
                    code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
    >               assert code == 0, done
                           ^^^^^^^^^
    E               AssertionError: {'refusals': ["landed by=auto, and a fix was made while landing: the gate is the person's"]}

    tests/train_driver.py:208: AssertionError
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.dpdJgsOyko/test_probe_auto.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing
    1 failed in 45.75s

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --tb=line --rootdir <tmp>/tmp.dpdJgsOyko -c pyproject.toml <tmp>/tmp.dpdJgsOyko/test_probe_auto.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    F                                                                        [100%]
    =================================== FAILURES ===================================
    E   AssertionError: {'refusals': ["landed by=auto, and a fix was made while landing: the gate is the person's"]}
    <path-to-clone>/.claude/worktrees/311-kept-change-back-to-factory/tests/train_driver.py:208: AssertionError: {'refusals': ["landed by=auto, and a fix was made while landing: the gate is the person's"]}
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.dpdJgsOyko/test_probe_auto.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing
    1 failed in 44.19s

