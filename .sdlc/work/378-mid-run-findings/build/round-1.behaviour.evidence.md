# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f9555982-70e5-46d6-889a-ba4af90bbf30
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; ls .sdlc/work/378-mid-run-findings .sdlc/work/378-mid-run-findings/*; git log --oneline -5; echo $SDLC_CPUS
Exit: 0
Output:
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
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
    c6a9a57e Retire 2026-12-12-13
    9a3dd56b Close 376-bash-rules-keep-holds
    0186b5bb Let per-command holds reach hosts whose Bash rules the wrapper can't change
    470cfa14 Close 373-round-gate-narrows
    c7210cb9 Make a round gate run what its round changed, and measure what it misses
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; git merge-base main HEAD; git diff $(git merge-base main HEAD) --stat; git status --short
Exit: 0
Output:
     M plugins/factory/agents/reviewer-ux.md
     M plugins/factory/prompts/common.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/decide/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/prompts/direct.txt
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_edits.py
     M tests/test_factory_loop.py
     M tests/test_feature_map.py
     M tests/test_sdlc.py
    ?? .sdlc/work/378-mid-run-findings/

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; git diff HEAD -- plugins/factory/scripts/factory.py
Exit: 0
Output:
         change folder, the git common dir and the version."""
         if _windows() or SHELL_PREFIX_ENV in os.environ:
    @@ -7823,7 +8132,7 @@ def _run_unheld(command: str) -> int:
         server), run as it would run without the prefix, holding nothing: the session holds
         nothing either (R2)."""
         sys.stdout.flush()
    -    done = subprocess.run(_agent_shell(command), env=child_env())
    +    done = subprocess.run(_agent_shell(command), env={**child_env(), **session_marker()})
         return 128 - done.returncode if done.returncode < 0 else done.returncode


    @@ -7862,7 +8171,7 @@ def cmd_command_run(
                     done = subprocess.run(
                         _agent_shell(command),
                         env={**child_env(machine_share(weight, machine["slots"])),
    -                         MACHINE_HELD: str(weight)},
    +                         MACHINE_HELD: str(weight), **session_marker()},
                     )  # fmt: skip
                 except OSError as e:
                     print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; git diff HEAD -- plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py scripts/factory_records.py scripts/sdlc.py plugins/factory/skills plugins/factory/prompts plugins/factory/agents/builder.md; cat .sdlc/work/378-mid-run-findings/notes.md
Exit: 0
Output:
         or a look to acknowledge; None otherwise. Status and the board both name it."""
         needs = rec.get("needs") or []
    -    asks = ("decide ", "confirm ", "acknowledge ")
    +    asks = ("decide ", "confirm ", "acknowledge ", "read finding ")
         if rec.get("stage") != "test" or not any(n.startswith(asks) for n in needs):
             return None
         return f"/sdlc-factory:decide {rec['id']}"
    # Notes

    - [ ] `session_edits()` compares each watched file's text as the session started with its text as
      it ended. A builder that removed a direction `tell` wrote mid-session, putting back exactly the
      text its session started with, reads as no change at all, so the direction is lost without a
      stop. Closing it needs the records ledger's length (or the newest person's-write row for the
      change) noted when the session starts, and a stop when a row was added during the session but
      the ledger ends where it began. Out of R3's scope; follow-up.
    - [ ] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]`
      and `[host2-told2]` fail when the process running the suite has `BASH_DEFAULT_TIMEOUT_MS` or
      `BASH_MAX_TIMEOUT_MS` set, as an agent session's own shell does (420000/900000 here). They pass
      with both unset. They fail the same way whatever this change does; the test should clear both
      from its environment first (`monkeypatch.delenv`). Pre-existing.

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; sed -n 1,140p tests/test_factory_decisions.py; grep -n "def tell\|def _tell\|def test_tell\|tell" tests/test_factory_decisions.py | head -30; grep -n "def test_a_direction_told\|def test_amend_adds" -B3 -A30 tests/test_factory_loop.py | head -100
Exit: 0
Output:
    2542-    bullets = (
    2543-        MOVE_SPEC.replace(
    2544-            "fails if one stays.\n\n",
    2545-            "fails if one stays:\n- `test_old_drafts`\n- a dated draft\n\n",
    2546-        )
    2547-        .replace("R2. The drafts", "- **R2.** The drafts")
    2548-        .replace("R3. A draft", "- **R3.** A draft")
    2549-    )
    2550-    root = _amend_run(tmp_path / "bullets", spec=bullets)
    2551-    assert _amend(root, capsys)[0] == 0
    2552-    text = (root / ".sdlc" / "work" / NAME / "spec.md").read_text(encoding="utf-8")
    2553-    assert text == bullets.replace(
    2554-        "- a dated draft\n\n", f"- a dated draft\n- **R4.** {AMEND_WORDS} (added by D1)\n\n"
    2555-    ), text
    2556-
    2557-
    2558-@pytest.mark.portable
    2559-def test_amend_rerun_adds_nothing(tmp_path, capsys) -> None:
    2560-    """378 R12: a second `amend` finds the `(added by D1)` item: refused, writing nothing."""
    2561-    root = _amend_run(tmp_path)

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; grep -n "def _change\b" -A45 tests/factory_helpers.py; grep -n "^FULL\|^NAME\|^INTENT\|^SPEC\|^CONFIG" -A14 tests/factory_helpers.py | head -60; grep -n "MOVE_SPEC =\|AMEND_SPEC\|def _amend_run\|AMEND_WORDS =" -A20 tests/test_factory_loop.py | head -70
Exit: 0
Output:
    2465-    """A Tier 2 run whose builder asked to add a requirement in round 1, with the answer."""
    2466-    root = _move_run(tmp_path, None, spec)
    2467-    if ledger is not None:
    2468-        (root / ".sdlc" / "work" / NAME / "decisions.md").write_text(
    2469-            f"# Decisions\n\n{ledger}", encoding="utf-8", newline="\n"
    2470-        )
    2471-    return root
    2472-
    2473-
    2474-def _amend(root, capsys) -> tuple[int, dict]:
    2475-    return _run(capsys, factory.cmd_amend, root, "008")
    2476-
    2477-
    2478-@pytest.mark.portable
    2479-@pytest.mark.parametrize(
    2480-    "ledger, amends",
    2481-    [
    2482-        (AMEND_LINE, ["D1"]),
    2483-        (AMEND_LINE.replace("add a requirement:", "Add A Requirement:"), ["D1"]),
    2484-        (AMEND_LINE.replace(AMEND_WORDS, AMEND_WORDS + " @ fig-v2"), ["D1"]),

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; grep -n "factory.py decisions\|factory.py verdicts\|factory.py ask\|findings" plugins/factory/skills/build/SKILL.md | head -30
Exit: 0
Output:
    16:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions *)'
    17:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts *)'
    64:line instead of guessing, and `factory.py decisions` gathers every one into the change's ledger,
    424:> paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each round's findings, the
    479:ship's `findings.md` is: it writes only the change's own uncommitted folder, holds only the
    636:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py decisions <NNN> && \
    637:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts <NNN> --head <head> --record
    645:   **Findings.** Whatever `next` names, the reading lists `findings`: each open finding line an

### Call 8

Command:
    mkdir -p /private/tmp/bh378 && cat > /private/tmp/bh378/e2e.sh <<'EOF'
    set -u
    W=<path-to-clone>/.claude/worktrees/378-mid-run-findings
    R=$(mktemp -d /private/tmp/bh378/run.XXXXXX)/repo
    F="$R/.sdlc/work/008-reopen-drafts"
    mkdir -p "$R" && cd "$R"
    git init -q -b main && echo "a repo" > README.md && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm init
    git checkout -q -b 008-reopen-drafts
    mkdir -p "$F/runs" "$F/build"
    printf -- '---\nid: 008\nslug: reopen-drafts\ntier: 2\nimpact: minor\nstage: build\ncreated: 2026-10-01\nupdated: 2026-10-02\nidea:\n---\n\n# 008 — Reopen saved drafts\n\n## Problem\n\nDrafts are lost.\n' > "$F/intent.md"
    printf -- '# 008 — spec\n\n## Requirements\n\n- **R1.** One draft per user, and `test_one` fails on two.\n- **R2.** Old drafts go:\n  - `test_old`\n\n## Design\n\nA table.\n' > "$F/spec.md"
    printf 'plan\n' > "$F/plan.md"
    fac() { echo "--- factory $*"; uv run --quiet --script $W/plugins/factory/scripts/factory.py "$@"; echo "[exit $?]"; }
    printf 'Keep the screen in this change.\n' > "$F/runs/tell.md"
    fac tell 008 --to direction
    printf 'second words\n' > "$F/runs/tell.md"
    export SDLC_FACTORY_AGENT_SESSION=1; fac tell 008 --to direction; unset SDLC_FACTORY_AGENT_SESSION
    fac tell 008 --to D9
    rm "$F/runs/tell.md"
    printf 'Built.\n- FINDING: The spec R1 assumes one draft per user;\n  the code allows many.\n`- FINDING: a backticked one`\n- DECISION: [blocking] The person asks for an archive page no requirement covers.\n  - OPTION: add a requirement: The archive page lists old drafts, and `test_archive` fails without. — checkable\n  - OPTION: leave it out — smaller\n  - WHY: asked for\n' > "$F/build/round-1.md"
    fac decisions 008
    fac decisions 008
    fac verdicts 008
    echo "--- status"; uv run --quiet --script $W/scripts/sdlc.py status
    printf 'Seen, one per user is right.\n' > "$F/runs/tell.md"
    fac tell 008 --to D2
    python3 - "$F/decisions.md" <<'PY'
    import sys,re
    p=sys.argv[1]; L=open(p).read().split('\n')
    for i,l in enumerate(L):
        if l.startswith('- [ ] D1 '): L[i]=l.replace('[ ]','[x]',1)+' → decided: add a requirement: The archive page lists old drafts, and `test_archive` fails without.'
    open(p,'w').write('\n'.join(L))
    PY
    fac verdicts 008
    fac amend 008
    fac amend 008
    fac verdicts 008
    echo "--- decisions.md"; cat "$F/decisions.md"
    echo "--- spec.md"; cat "$F/spec.md"
    echo "--- ledger"; cat "$R/.git/sdlc-factory-records.jsonl" 2>/dev/null || ls "$R/.git"
    EOF
    bash /private/tmp/bh378/e2e.sh
Exit: 0
Output:
      - OPTION: add a requirement: The archive page lists old drafts, and `test_archive` fails without. — checkable
      - OPTION: leave it out — smaller
      - WHY: asked for
    - [x] D2 (builder round 1, finding): The spec R1 assumes one draft per user; the code allows many. → decided: Seen, one per user is right.
    - [ ] D3 (builder round 1, finding): a backticked one
    --- spec.md
    # 008 — spec

    ## Requirements

    - **R1.** One draft per user, and `test_one` fails on two.
    - **R2.** Old drafts go:
      - `test_old`

    ## Design

    A table.
    --- ledger
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "missing", "sha256": "a5af845db724061414b415e3e5af08feacf70cb7e6b82e832d4469b17503d367"}
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "887f616a65d589b53c3648eda6d57671a536981a9975d8527ee2cf5032fa6a7f", "sha256": "e42ec01139e070ce1ff4e489705391321c0e986aacaa5619f109cbb41ddd59fc"}

### Call 9

Command:
    cd /private/tmp/bh378; python3 - <<'EOF'
    s=open('e2e.sh').read()
    # give the stand-in builder report the evidence record a real session leaves
    s=s.replace('fac decisions 008\nfac decisions 008\n','''printf '\\n## Evidence\\n\\n$ true\\n' >> "$F/build/round-1.md"
    (cd $W/tests && uv run --project $W --group dev python -c "import sys,pathlib; sys.path[:0]=['.','..']; from factory_helpers import _recorded; _recorded(pathlib.Path(sys.argv[1]))" "$F/build/round-1.md"); echo "[record $?]"
    fac decisions 008
    ''')
    open('e2e2.sh','w').write(s)
    EOF
    bash e2e2.sh > out2.log 2>&1; grep -nE '^---|^\[|"next"|"problems"|"refusals"|"requirement"|"decision"|^ +[a-z-]+\.md|needs you|^- |^  -|^R|^## ' out2.log
Exit: 0
Output:
    297:  "problems": [],
    352:  "next": "direct",
    357:[exit 0]
    358:--- decisions.md
    361:- [x] R1 (person, direction): Keep the screen in this change.
    362:- [x] D1 (builder round 1, blocking): The person asks for an archive page no requirement covers. → decided: add a requirement: The archive page lists old drafts, and `test_archive` fails without.
    363:  - OPTION: add a requirement: The archive page lists old drafts, and `test_archive` fails without. — checkable
    364:  - OPTION: leave it out — smaller
    365:  - WHY: asked for
    366:- [x] D2 (builder round 1, finding): The spec R1 assumes one draft per user; the code allows many. → decided: Seen, one per user is right.
    367:- [ ] D3 (builder round 1, finding): a backticked one
    368:--- spec.md
    371:## Requirements
    373:- **R1.** One draft per user, and `test_one` fails on two.
    374:- **R2.** Old drafts go:
    375:  - `test_old`
    376:- **R3.** The archive page lists old drafts, and `test_archive` fails without. (added by D1)
    378:## Design
    381:--- ledger
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/378-mid-run-findings

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; git diff HEAD -U1 -- AGENTS.md docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    +text, as `- [ ] D<n> (<source>, finding): <text>`, never as a raise asked again. It is never
    +pending or assumed and never a reason, so it stops nothing and names no `decide`. `verdicts` lists
    +the open ones in `findings` beside any step, and the supervisor tells you each the first time it
    +sees it. Until you read it, the card sits in Needs you on the board and under `/sdlc:status`'s
    +*Needs you* (`read finding D<n>`, at `build` and at `test`). Only you clear one: at `build`, the
    +supervisor writes your words with `factory.py tell <NNN> --to D<n>`, which ticks that line alone;
    +at `test`, `/sdlc-factory:decide` asks it as it asks a look, `seen` or your words, and an answer
    +to one sends nothing back to the build. Autopilot never answers a finding, and holds a change
    +that carries one.
    +
     ## The agents
    @@ -1056,4 +1093,6 @@ excludes or the train stops on; one with an acceptance check the read-only list
     skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
    -read, which only you weigh; and a blocking call with no recommendation,
    -or one recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    +read, which only you weigh; an open finding (`- FINDING:`), which no person has seen, held as `a
    +finding no person has seen: D<n>`; a blocking line autopilot itself answered `add a requirement:`,
    +held as `a requirement only the person adds: D<n>`, and a run that names `amend`; and a blocking
    +call with no recommendation, or one recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
     is still handed back at `stage: test`, as the supervisor's own run leaves one, so

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py -k "tell or finding or amend or amends or direction_told or told or persons_write or agent_session or shell_note"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................................................                       [100%]
    50 passed in 16.43s

### Call 12

Command:
    bash /private/tmp/bh378/e2e2.sh
Exit: 0
Output:
      - WHY: asked for
    - [x] D2 (builder round 1, finding): The spec R1 assumes one draft per user; the code allows many. → decided: Seen, one per user is right.
    - [ ] D3 (builder round 1, finding): a backticked one
    --- spec.md
    # 008 — spec

    ## Requirements

    - **R1.** One draft per user, and `test_one` fails on two.
    - **R2.** Old drafts go:
      - `test_old`
    - **R3.** The archive page lists old drafts, and `test_archive` fails without. (added by D1)

    ## Design

    A table.
    --- ledger
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "missing", "sha256": "a5af845db724061414b415e3e5af08feacf70cb7e6b82e832d4469b17503d367"}
    {"change": "008-reopen-drafts", "record": "build/round-1.evidence.md", "sha256": "8f02d30a661eca8c7eaa2d6f96eedcd80b517341239b3494fb06f4c5a3db4322"}
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "887f616a65d589b53c3648eda6d57671a536981a9975d8527ee2cf5032fa6a7f", "sha256": "e42ec01139e070ce1ff4e489705391321c0e986aacaa5619f109cbb41ddd59fc"}

### Call 13

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py -k "tell or finding or amend or amends or direction_told or told or persons_write or agent_session or shell_note"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................................................                       [100%]
    50 passed in 17.70s

### Call 14

Command:
    uv run --group dev pytest -q -n 1 "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait"
Exit: 1
Output:
            """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2414: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 1 passed in 0.88s

