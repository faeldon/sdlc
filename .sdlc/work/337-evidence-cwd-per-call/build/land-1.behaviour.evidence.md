# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 19ea4842-f305-4284-b456-8d8693c955ed
Task: land-review

### Call 1

Command:
    git status --short && git log --oneline -5 && git diff --stat 9bb51f9077cf6de1c0e742b12c3df63f7b0313c7...HEAD && ls .sdlc/work/337-evidence-cwd-per-call .sdlc/work/337-evidence-cwd-per-call/build .sdlc/work/337-evidence-cwd-per-call/reviews/*
Exit: 0
Output:
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/337-evidence-cwd-per-call/reviews/land-1:

    .sdlc/work/337-evidence-cwd-per-call/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    verified.md

    .sdlc/work/337-evidence-cwd-per-call/reviews/round-2:
    behaviour.md
    code.md
    docs.md
    test.md

### Call 2

Command:
    cat .sdlc/work/337-evidence-cwd-per-call/{intent.md,spec.md,checks.md,decisions.md}; cat .sdlc/work/337-evidence-cwd-per-call/build/land-1.gate.md
Exit: 0
Output:
    Seed 2026-12-11-6, from the retrospective of 2026-12-11: 41 of the window's 54 spurious stops were
    "never ran" (`CITED_NEVER_RAN`), 27 of them the behaviour reviewer's and 25 the builder's, and M31
    asks for them to go.

    327's committed record (`build/round-1.behaviour.evidence.md` in `c8015fc5`) shows one cause. The
    behaviour reviewer's first calls in each run were `cd <its checkout>/.sdlc/work/327-… && cat
    intent.md …`, reading the change's folder. `evidence._home_calls()` takes a `cd` that leaves the
    checkout as moving every later call in that run off home. But the later calls ran at the checkout
    root: Call 10, `uv run --quiet --group dev pytest -q tests/test_round_tests.py`, found `tests/` and
    passed 30 tests, which it could only do from the root. So the reviewer's citations, each written
    `cd <its checkout> && <command>` (which `_home_cd()` reads as `<command>` at home, by 305), were
    judged against no home calls at all and refused as never run: the mend got the same refusal, and
    the reask after it went to `hand`. The check's model of the working directory (a `cd` in one call
    persists into the next) doesn't match how the factory's agent sessions run their shell calls.

    A second fault rode on the first: the fresh reask session ran one call, the same `cd … && cat`,
    and returned its predecessor's `## Evidence` unchanged, citing commands it never ran. The check
    ...
    </persisted-output>

### Call 3

Command:
    git diff 9bb51f9077cf6de1c0e742b12c3df63f7b0313c7...HEAD -- plugins scripts docs tests/test_evidence_record.py tests/test_factory_agent.py tests/test_land.py tests/test_modules.py
Exit: 0
Output:
    -run, verdict or decision lines, an arbiter's unread answers and the rest), a mend with two causes
    +`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    +whose session ran none of what it repeats from the reply it replaced, a file read with Read cited
    +as run, verdict or decision lines, an arbiter's unread answers and the rest), a mend with two causes
     counted under each and a mend recorded before causes were (no line) as `unknown`, and `by_role`,
     the same mends by the role mended; each commonest first. `looks`: `seen` (answered `seen`),
     `checked` (any other answer) and `open`, with
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 40ddf375..2026ffde 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -433,8 +433,9 @@ spec.
       citation the check refuses is a stop, and its mend names each one; a behaviour check's failing
       command is its finding instead. The rules the check applies (a chain's parts,
       `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
    -  after a trip elsewhere, a record never written) are `scripts/evidence.py`'s
    -  docstring. A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
    +  after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
    ...
    </persisted-output>

### Call 4

Command:
    mktemp -d /tmp/b337.XXXXXX
Exit: 0
Output:
    /tmp/b337.zFUc0A

### Call 5

Command:
    S=/tmp/b337.zFUc0A && mkdir $S/base && git archive 9bb51f9077cf6de1c0e742b12c3df63f7b0313c7 plugins/factory scripts | tar -x -C $S/base && cat > $S/e2e.py <<'EOF'
    """Read 327's committed behaviour record again with the factory.py given, in a scratch repo."""
    import importlib.util, os, subprocess, sys, tempfile
    from pathlib import Path

    script, src, scratch = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    spec = importlib.util.spec_from_file_location("factory", script)
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)
    ev = factory.evidence
    NAME = "327-round-selector-runs-script"

    def show(path):
        return subprocess.run(["git", "-C", src, "show", f"c8015fc5:.sdlc/work/{NAME}/{path}"],
                              check=True, capture_output=True, encoding="utf-8").stdout

    root = Path(tempfile.mkdtemp(dir=scratch)).resolve() / "repo"
    root.mkdir()
    def git(*a):
        subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@example.com",
                        *a], check=True, capture_output=True)
    git("init", "-q", "-b", "main")
    git("commit", "-q", "--allow-empty", "-m", "init")
    tree = root / ".claude" / "worktrees" / NAME
    git("worktree", "add", "-q", "-b", NAME, str(tree), "main")
    folder = tree / ".sdlc" / "work" / NAME
    reply = folder / "reviews" / "round-1" / "behaviour.md"
    record = folder / "build" / "round-1.behaviour.evidence.md"
    for p, name in ((reply, "reviews/round-1/behaviour.md"), (record, "build/round-1.behaviour.evidence.md")):
        p.parent.mkdir(parents=True, exist_ok=True)
        text = show(name)
        if p == record:
            factory._vouch(tree, folder, p, text)
        p.write_text(text, encoding="utf-8", newline="\n")
    cited = ev.cited_commands(reply.read_text(encoding="utf-8"))
    found = ev.evidence_problems(tree, folder, reply, "behaviour")
    print("citations:", len(cited), "problems:", len(found))
    for c in cited:
        print("  cited:", " ".join(c.split())[:200])
    for p in found:
        print("  PROBLEM:", p[:600])
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 6

Command:
    uv run --quiet --script /tmp/b337.zFUc0A/base/plugins/factory/scripts/factory.py --help
Exit: 0
Output:
        resolve             leave a conflicting rebase for the builder
        train               the landing train: what it does next
        land-verdicts       the landing review, and its next step
        accept              run a change's acceptance checks through sdlc.py
                            accept; never pre-approved
        cases               run a change's skills' cases through sdlc.py run-
                            cases; paid, never allowed
        land-fix            a fix the person asked for at landing
        ready               the changes ready to land, in the order to land them
        escapes             escaped bugs and the diffs that let them in
        report-dir          a fresh run folder under .sdlc/reports/
        score               score an eval's run against the last one
        slice               the code a review of old code looks at
        answer              answer an open ledger line as autopilot, under its run
                            lock
        autopilot           run the factory from seed to landing, unattended,
                            within bounds

    options:
      -h, --help            show this help message and exit

### Call 7

Command:
    uv run --quiet --with python-frontmatter --with pyyaml python3 /tmp/b337.zFUc0A/e2e.py /tmp/b337.zFUc0A/base/plugins/factory/scripts/factory.py <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call /tmp/b337.zFUc0A
Exit: 0
Output:
    citations: 6 problems: 6
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && python3 -c ' import importlib.util, pathlib, re s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importli
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -n "str(factory.FACTORY_SCRIPT)" tests/test_autopilot.py
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -nE -B14 -A6 "str\(factory\.FACTORY_SCRIPT\)" tests/test_autopilot.py; grep -nE "^FACTORY_SCRIPT|^ FACTORY_SCRIPT|FACTORY_SC
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 .sdlc/round-tests.py
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && git status --short; grep -nE "\.(__file__|FACTORY_SCRIPT|SCRIPT)\b" tests/test_*.py
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && uv run --quiet --group dev pytest -q tests/test_round_tests.py
      PROBLEM: reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && python3 -c ' import importlib.util, pathlib, re s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=import
      PROBLEM: reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -n "str(factory.FACTORY_SCRIPT)" tests/test_autopilot.py`: the session never ran it; it ran `cd <path-to-clone>/.claude/wo
      PROBLEM: reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -nE -B14 -A6 "str\(factory\.FACTORY_SCRIPT\)" tests/test_autopilot.py; grep -nE "^FACTORY_SCRIPT|^ FACTORY_SCRIPT|FACTORY_
      PROBLEM: reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 .sdlc/round-tests.py`: the session never ran it; it ran
      PROBLEM: reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && git status --short; grep -nE "\.(__file__|FACTORY_SCRIPT|SCRIPT)\b" tests/test_*.py`: the session never ran it; it ran `cd <pat
      PROBLEM: reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && uv run --quiet --group dev pytest -q tests/test_round_tests.py`: the session never ran it; it ran `cd <path-to-clone>/.claude/w

### Call 8

Command:
    uv run --quiet --with python-frontmatter --with pyyaml python3 /tmp/b337.zFUc0A/e2e.py <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call/plugins/factory/scripts/factory.py <path-to-clone>/.claude/worktrees/337-evidence-cwd-per-call /tmp/b337.zFUc0A
Exit: 0
Output:
    citations: 6 problems: 0
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && python3 -c ' import importlib.util, pathlib, re s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importli
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -n "str(factory.FACTORY_SCRIPT)" tests/test_autopilot.py
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && grep -nE -B14 -A6 "str\(factory\.FACTORY_SCRIPT\)" tests/test_autopilot.py; grep -nE "^FACTORY_SCRIPT|^ FACTORY_SCRIPT|FACTORY_SC
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 .sdlc/round-tests.py
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && git status --short; grep -nE "\.(__file__|FACTORY_SCRIPT|SCRIPT)\b" tests/test_*.py
      cited: cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && uv run --quiet --group dev pytest -q tests/test_round_tests.py

### Call 9

Command:
    git show c8015fc5:.sdlc/work/327-round-selector-runs-script/build/round-1.behaviour.evidence.md | diff - tests/fixtures/evidence-327-behaviour.evidence.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    git show c8015fc5:.sdlc/work/327-round-selector-runs-script/reviews/round-1/behaviour.md | diff - tests/fixtures/evidence-327-behaviour.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --quiet --group dev pytest -q tests/test_evidence_record.py::test_327_s_behaviour_check_reads_as_run tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_evidence_record.py::test_a_copied_reply_is_named_copied tests/test_evidence_record.py::test_a_reply_is_copied_only_when_its_session_ran_none_of_it tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop tests/test_land.py::test_a_landing_mend_records_its_cause_beside_its_line
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed in 7.35s

### Call 12

Command:
    grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:58:A copied reply (337). A mending session (`mend`, `reask`, `land-mend`, `land-reask`) writes its
    plugins/factory/scripts/evidence.py:789:# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
    docs/REFERENCE.md:1643:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    plugins/factory/README.md:436:  after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never

