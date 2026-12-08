# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7995cd4f-d6a8-4a67-8344-9aa346a423ec
Task: review

### Call 1

Command:
    ls -R .sdlc/work/322-evidence-false-stops && git status --short && git log --oneline -5 && git diff --stat main...HEAD
Exit: 0
Output:
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_modules.py
    ?? .sdlc/work/322-evidence-false-stops/
    23e893be File 2026-12-08-19
    93faea67 File 2026-12-08-18
    431b017c Close 312-split-sdlc-py
    36c48af1 sdlc.py's self-contained jobs move into modules of their own
    9397daea Close 318-evidence-park-leftovers

### Call 2

Command:
    git diff
Exit: 0
Output:
    -  `set -o pipefail`, a `! ` citation, a record never written) are `scripts/evidence.py`'s
    +  `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
    +  after a trip elsewhere, a record never written) are `scripts/evidence.py`'s
       docstring. A verdict or decision that follows prose is read where it stands (`opening()`). A reply
       without its evidence, or holding answers the script can't read (verdict or decision lines that
       disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
    diff --git a/plugins/factory/agents/builder.md b/plugins/factory/agents/builder.md
    index f354dbc5..c8e55aa9 100644
    --- a/plugins/factory/agents/builder.md
    +++ b/plugins/factory/agents/builder.md
    @@ -241,9 +241,11 @@ you say passed), each on a `$ ` line, written exactly as you ran it, with no `ex
     copied output. The script reads each command's exit and output from your session itself, and
     keeps its output's tail beside your report, so run a cited command unpiped: a pipe's exit is its
     last stage's. Run each command you'll cite as its own call, or join them with `&&`, never `;`
    -(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a
    -command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    -script in a file and cite that file's run.
    +(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Send each
    ...
    </persisted-output>

### Call 3

Command:
    ls <path-to-clone>/.claude/worktrees/ ; ls .sdlc/work/322-evidence-false-stops/checks.md .sdlc/work/322-evidence-false-stops/decisions.md; find <path-to-clone>/.claude/worktrees/313-host-skill-cases/.sdlc/work -name 'round-3.behaviour*' 2>/dev/null; git log --all --oneline -- '.sdlc/work/313-host-skill-cases/build/round-3.behaviour.evidence.md' | head
Exit: 0
Output:
    310-gate-faster
    311-kept-change-back-to-factory
    313-host-skill-cases
    315-encoding-on-windows
    316-accept-stops-counted-right
    319-designing-card-spec-step
    320-ugrep-o-ext
    321-fast-round-gate
    322-evidence-false-stops
    ls: .sdlc/work/322-evidence-false-stops/checks.md: No such file or directory
    ls: .sdlc/work/322-evidence-false-stops/decisions.md: No such file or directory
    <path-to-clone>/.claude/worktrees/313-host-skill-cases/.sdlc/work/313-host-skill-cases/build/round-3.behaviour.evidence.md

### Call 4

Command:
    W=<path-to-clone>/.claude/worktrees/313-host-skill-cases/.sdlc/work/313-host-skill-cases; ls $W/build $W/reviews/round-3; grep -nE '^## Run|^### Call|^Exit:|Shell cwd was reset|^ *\$ .*\bcd |^ *\$ ' $W/build/round-3.behaviour.evidence.md | cut -c1-200; sed -n '/## Evidence/,$p' $W/reviews/round-3/behaviour.md; sed -n '1,40p' tests/test_evidence_record.py | grep -n -A3 'spec_from\|factory ='
Exit: 0
Output:
    591:Exit: 1
    614:### Call 10
    618:Exit: 1
    641:### Call 11
    645:Exit: 0
    666:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases
    668:### Call 12
    672:Exit: 0
    693:    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases
    ## Evidence

    $ sh /tmp/behaviour313r3e.cf2C73/setup.sh /tmp/behaviour313r3e.cf2C73
    $ cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py cases 001
    $ cp /tmp/behaviour313r3e.cf2C73/run-own.sh /tmp/behaviour313r3e.cf2C73/run.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py cases 001
    $ cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py land-check
    $ cp /tmp/behaviour313r3e.cf2C73/scope-bad.sh /tmp/behaviour313r3e.cf2C73/scope.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py land-check
    $ cd <path-to-clone> && uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases or note"
    $ cd <path-to-clone> && uv run --quiet --script scripts/sdlc.py cases 313
    $ cd <path-to-clone> && uv run --quiet --script scripts/sdlc.py config
    $ cd <path-to-clone> && grep -n -i "inconclusive" docs/REFERENCE.md

### Call 5

Command:
    mkdir -p "$TMPDIR/beh322" && cat > "$TMPDIR/beh322/judge313.py" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.dont_write_bytecode = True
    code = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("factory", code / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    root = code.parent / "313-host-skill-cases"
    folder = root / ".sdlc/work/313-host-skill-cases"
    reply = folder / "reviews/round-3/behaviour.md"
    record = f.evidence.evidence_record(folder, reply)
    before = record.read_bytes()
    print("own:", f.evidence._own_checkout(root))
    calls = f.evidence.read_evidence_record(before.decode())
    home = f.evidence._home_calls(calls, f.evidence._own_checkout(root))
    for c in calls:
        last = ([l for l in c["output"].splitlines() if l.strip()] or [""])[-1]
        if c["run"] == calls[-1]["run"]:
            print(c["run"], c["exit"], "HOME" if c in home else "away", "reset" if "cwd was reset" in last else "     ", " ".join(c["command"].split())[:150])
    print("PROBLEMS:", f.evidence.evidence_problems(root, folder, reply, "behaviour"))
    print("record unchanged:", record.read_bytes() == before)
    EOF
    uv run --quiet --with python-frontmatter --with pyyaml python "$TMPDIR/beh322/judge313.py" <path-to-clone>/.claude/worktrees/322-evidence-false-stops
Exit: 0
Output:
    own: <path-to-clone>/.claude/worktrees/313-host-skill-cases
    3 0 HOME       ls -R .sdlc/work/313-host-skill-cases; git status --short; git log --oneline -5; ls -d /tmp/behaviour313*
    3 0 away reset cd /tmp/behaviour313r3m.8mPY0G && ls -a . host; for f in *.sh *.py; do echo "=== $f"; cat "$f"; done
    3 0 HOME       d=$(mktemp -d /tmp/behaviour313r3e.XXXXXX) && cp /tmp/behaviour313r3m.8mPY0G/setup.sh "$d/setup.sh" && echo "$d"
    3 0 HOME       uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases or note"
    3 0 HOME       uv run --quiet --script scripts/sdlc.py cases 313
    3 0 HOME       uv run --quiet --script scripts/sdlc.py config
    3 0 HOME       grep -n -i "inconclusive" docs/REFERENCE.md
    3 0 HOME       sh /tmp/behaviour313r3e.cf2C73/setup.sh /tmp/behaviour313r3e.cf2C73
    3 1 away       cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.
    3 1 away       cp /tmp/behaviour313r3e.cf2C73/run-own.sh /tmp/behaviour313r3e.cf2C73/run.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-t
    3 0 away reset cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.
    3 0 away reset cp /tmp/behaviour313r3e.cf2C73/scope-bad.sh /tmp/behaviour313r3e.cf2C73/scope.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <pa
    PROBLEMS: []
    record unchanged: True

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "a_refus or only_refused or started_with_no_exit or never_rewrites or cd_home_after or cd_into_the_worktree or cd_elsewhere or response_of_its_own or mend_markers"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed, 43 deselected in 55.79s

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py -k "mend_cause"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed, 139 deselected in 2.86s

### Call 8

Command:
    uv run --quiet --with python-frontmatter --with pyyaml python "$TMPDIR/beh322/judge313.py" <path-to-clone>/.claude/worktrees/322-evidence-false-stops
Exit: 0
Output:
    own: <path-to-clone>/.claude/worktrees/313-host-skill-cases
    3 0 HOME       ls -R .sdlc/work/313-host-skill-cases; git status --short; git log --oneline -5; ls -d /tmp/behaviour313*
    3 0 away reset cd /tmp/behaviour313r3m.8mPY0G && ls -a . host; for f in *.sh *.py; do echo "=== $f"; cat "$f"; done
    3 0 HOME       d=$(mktemp -d /tmp/behaviour313r3e.XXXXXX) && cp /tmp/behaviour313r3m.8mPY0G/setup.sh "$d/setup.sh" && echo "$d"
    3 0 HOME       uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases or note"
    3 0 HOME       uv run --quiet --script scripts/sdlc.py cases 313
    3 0 HOME       uv run --quiet --script scripts/sdlc.py config
    3 0 HOME       grep -n -i "inconclusive" docs/REFERENCE.md
    3 0 HOME       sh /tmp/behaviour313r3e.cf2C73/setup.sh /tmp/behaviour313r3e.cf2C73
    3 1 away       cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.
    3 1 away       cp /tmp/behaviour313r3e.cf2C73/run-own.sh /tmp/behaviour313r3e.cf2C73/run.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-t
    3 0 away reset cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.
    3 0 away reset cp /tmp/behaviour313r3e.cf2C73/scope-bad.sh /tmp/behaviour313r3e.cf2C73/scope.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <pa
    PROBLEMS: []
    record unchanged: True

