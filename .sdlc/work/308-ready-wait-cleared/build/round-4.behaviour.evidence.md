# Evidence: reviews/round-4/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 895f0090-61c9-4e61-8eec-ed6f37a26a19
Task: review

### Call 1

Command:
    ls .sdlc/work/308-ready-wait-cleared .sdlc/work/308-ready-wait-cleared/build .sdlc/work/308-ready-wait-cleared/reviews/* && git log --oneline | head -8 && git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared/.sdlc/work/308-ready-wait-cleared && cat intent.md spec.md
Exit: 0
Output:
    ## Alternatives rejected

    - **Splitting the wait by asking the person, or by summing transcript gaps.** A transcript has no record of a train or a check run. Only the factory's own records place those.
    - **Timing the person's yes from a factory record.** `land-check` is read-only. Recording when the question was asked would be a new write before the land WAIT. The dialog's `waited` already exists in the events close reads.
    - **Logging trains into every ready change's folder.** That would keep the record in history, but a landing's yes would then write into changes it never named.
    - **`accept` granted in the build skill, or `accept --ready`.** A rule for `accept` would let the supervisor run a stage-test change's checks with no prompt and no read-only guard. A flag can't be told apart by a `Bash(...)` rule.
    - **The stricter bar: read-only list plus the approver's judgement** (a `land-checks`-like session at build). It is safer against a harmless-looking command, but adds a paid session per change and a new step for autopilot too. It is the per
    - **Sending a failed `precheck` back to the builder.** The intent asks that a failing change land as today, and the landing's review already handles a failure as stacked.
    - **Folding the causes into `LEAD_PARTS`.** The shares would then count `ready_wait` twice.

    ## Verification

    - `./check.sh` is green: ruff, formatting, pytest across cores, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_factory_loop.py tests/test_modules.py tests/test_feature_map.py tests/
    - `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.

    The person's, after landing:
    - The next factory change with acceptance checks reports them passed in the build's Step 4. Its landing question reads `its acceptance checks passed as shown, and run again as stacked`, and its `Close` commit's `Sdlc-Lead` carries the five
    - The next retrospective names each cause's share of "ready and waiting". It also compares Tier 1's median lead with Tier 2's again (2026-11-22-43's last question), which is for the person to read, not a check.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared/.sdlc/work/308-ready-wait-cleared && cat decisions.md build/round-4.md build/round-4.gate.md build/round-4.files reviews/round-3/behaviour.md; ls checks.md 2>/dev/null; cat plan.md | head -60
Exit: 0
Output:
      `land_parts()` marks each check `passed`, `land_shown()` says so, `land_question()` words
      the passed clause.
    - `plugins/factory/scripts/run_state.py`: `prechecked()` (git and files only) and
      `loop_state()` naming `precheck` before `handback`; docstring's "reads no state file but…".
    - `plugins/factory/scripts/autopilot.py`: `AUTOPILOT_STEPS["precheck"]`; `land_batch()` skips
      `accept` on a current `PASS`.
    - `plugins/factory/skills/build/SKILL.md`: the `precheck` rule, step, refusal, Step 4 words, the
      quoted question.
    - `plugins/factory/skills/land/SKILL.md`: Step 3 runs `accept` only for checks not `passed`;
      the quoted question's passed clause.
    - `plugins/factory/README.md`: the loop's states table row for `precheck`; *Mechanism*'s step
      list and its checks sentence.
    - `docs/FEATURES.md`, `docs/REFERENCE.md` (*Metrics*), `AGENTS.md` (verdicts' reads, the factory
      files core reads, the build's unattended checks).
    - Tests: `tests/test_metrics.py`, `tests/test_archive.py`, `tests/test_retro.py`,
      `tests/test_land.py`, `tests/test_train.py`, `tests/test_autopilot.py`,
      `tests/test_factory_loop.py`, `tests/test_modules.py`, `tests/test_factory_depth.py` and
      `tests/test_skills.py` (the question they quote).

    ## Work order

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && grep -n "_shipped_uncommitted\|_commit_failed\|def land_parts\|def _accept_state\|def _land_readiness\|def land_signals\|vouched(" plugins/factory/scripts/landing.py; grep -n "not already passed" plugins/factory/README.md; grep -n "def test_an_auto_landing_with_passed_checks\|def test_an_unvouched_pass\|def test_a_failed_held_or_stale" -A60 tests/test_land.py; ls -d /tmp/behaviour308r3.*
Exit: 0
Output:
    2237-    assert {"change": tree.name, "record": "build/land-accept.md", "sha256": want} in (
    2238-        _ledger_rows(tree)
    2239-    )
    2240-    marker.unlink()
    2241-    forged = record.read_text(encoding="utf-8").replace("Attempt 1", "Attempt 1 ")
    2242-    record.write_text(forged, encoding="utf-8", newline="\n")
    2243-    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    2244-    assert (
    2245-        code == 1 and "build/land-accept.md isn't a record the script wrote" in (out["refusals"][0])
    2246-    ), out
    2247-    assert not marker.exists() and record.read_text(encoding="utf-8") == forged
    2248-
    2249-
    2250-@needs_uv
    2251-def test_a_record_forged_while_accept_ran_is_never_appended_to(tmp_path, capsys) -> None:
    2252-    """215, nit 2026-11-20-61: the earlier record is checked again after the checks ran, before it
    2253-    is read, as the gate's is: one rewritten while they ran is refused, left as it is, and gets no
    2254-    line in the ledger."""
    2255-    root = _repo(tmp_path)
    /tmp/behaviour308r3.Mfa1uQ

### Call 5

Command:
    sed -n 1795,1835p plugins/factory/scripts/landing.py; sed -n 505,565p plugins/factory/scripts/landing.py; sed -n 1334,1425p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if line_re.match(line.strip()):
                return True
        return False


    def _unreviewed_at_test(root: Path, folder: Path, cfg: dict) -> list[str] | None:
        """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
        file, or one `sdlc.py ship` stamped `shipped` before its commit failed (277): with no commit
        made, no rebase has moved anything either, so a rerun reads what the first attempt read.
        Nothing for one already landed, its commit made."""
        stage = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage")
        if stage == "test" or (stage == "shipped" and _commit_failed(root, folder)):
            return land_unreviewed(root, folder, cfg)
        return []


    def land_message(
        root: Path,
        folder: Path,
        by: str,

### Call 6

Command:
    grep -n "^def _hook\b\|^def _at_build\b\|^def _staged\b\|^def _repo\b\|^def _run\b" -A35 tests/test_land.py | head -150
Exit: 0
Output:
    1945-def test_a_pass_recorded_at_build_is_current_at_test(tmp_path, capsys) -> None:
    1946-    """308 R6: the build's digest is the same at `stage: build` and `stage: test`, so an attempt
    1947-    recorded during the build reads `PASS` once the change is handed back; after the landing's
    1948-    commit it is the commit, as before."""
    1949-    root = _repo(tmp_path)
    1950-    tree, folder = _at_build(root, "early")
    1951-    at_build = factory.accept_build(tree, folder)
    1952-    assert at_build != factory.landed_build(tree), "the uncommitted build, never HEAD"
    1953-    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    1954-    assert (code, out["verdict"]) == (0, "PASS"), out
    1955-    _staged(folder, "test")
    1956-    assert factory.accept_build(tree, folder) == at_build
    1957-    assert factory.landing._accept_state(tree, folder) == "PASS"
    1958-    _staged(folder, "shipped")
    1959-    assert factory.accept_build(tree, folder) == factory.landed_build(tree)
    1960-
    1961-
    1962-@needs_uv
    1963-def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    1964-    """308 R7: every check on the read-only list: run through `sdlc.py accept`, the attempt

### Call 7

Command:
    sed -n 1589,1730p plugins/factory/scripts/landing.py; sed -n 175,195p plugins/factory/README.md; sed -n 147,156p plugins/factory/README.md; git diff plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
     your own. Its fullest form, each clause there only when some change in the batch has what it
     names:

    -> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown,
    +> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when ev

     `<moves>` is `config`'s `land.moves`.

    @@ -167,8 +168,9 @@ with `--by person`.
     **First, what the yes approved running**, each command named here and never in a rule this skill
     holds, so the harness asks before each run, for each change in the batch in order:

    -- for a change with `checks`, its acceptance checks, through `sdlc.py accept`, the attempt
    -  recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    +- for a change with `checks` not `passed` (a change whose checks passed before the yes needs no
    +  run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
    +  accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
       `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
     - for a change with skills' cases in scope whose `cases` still isn't `noted` (Step 1 runs them;
       this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the

### Call 8

Command:
    mktemp -d /tmp/behaviour308r4.XXXXXX
Exit: 0
Output:
    /tmp/behaviour308r4.8Z9xN3

### Call 9

Command:
    cat > /tmp/behaviour308r4.8Z9xN3/e2e.py <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path
    wt = Path(sys.argv[1]); sys.path.insert(0, str(wt / "tests"))
    import test_land as t
    F = ["uv", "run", "--quiet", "--script", str(wt / "plugins/factory/scripts/factory.py")]
    def cli(cwd, *a):
        r = subprocess.run([*F, *a], cwd=cwd, capture_output=True, encoding="utf-8", timeout=240)
        print(f"--- {' '.join(a)} -> exit {r.returncode}")
        try:
            return json.loads(r.stdout)
        except ValueError:
            print(r.stdout[-2000:], r.stderr[-1500:]); return {}
    def pick(d, *k): print({x: d.get(x) for x in k})
    def check(root):
        out = cli(root, "land-check")
        print("clear:", out.get("clear"), "| refusals:", out.get("refusals"))
        for c in out.get("batch", []): pick(c, "change", "checks", "signals", "excluded")
        q = out.get("question") or ""
        i = q.find("its acceptance"); print("question clause:", q[i:i+75] if i >= 0 else None)
    def git(cwd, *a):
        return subprocess.run(["git", *a], cwd=cwd, capture_output=True, encoding="utf-8").stdout
    def start(label, cmd="grep -q two README.md"):
        print("=====", label)
        root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
        tree, folder = t._at_build(root, label, t.CHECKS.replace("true", cmd))
        pick(cli(tree, "precheck", "001"), "ran", "verdict", "held", "refusals")
        cli(tree, "stage", "001", "test")
        return root, tree, folder

    root, tree, folder = start("direct")
    t._hook(root, "hook says no")
    pick(cli(tree, "land", "001", "--by", "auto"), "state", "refusals")
    check(root)
    t._hook(root, None)
    pick(cli(tree, "land", "001", "--by", "auto"), "state", "refusals")
    print(git(tree, "log", "--format=%s%n%b", "-2"))

    root, tree, folder = start("train")
    t._hook(root, "hook says no")
    pick(cli(root, "train", "--begin", "001", "--by", "auto"), "state", "refusals")
    print(json.dumps(cli(root, "train", "--run"))[:1500])
    t._hook(root, None)
    out = cli(root, "train")
    print(json.dumps(out)[:900])
    if not (root / ".git" / "sdlc-factory-train.json").is_file():
        pick(cli(root, "train", "--begin", "001", "--by", "auto"), "state", "refusals")
    print(json.dumps(cli(root, "train", "--run"))[:900])
    print(git(root, "log", "--format=%s%n%b", "-3"))

    root, tree, folder = start("unvouched")
    rec = folder / "build" / "land-accept.md"
    rec.write_text(rec.read_text() + "\n")
    check(root)
    pick(cli(tree, "land", "001", "--by", "auto"), "state", "refusals")

    root, tree, folder = start("handstamped", "python3 -c pass")
    t._staged(folder, "shipped")
    check(root)
    EOF
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r4.8Z9xN3/e2e.py "$PWD" /tmp/behaviour308r4.8Z9xN3
Exit: 0
Output:
    ===== unvouched
    --- precheck 001 -> exit 0
    {'ran': True, 'verdict': 'PASS', 'held': None, 'refusals': None}
    --- stage 001 test -> exit 0
    --- land-check -> exit 0
    clear: False | refusals: None
    {'change': '001-unvouched', 'checks': [{'name': 'It runs', 'command': 'grep -q two README.md', 'passed': False}], 'signals': ['acceptance checks to run: 1'], 'excluded': None}
    question clause: its acceptance checks run as shown, and again as stacked, committed, stacke
    --- land 001 --by auto -> exit 1
    {'state': 'refused', 'refusals': ["the gate is the person's: acceptance checks to run: 1"]}
    ===== handstamped
    --- precheck 001 -> exit 0
    {'ran': False, 'verdict': None, 'held': "It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names", 'refusals': None}
    --- stage 001 test -> exit 0
    --- land-check -> exit 0
    clear: True | refusals: None
    {'change': '001-handstamped', 'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': True}], 'signals': [], 'excluded': None}
    question clause: its acceptance checks passed as shown, and run again as stacked, committed,

### Call 11

Command:
    cat > /tmp/behaviour308r4.8Z9xN3/fail_after.py <<'EOF'
    import sys
    from pathlib import Path
    wt = Path(sys.argv[1]); scratch = sys.argv[2]
    src = (Path(scratch) / "e2e.py").read_text().split("root, tree, folder = start(\"direct\")")[0]
    exec(src)
    root, tree, folder = start("failafter")
    t._hook(root, "hook says no")
    pick(cli(tree, "land", "001", "--by", "auto"), "state", "refusals")
    t._hook(root, None)
    readme = tree / "README.md"
    readme.write_text(readme.read_text().replace("two", "2"))
    git(tree, "add", "README.md")
    pick(cli(tree, "accept", "001"), "ran", "verdict", "refusals")
    print((folder / "build" / "land-accept.md").read_text()[-600:])
    check(root)
    pick(cli(tree, "land", "001", "--by", "auto"), "state", "refusals")
    print(git(tree, "log", "--format=%s%n%b", "-1"))
    print("README at HEAD:", git(tree, "show", "HEAD:README.md"))
    EOF
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r4.8Z9xN3/fail_after.py "$PWD" /tmp/behaviour308r4.8Z9xN3
Exit: 0
Output:
    ## Attempt 2

    Verdict: FAIL
    Build: 4e38fda3f2793777

    - It runs: exit 1, failed
        (no output)

    --- land-check -> exit 0
    clear: False | refusals: None
    {'change': '001-failafter', 'checks': [{'name': 'It runs', 'command': 'grep -q two README.md', 'passed': True}], 'signals': ['changed since its last review: README.md'], 'excluded': None}
    question clause: its acceptance checks passed as shown, and run again as stacked, committed,
    --- land 001 --by auto -> exit 1
    {'state': 'refused', 'refusals': ["the gate is the person's: changed since its last review: README.md"]}
    init


    README at HEAD: one
    two
    three

### Call 13

Command:
    grep -n '"failed"\|\["failed"\]\|def _land_refused' -A2 plugins/factory/scripts/landing.py | head -60; git diff plugins/factory/scripts/landing.py | grep -n "failed" 
Exit: 0
Output:
    2722:            n: {k: c.get(k) for k in ("pre", "on", "stacked", "landed", "ejected", "failed")}
    2723-            for n, c in state["changes"].items()
    2724-        }
    --
    2754:        if mine.get("failed"):
    2755:            return ejecting(name, mine["failed"], "refusal")
    2756-        head = _landing_commit(tree, name)
    2757-        if head is None:
    --
    3042:    reason = mine.get("fault") or mine.get("failed")
    3043-    if not reason:
    3044-        return factory.emit(
    12:+    (`_accept_state()`, 308 R11), or the change is shipped with its commit failed
    13:+    (`_commit_failed()`, 308 D3), its person's steps (`factory.person_steps()`, never a check),
    25:+    # whose commit failed passed them before ship stamped it (`cmd_land()` refuses it otherwise),
    97:     whose `build` is true, `build_due()`), for failed or skipped cases approved as shown, for the
    181:+    """Whether change `folder` says `stage: shipped` and its landing commit failed
    182:+    (`_commit_failed()`): ship stamped it, so its checks passed before (308 D3)."""
    184:+    return meta.get("stage") == "shipped" and _commit_failed(root, folder)
    187: def _commit_failed(root: Path, folder: Path) -> bool:

### Call 14

Command:
    cat > /tmp/behaviour308r4.8Z9xN3/fail_checks.py <<'EOF'
    import sys
    from pathlib import Path
    wt = Path(sys.argv[1]); scratch = sys.argv[2]
    src = (Path(scratch) / "e2e.py").read_text().split("root, tree, folder = start(\"direct\")")[0]
    exec(src)
    root, tree, folder = start("failchecks")
    t._hook(root, "hook says no")
    pick(cli(tree, "land", "001", "--by", "auto"), "state", "refusals")
    t._hook(root, None)
    p = folder / "checks.md"
    p.write_text(p.read_text().replace("grep -q two", "grep -q absentword"))
    pick(cli(tree, "accept", "001"), "verdict", "refusals")
    check(root)
    pick(cli(tree, "land", "001", "--by", "auto"), "state", "refusals")
    print(git(tree, "log", "--format=%s%n%b", "-1"))
    print(git(tree, "show", "HEAD:.sdlc/work/001-failchecks/build/land-accept.md"))
    EOF
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r4.8Z9xN3/fail_checks.py "$PWD" /tmp/behaviour308r4.8Z9xN3
Exit: 0
Output:
    ACCEPT: FAIL

    ## Attempt 1

    Verdict: PASS
    Build: 9df890179cec9280
    By: precheck

    - It runs: exit 0, passed
        (no output)

    ## Attempt 2

    Verdict: FAIL
    Build: 83321a87d7894260

    - It runs: exit 1, failed
        (no output)

### Call 16

Command:
    sed -n 2360,2395p plugins/factory/scripts/landing.py; PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun tests/test_land.py::test_an_unvouched_pass_is_not_passed tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test
Exit: 0
Output:
            return
        state, mine = named
        if not mine.get("failed") and mine.get("fault_cause") != "refusal":
            return
        mine["failed"] = None
        if mine.get("fault_cause") == "refusal":
            mine["fault"], mine["fault_cause"] = None, None
        write_train(root, state)


    def _stacked_now(root: Path, folder: Path, state: dict, mine: dict) -> None:
        """A stack that finished: the change sits on what it was stacking onto."""
        mine["on"], mine["stacking"] = mine["stacking"], None
        mine["stacked"] = factory._git(root, "rev-parse", "HEAD")
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 12.59s

### Call 17

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun tests/test_land.py::test_an_unvouched_pass_is_not_passed tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 13.87s

