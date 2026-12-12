# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f5d93b85-185e-4c1c-af31-a328da362329
Task: review

### Call 1

Command:
    ls .sdlc/work/345-surface-supervised-calls .sdlc/work/345-surface-supervised-calls/build .sdlc/work/345-surface-supervised-calls/reviews/* && git log --oneline | head -8 && git status --short
Exit: 0
Output:
    round-2.md

    .sdlc/work/345-surface-supervised-calls/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    verified.md
    b4d62d2a Close 344-rework-spend-by-cause
    dea56d19 A factory change's rework spend is split by what sent the build back
    df058679 Close 343-idle-and-rest-causes
    f456e88c A factory change's idle time and ready wait are split by named cause
    a84193ed Close 342-cost-by-plugin-version
    719810f9 The retrospective shows each tier's cost per change by plugin version
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
     M docs/REFERENCE.md
     M scripts/retro.py
     M tests/test_surface.py
    ?? .sdlc/work/345-surface-supervised-calls/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/345-surface-supervised-calls/.sdlc/work/345-surface-supervised-calls && cat intent.md spec.md decisions.md
Exit: 0
Output:
    uv run --group dev pytest tests/test_surface.py -q     # R1–R9: every test passes, the new ones included
    ./check.sh                                             # R10: ruff, format, the full pytest run, plugin validate; exits 0
    ```

    A healthy run shows `test_surface.py` all passed. `check.sh` ends with no failures and `claude plugin validate --strict` reports the plugin valid.

    For the person, on this repo's real history: `uv run --quiet --script scripts/sdlc.py retro` (read-only JSON). Read `surface.retire.items`:
    - `sdlc.py:groups` and `factory.py:write-spec` are absent.
    - `sdlc.py:mark-spec` is absent unless `/sdlc:spec` ran, recorded, in each counted window.
    - `sdlc.py:lookup` is absent unless `/sdlc:spec` or a by-hand `/sdlc:intent` ran recorded in three measured windows.
    - `sdlc:spec`, `sdlc-factory:spec`, `sdlc.py:findings` and `sdlc.py:next` remain if still unused.

    In `surface.items`, each of the five carries its `state` and, when `unmeasured`, its `why`. `surface.share.commands` may rise, because idle commands leave the denominator. That is the intended change in what counts as unused, not in the for

    # Decisions

    - [ ] D1 (builder round 1, default): Keep `sdlc.py:lookup` on the retire list while a by-hand `/sdlc:intent` runs recorded, as the spec's Design says. Going ahead unless told otherwise.
      - OPTION: keep it, per the spec — the rule stays "a recorded caller ran"; but `/sdlc:intent` calls `lookup` only when `docs.project.fields` names fields, and this repo names none, so here the call could never have happened
      - OPTION: also count the caller as idle when its call depends on config that's off — `lookup` would leave the list here, but it needs a per-call-site condition, which the spec rejected as an alternative
      - WHY: R1–R7 settle the rule, and the Design names this exact outcome for `lookup` as the person's call

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/345-surface-supervised-calls/.sdlc/work/345-surface-supervised-calls && cat build/round-2.md build/round-2.gate.md build/round-2.files reviews/round-1/behaviour.md reviews/round-1/verified.md; ls runs; cat checks.md 2>/dev/null
Exit: 1
Output:
    - KEPT: docs: C2: docs/REFERENCE.md: the `unused` rule reads as though any skill that records its calls counts, but the code counts only the command's own callers

    ## Notes

    - **C1:** `_retire()`'s `never` filters only on the current window's states. In the test's repo `a` the newest window is `SKILLS`, so `mark-spec` is not idle there. In repo `b` it is idle, but the only assertion about `mark-spec` is that it
    - **C1's fixture:** the proposed four windows, with `SHIP_RAN` newest, should give `mark-spec` named and `windows == 4`. I worked that out from `_retire()` and did not run it.
    - **C2:** `_states()` checks only the `inside` sites in the command's own `callers`, as R2 requires. The sentence "a skill that records its calls … ran in the window and didn't call it" drops that limit. With only `/sdlc:ship` run, it reads
    - **What I ran:** I read the diff and ran `tests/test_surface.py::test_an_idle_window_is_passed_over_in_the_retire_walk`, which passed (1 passed). I did not mutate the code, so the claim that the mutant survives comes from reading it. The g
    arbiter.sessions
    builder.sessions
    costs.jsonl
    held.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 4

Command:
    git diff
Exit: 0
Output:
    +    nor breaks it; a command whose recorded callers never ran is never named, its skill is."""
    +    root = _repo(tmp_path / "a")
    +    # Oldest first: `/sdlc:spec` ran twice, then didn't, then ran; `mark-spec` never called.
    +    _windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SHIP_RAN, TOOLS), (SKILLS, TOOLS))
    +    names, windows = _retire(root)
    +    assert "sdlc.py:mark-spec" in names and windows == 4
    +    root = _repo(tmp_path / "b")
    +    _windows(root, (SHIP_RAN, TOOLS), (SHIP_RAN, TOOLS), (SHIP_RAN, TOOLS))
    +    names, _ = _retire(root)
    +    assert "sdlc.py:mark-spec" not in names and "sdlc:spec" in names
    +    # Idle in the newest window: a window's why, never one that keeps it off the list for good.
    +    root = _repo(tmp_path / "c")
    +    _windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SKILLS, TOOLS), (SHIP_RAN, TOOLS))
    +    names, windows = _retire(root)
    +    assert "sdlc.py:mark-spec" in names and windows == 4
    +
    +
     def test_retire_with_too_few_windows_names_nothing(tmp_path: Path) -> None:
         root = _repo(tmp_path)
         _close(root, "001-reopen-drafts", SKILLS, TOOLS)

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/345-surface-supervised-calls && cat .sdlc/work/345-surface-supervised-calls/build/round-1.files; shasum -a 256 docs/REFERENCE.md scripts/retro.py tests/test_surface.py; cat .sdlc/work/345-surface-supervised-calls/build/round-1.behaviour.evidence.md | head -150; grep -n "def surface\b" -A30 scripts/retro.py; grep -n "surface(" scripts/retro.py scripts/sdlc.py; cat .sdlc/config.toml
Exit: 0
Output:
    # by `area: setup`, `area: new` and `area: close` (O1) and `lost-work` (O2). Stops (O3) are
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

### Call 6

Command:
    S=$(mktemp -d) && echo "$S" && { sed -n '/^# \/\/\/ script/,/^# \/\/\/$/p' scripts/sdlc.py; cat <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    root, code = Path(sys.argv[1]), Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("sdlc", code / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec)
    sys.modules["sdlc"] = sdlc
    spec.loader.exec_module(sdlc)
    cfg = sdlc.load_config(root)[0]
    trunk = cfg["git"]["base"]
    since = sdlc.last_retrospective(root, trunk)
    changes = sdlc.closed_changes(root, since["sha"] if since else None, trunk)
    s = sdlc.retro.surface(root, cfg, changes, since)
    print("changes", len(changes), "share", s["share"])
    print("windows", s["retire"]["windows"])
    for i in s["retire"]["items"]:
        print(" retire", i)
    want = {"sdlc.py:groups","sdlc.py:lookup","sdlc.py:mark-spec","factory.py:write-spec","sdlc-factory:spec","sdlc:spec","sdlc.py:findings","sdlc.py:next"}
    for i in s["items"]:
        if i["name"] in want:
            print(i["kind"], i["name"], i["uses"], i["state"], i.get("why"))
    EOF
    } > "$S/surf.py"
Exit: 0
Output:
    <tmp>/tmp.pWr64AzkBj

### Call 7

Command:
    uv run --quiet --script <tmp>/tmp.pWr64AzkBj/surf.py "$PWD" "$PWD"
Exit: 0
Output:
    changes 10 share {'skills': 0.82, 'commands': 0.73, 'keys': 1.0, 'overall': 0.88}
    windows 7
     retire {'kind': 'skill', 'name': 'sdlc:spec', 'plugin': 'sdlc', 'windows': 3}
     retire {'kind': 'skill', 'name': 'sdlc-factory:spec', 'plugin': 'sdlc-factory', 'windows': 3}
     retire {'kind': 'command', 'name': 'sdlc.py:findings', 'plugin': 'sdlc', 'windows': 3}
     retire {'kind': 'command', 'name': 'sdlc.py:lookup', 'plugin': 'sdlc', 'windows': 3}
     retire {'kind': 'command', 'name': 'sdlc.py:next', 'plugin': 'sdlc', 'windows': 3}
    skill sdlc:spec 0 unused None
    skill sdlc-factory:spec 0 unused None
    command sdlc.py:findings 0 unused None
    command sdlc.py:groups 0 unmeasured runs outside a change's sessions
    command sdlc.py:lookup 0 unused None
    command sdlc.py:mark-spec 0 unmeasured no skill that records its calls ran
    command sdlc.py:next 0 unused None
    command factory.py:write-spec 0 unmeasured no skill that records its calls ran

### Call 8

Command:
    uv run --group dev pytest tests/test_surface.py -q
Exit: 0
Output:
    ....................................                                     [100%]
    36 passed in 35.36s

### Call 9

Command:
    S=$(mktemp -d) && rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees --exclude .sdlc ./ "$S"/ && python3 -c '
    import sys, pathlib
    p = pathlib.Path(sys.argv[1]) / "scripts/retro.py"
    t = p.read_text()
    old = "(OUTSIDE_WHY, NO_CALLER_WHY, UNSEEN_READ_WHY)"
    assert t.count(old) == 1, t.count(old)
    p.write_text(t.replace(old, "(OUTSIDE_WHY, NO_CALLER_WHY, UNSEEN_READ_WHY, IDLE_CALLER_WHY)"))
    print("mutated")
    ' "$S" && cd "$S" && uv run --group dev pytest tests/test_surface.py -q -k idle_window
Exit: 1
Output:
            root = _repo(tmp_path / "a")
            # Oldest first: `/sdlc:spec` ran twice, then didn't, then ran; `mark-spec` never called.
            _windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SHIP_RAN, TOOLS), (SKILLS, TOOLS))
            names, windows = _retire(root)
            assert "sdlc.py:mark-spec" in names and windows == 4
            root = _repo(tmp_path / "b")
            _windows(root, (SHIP_RAN, TOOLS), (SHIP_RAN, TOOLS), (SHIP_RAN, TOOLS))
            names, _ = _retire(root)
            assert "sdlc.py:mark-spec" not in names and "sdlc:spec" in names
            # Idle in the newest window: a window's why, never one that keeps it off the list for good.
            root = _repo(tmp_path / "c")
            _windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SKILLS, TOOLS), (SHIP_RAN, TOOLS))
            names, windows = _retire(root)
    >       assert "sdlc.py:mark-spec" in names and windows == 4
    E       AssertionError: assert ('sdlc.py:mark-spec' in {'commands.close_list', 'commands.round_check', 'commands.worktree_setup', 'metrics.transcripts', 'retro.evidence', 'sdlc.py:config', ...})

    <path-to-clone>/.claude/worktrees/345-surface-supervised-calls/tests/test_surface.py:671: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_surface.py::test_an_idle_window_is_passed_over_in_the_retire_walk
    1 failed, 35 deselected in 2.66s

