# Evidence: build/round-6.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 72dc614f-dd68-426b-99c3-3032d0598488
Task: build

### Call 1

Command:
    cat .sdlc/work/308-ready-wait-cleared/decision-2.md | head -50 && git status --short | head -40 && grep -n "_shipped_uncommitted\|settled\|def accept_build\|def _commit_failed\|def land_parts\|def _accept_state" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    scripts/factory_records.py:89:# The mark `factory.py decisions` ticks a default with when the approver settled it: never the
    scripts/factory_records.py:91:SETTLED = " → settled by the approver: "
    scripts/factory_records.py:508:    and default (`assumed`) decisions, its count of decision lines (a default the approver settled
    scripts/factory_records.py:589:    line: superseded, settled, decided or autopilot's. Empty with no ledger. Never raises."""
    scripts/factory_records.py:841:    the defaults still open and those the approver settled, and the script gate's red attempts
    scripts/factory_records.py:884:        "defaults_settled": sum(1 for e in defaults if SETTLED in e.group(5)),
    scripts/factory_records.py:922:        ("kept", "changed", "confirmed", "settled", "superseded", "open", "autopilot"), 0
    scripts/factory_records.py:938:                else "settled" if SETTLED in text
    scripts/retro.py:76:OVERTURNED = "an approver's settled call the person overturned"
    scripts/retro.py:97:        "needs": "a ledger mark the person's answer writes when it overturns an approver's settled "
    scripts/retro.py:1066:            "settled": get("defaults", "settled"),
    scripts/retro.py:2330:        f"{kept['changed']}, confirmed {kept['confirmed']}, settled {kept['settled']}.",
    scripts/metrics.py:40:line), `defaults_open=` (those still unticked) and `defaults_settled=` (those the approver
    scripts/metrics.py:41:settled, never the person's word; absent from a change closed before it was counted, never 0).
    scripts/metrics.py:1551:        if "defaults_settled" in factory:
    scripts/metrics.py:1552:            out["defaults_settled"] = factory["defaults_settled"]
    scripts/sdlc.py:2278:    # id is settled before anything in git can claim one, by the change's GitHub issue or by the
    scripts/sdlc.py:5325:    `skills/ship/conflict.md`. `.sdlc/last-id` is settled by the script, never the agent. Never a
    scripts/sdlc.py:5387:            # Only `.sdlc/last-id` conflicted, and it is settled: go on.
    scripts/sdlc.py:6474:# commit before it, the change's own, holds the intent.md whose `impact:` ship settled. `release`

### Call 2

Command:
    sed -n 7760,7810p plugins/factory/scripts/factory.py && sed -n 1335,1360p plugins/factory/scripts/landing.py && sed -n 1795,1830p plugins/factory/scripts/landing.py && sed -n 540,575p plugins/factory/scripts/landing.py && grep -n "landed_build\|def build_digest\|def change_digest" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
            or (
                _shipped_uncommitted(where, folder)
                and _accept_state(where, folder, settled=True) == "PASS"
            )
        )  # fmt: skip
        return {
            "checks": [{"name": c["name"], "command": c["command"], "passed": passed}
                       for c in checks],
            "person": factory.person_steps(folder),
            "cases": _cases_part(root or folder.parents[2], folder, scope) if scope else {},
            "undone": undone,
            "assumed": [{"id": d["id"], "text": d["text"],
                         "default": d["options"][0]["option"] if d["options"] else None,
                         "reason": confirms.get(d["id"])} for d in ledger
                        if d["open"] and d["kind"] == "default"],
            "settled": [{"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger
    4519:def landed_build(root: Path) -> str:
    5255:        built = landed_build(root)
    7780:    changes the identity it records; after, its commit (`landed_build()`)."""
    7783:        return landed_build(root)

### Call 3

Command:
    grep -n "def _tree_hashes" -A30 plugins/factory/scripts/factory.py && grep -n "def _base\b\|def _base(" -A15 plugins/factory/scripts/factory.py && grep -n "landing\.\|_landing\b\|def _landing" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    136:    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py or
    3829:      stops nothing: it waits for the landing.
    4852:# The loops' markers this process was started with (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`),
    4862:    for name in (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV):
    5094:    This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
    5099:    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV)
    5225:    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
    5248:        if n == 0 and landing.train_names(root, folder) is not None:
    5720:# A train change's place in its train and every gate it took part in (`landing.train_record()`),
    5752:# landing. `ROUND:` is the landing round, `MOVES:` the base branch's moves followed so far,
    6837:        state = landing.land_verdict(root, folder, cfg, land_round(folder))
    6887:        named = landing.train_names(root, folder)
    6934:        named = landing.train_names(root, folder)
    6937:        cleared = landing.checks_clearance(root, folder, named[1])
    6961:        state = landing.land_verdict(root, folder, cfg, n)
    6979:        state = landing.land_verdict(root, folder, cfg, n)
    7000:        if said[2:3] == [landing.REPLAYED]:
    7048:    if named and stacked_on and current_branch(root) in landing.train_live(named):
    7169:    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None
    7446:# never imported, and only for landing. The batch's one gate passes itself when no change in it

### Call 4

Command:
    grep -n "def _changed_paths" -A30 plugins/factory/scripts/factory.py && grep -n "def cmd_ship" -A80 scripts/sdlc.py | grep -n "write_text\|git\b\|_git(\|add\|stamp" | head -30
Exit: 0
Output:
    1126-    cfg: dict,
    1127-    rounds: list[dict],
    1128-    starts: list[int] = (),
    1129-    tier: int | None = None,
    7:4365-    add: list[str] | tuple[str, ...] = (),
    12:4370-    ones included, and each untracked path `add` names, but never one `leave` names. Any other
    13:4371-    untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246).
    29:4387-        print(f"⚠  {path.name} has no intent.md — nothing to stamp", file=sys.stderr)
    40:4398-            "approved, and re-run. Not stamping.",
    49:4407-            "after the rerun. Ask the person again. Not stamping.",
    55:4413-        print(f"⚠  --through {through}: not a finding id like F5. Not stamping.", file=sys.stderr)
    61:4419-            f"asked over {through}. Show it and ask again. Not stamping.",
    71:4429-            "fresh review ran: add `Fresh review: ran`, or `Fresh review: skipped, <why>`, to its "
    72:4430-            "note and re-run. Not stamping.",
    142:9370-    (`<status> <path>`, a rename `R <old> → <new>`), and the stamp line for change `folder`, cut to
    157:9385-    lines.append(f"{folder}/ stamped shipped")
    181:9409-        trunk = load_config(main_root(root))[0]["git"]["base"]
    182:9410-        print(f"⚠  no merge base with {trunk!r}: is this a git checkout?", file=sys.stderr)
    195:9423-    arg("id", help="the 3-digit id, e.g. 025"),
    200:9428-    arg("--nits", action="store_true", help="nits are added or retired"),

### Call 5

Command:
    sed -n 4359,4520p scripts/sdlc.py
Exit: 0
Output:
        for idea, lines in seeds.items():
            if len(lines) > 1:
                print(
                    f"⚠  {work_rel(root)}/{ideas.name} has {len(lines)} entries named "
                    f"{entry_ref(idea)[1]!r} (lines "
                    f"{', '.join(str(n + 1) for n in lines)}): delete the one this change built by "
                    "hand, or retitle one, and re-run. Not stamping.",
                    file=sys.stderr,
                )
                return 1
        tree = Path(_git(path, "rev-parse", "--show-toplevel") or checkout_of(path))
        staged = (_git(tree, "diff", "--cached", "--name-only", "-z") or "").split("\0")
        dirty = _dirty_paths(tree)
        unmatched = [p for p in leave if p not in dirty]
        if unmatched:
            print(
                f"⚠  --leave {', '.join(unmatched)}: not a path the checkout has uncommitted, so "
                "whatever it meant would be staged. Name it as `git status --porcelain` does, from "
                "the checkout's root, and re-run. Not stamping.",
                file=sys.stderr,

### Call 6

Command:
    sed -n 4520,4580p scripts/sdlc.py && grep -n "^STATE_FILES" -A4 scripts/sdlc.py
Exit: 0
Output:
            return 1

        stamp = date.today().isoformat()
        stamped, unplaced = stamp_shipped(intent.read_text(encoding="utf-8"), stamp)
        if unplaced:
            print(
                f"⚠  {path.name}/intent.md: couldn't find {', '.join(unplaced)} — not stamping. "
                "Fix the frontmatter and re-run.",
                file=sys.stderr,
            )
            return 1
        _tick_confirmed(path, ledger, list(confirmed))
        intent.write_text(stamped, encoding="utf-8", newline="\n")
        # The ship is done: its marker goes, so the card reads the stamp alone (245 R5).
        if marker := _ship_marker_path(root, path.name):
    4801:STATE_FILES = (LAST_ID,)
    4802-
    4803-
    4804-def dropped_reason(text: str) -> str:
    4805-    """The `## Dropped` section of an intent's text; "" when it has none, or only prompts."""

### Call 7

Command:
    grep -n "_shipped_uncommitted\|_commit_failed\|accept_build" plugins/factory/scripts/*.py scripts/*.py tests/*.py | grep -v "def " && grep -n "refused commit\|commit_failed\|rerun_commits\|unedited\|shipped_uncommitted" tests/test_land.py tests/test_train.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1715:    elif _commit_failed(root, folder):
    plugins/factory/scripts/landing.py:1804:    (`_commit_failed()`): ship stamped it, so its checks passed before (308 D3)."""
    plugins/factory/scripts/landing.py:1806:    return meta.get("stage") == "shipped" and _commit_failed(root, folder)
    plugins/factory/scripts/run_state.py:132:    as it stands (`factory.accept_build()`). Read from files and git alone, running nothing."""
    plugins/factory/scripts/run_state.py:138:    build = factory.accept_build(root, folder)
    plugins/factory/scripts/factory.py:7808:    build = accept_build(root, folder)
    tests/test_factory_loop.py:271:    build = factory.accept_build(root, folder)
    tests/test_factory_loop.py:279:        text.replace("Build: " + build, "Build: " + factory.accept_build(root, folder))
    tests/test_land.py:355:        _forge(folder / record, "ACCEPT", factory.accept_build(tree, folder))
    tests/test_land.py:1315:    """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the
    tests/test_land.py:1895:    build = factory.accept_build(tree, folder)
    tests/test_land.py:1904:    assert factory.accept_build(tree, folder) == build, "the record is outside what it records"
    tests/test_land.py:1951:    at_build = factory.accept_build(tree, folder)
    tests/test_land.py:1956:    assert factory.accept_build(tree, folder) == at_build
    tests/test_land.py:1959:    assert factory.accept_build(tree, folder) == factory.landed_build(tree)
    tests/test_land.py:1977:    assert attempts[-1]["build"] == factory.accept_build(tree, folder)
    tests/test_land.py:1999:    assert attempt["verdict"] is None and attempt["build"] == factory.accept_build(tree, folder)
    tests/test_land.py:2316:        _forge(folder / rel, "ACCEPT", factory.accept_build(tree, folder))
    tests/test_land.py:1278:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    tests/test_land.py:1315:    """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the

### Call 8

Command:
    sed -n 1940,1965p tests/test_land.py && grep -n "D3\|by=auto\|auto.*rerun\|rerun.*auto" tests/test_land.py | head -30
Exit: 0
Output:
    @needs_uv
    def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
        """308 R7: every check on the read-only list: run through `sdlc.py accept`, the attempt
        recorded and vouched on the build as it stands; no landing step or landing time written,
    146:    assert message.rstrip().endswith("Refs #8\nSdlc-Landed: by=auto")
    243:        assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    297:    assert "Sdlc-Landed: by=auto" in landed, "the resolution and its review amended in"
    639:    "- [x] D3 (code round 1, default): Trim logs? → settled by the approver: spec R2\n"
    646:    bare), beside a settled D3 and an open blocking D4."""
    672:    assert "Sdlc-Landed: by=auto" not in _git(tree, "log", "-1", "--format=%B")
    1861:    """R15: the gate's rule is the script's at the close too. A change committed `by=auto` whose
    2138:    """308 D3: a change whose acceptance checks passed on the build as it stands carries no
    2157:def test_an_auto_landing_with_passed_checks_commits_on_rerun(tmp_path, capsys) -> None:
    2158:    """308 D3, round 3: an `auto` landing whose checks passed on the build, its commit refused
    2159:    after ship stamped it, commits on its rerun as `by=auto`: the checks it passed before ship
    2174:    assert message.splitlines()[-1] == "Sdlc-Landed: by=auto", message
    2199:    """308 D3, round 3: a `PASS` in a `build/land-accept.md` the script didn't write marks no
    4385:    verdict, and `land --close` refuses a commit that landed by=auto."""

### Call 9

Command:
    sed -n 2100,2240p tests/test_land.py
Exit: 0
Output:
                  "held": CHECKS.replace("true", "touch x")}.get(how, CHECKS)  # fmt: skip
        tree, folder = _at_build(root, how, checks)
        assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
        if how == "stale":
            (tree / "README.md").write_text("changed since\n", encoding="utf-8")
        elif how == "edited":
            (folder / "checks.md").write_text(CHECKS.replace("true", "true && true"), "utf-8")
        _staged(folder, "test")
        pre, _ = factory.landing._preflight(folder, tree)
        parts = factory.landing.land_parts(folder, pre, tree)
        assert parts["checks"] and not any(c["passed"] for c in parts["checks"])
        assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
        asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
        assert "its acceptance checks run as shown, and again as stacked" in asked
        assert "accept" in factory.landing._land_readiness(tree, folder, "person")["before"]


    def _ledger_rows(tree: Path) -> list[dict]:
        common = Path(_git(tree, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        path = common / factory.RECORDS_LEDGER

### Call 10

Command:
    grep -n "def _staged" -A15 tests/test_land.py
Exit: 0
Output:
    1926:def _staged(folder: Path, stage: str) -> None:
    1927-    """The change moved to `stage`, as `factory.py stage` leaves its intent."""
    1928-    intent = folder / "intent.md"
    1929-    text = intent.read_text(encoding="utf-8")
    1930-    now = next(ln for ln in text.splitlines() if ln.startswith("stage: "))
    1931-    intent.write_text(text.replace(now, f"stage: {stage}", 1), encoding="utf-8")
    1932-
    1933-
    1934-def _at_build(root: Path, slug: str, checks: str | None = CHECKS) -> tuple[Path, Path]:
    1935-    """A change whose decision is in, still at `stage: build`, with `checks` as its `checks.md`."""
    1936-    tree = _ready(root, slug, f"{slug}'s one")
    1937-    folder = _folder(tree)
    1938-    _staged(folder, "build")
    1939-    if checks is not None:
    1940-        (folder / "checks.md").write_text(checks, encoding="utf-8")
    1941-    return tree, folder

### Call 11

Command:
    uv run --group dev pytest -q tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed
Exit: 1
Output:
            `clear`, and `auto` is refused."""
            root = _repo(tmp_path)
            tree, folder = _at_build(root, "reedited")
            assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
            _staged(folder, "test")
            _hook(root, "hook says no")
            assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[0] == 1
            _hook(root, None)
            (folder / "checks.md").write_text(CHECKS.replace("true", "false"), encoding="utf-8")
            pre, _ = factory.landing._preflight(folder, tree)
            parts = factory.landing.land_parts(folder, pre, tree)
    >       assert parts["checks"] and not any(c["passed"] for c in parts["checks"]), parts["checks"]
    E       AssertionError: [{'name': 'It runs', 'command': 'false', 'passed': True}]
    E       assert ([{'name': 'It runs', 'command': 'false', 'passed': True}] and not True)
    E        +  where True = any(<generator object test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed.<locals>.<genexpr> at 0x1094564d0>)

    tests/test_land.py:2212: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed
    1 failed in 3.14s

### Call 12

Command:
    sed -n 505,516p plugins/factory/scripts/landing.py && sed -n 1795,1803p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
        """What the batch's yes approves for change `folder`, each part empty when it has none: its
        acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
        (`_accept_state()`, 308 R11), or the change is shipped with its commit failed
        (`_commit_failed()`, 308 D3), its person's steps (`factory.person_steps()`, never a check),
        its skills' cases with the cap, its undone notes, each with its whole text
        (`note_items()`) and the disposition the approver proposed for its first line or its whole
        text (a seed titled by the note's first sentence when none was; a bug with what the question
        shows of it), its assumed decisions (the open defaults, each with what the build assumed, its
            return f"the commit failed: {e}"
        return None


    def _shipped_uncommitted(root: Path, folder: Path) -> bool:
        """Whether change `folder` says `stage: shipped` and its landing commit failed
        (`_commit_failed()`): ship stamped it, so its checks passed before (308 D3)."""
        meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        return meta.get("stage") == "shipped" and _commit_failed(root, folder)

### Call 13

Command:
    python3 - <<'EOF'
    import re
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace("""    (`_accept_state()`, 308 R11), or the change is shipped with its commit failed
        (`_commit_failed()`, 308 D3), its person's steps""","""    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its person's steps""",1)
    s=s.replace('''def _shipped_uncommitted(root: Path, folder: Path) -> bool:
        """Whether change `folder` says `stage: shipped` and its landing commit failed
        (`_commit_failed()`): ship stamped it, so its checks passed before (308 D3)."""
        meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        return meta.get("stage") == "shipped" and _commit_failed(root, folder)


    ''','',1)
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "_shipped_uncommitted" -r plugins scripts tests docs AGENTS.md; sed -n 508,512p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
        """What the batch's yes approves for change `folder`, each part empty when it has none: its
        acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
        (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its person's steps (`factory.person_steps()`, never a check),
        its skills' cases with the cap, its undone notes, each with its whole text

### Call 14

Command:
    grep -n "^def _git" -A8 tests/test_land.py | head -12
Exit: 0
Output:
    51:def _git(root: Path, *args: str) -> str:
    52-    out = subprocess.run(
    53-        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    54-    )
    55-    return out.stdout.strip()
    56-
    57-
    58-def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    59-    code = fn(*args, **kwargs)

### Call 15

Command:
    uv run --group dev pytest -q tests/test_land.py -k "refused_commit or commits_on_rerun or pass_recorded_at_build or passed_checks or checks_passed or stale_precheck or unvouched or precheck or commit_failed" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....................                                                     [100%]
    20 passed, 145 deselected in 29.07s

### Call 16

Command:
    grep -n -i "refused commit\|commit failed\|commit was refused\|before ship stamped\|whose commit failed" docs/REFERENCE.md plugins/factory/README.md AGENTS.md plugins/factory/skills/land/SKILL.md .sdlc/work/308-ready-wait-cleared/plan.md | head -20
Exit: 0
Output:
    .sdlc/work/308-ready-wait-cleared/plan.md:79:    commit failed (`_shipped_uncommitted()`), whose checks passed before ship stamped it, so an
    .sdlc/work/308-ready-wait-cleared/plan.md:82:    refused commit leaves the checks unpassed (R12).

### Call 17

Command:
    sed -n 65,95p .sdlc/work/308-ready-wait-cleared/plan.md; grep -n "accept_build" .sdlc/work/308-ready-wait-cleared/plan.md
Exit: 0
Output:
        check `passed` only on a vouched accept record, and also for a change shipped whose landing
        commit failed (`_shipped_uncommitted()`), whose checks passed before ship stamped it, so an
        `auto` landing's rerun commits. Round 5: that shipped case holds only while the latest
        attempt is still `PASS` (`_accept_state(..., settled=True)`), so a failed `accept` after the
        refused commit leaves the checks unpassed (R12).
    11. **Docs (R13)**, then the gate through `factory.py check 308`.

    ## Tests

    - R1: `test_ready_split_parts_sum_to_ready_wait` (`tests/test_metrics.py`).
    - R2: `test_lead_trailer_writes_the_split_after_ready_wait`; existing `Sdlc-Lead` tests unchanged.
    - R3: `test_close_splits_a_factory_changes_ready_wait`, `test_no_split_without_events_or_by_hand`
      (`tests/test_archive.py`), calling `closing._lead_line()` with events.
    - R4: `test_train_begin_and_end_are_logged` (`tests/test_train.py`); `TRAIN_LOG` and
      `READY_WAITS` pinned as shared names (`tests/test_modules.py`).
    - R5: `test_ready_causes_share_only_changes_with_the_split` (`tests/test_retro.py`).
    - R6: `test_a_pass_recorded_at_build_is_current_at_test` (`tests/test_land.py`).
    - R7: `test_precheck_runs_read_only_checks_and_marks_no_landing`,
    29:- `plugins/factory/scripts/factory.py`: `TRAIN_LOG`, `READY_WAITS`; `accept_build()` hashes at
    68:5. **A build-time record stays current (R6).** `accept_build()`.

### Call 18

Command:
    python3 - <<'EOF'
    p='.sdlc/work/308-ready-wait-cleared/plan.md'
    s=open(p).read()
    old="""    refused commit leaves the checks unpassed (R12).
    """
    new="""    refused commit leaves the checks unpassed (R12). Round 6 (decision-2, a new approach):
        that branch and `_shipped_uncommitted()` are gone. Instead `accept_build()` keeps giving the
        uncommitted digest while ship has stamped the change and `landing._commit_failed()` holds,
        so a refused commit's `PASS` is matched on the build and `checks.md` as they stand, like any
        other: ship writes only inside the change's folder, which the digest leaves out, so an
        unedited rerun still matches and commits `by=auto`, and an edit since leaves the checks
        unpassed with no `accept` run.
    """
    assert old in s
    s=s.replace(old,new,1)
    old2="- R6: `test_a_pass_recorded_at_build_is_current_at_test` (`tests/test_land.py`)."
    assert old2 in s
    s=s.replace(old2, old2[:-1]+"; round 6:\n  `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed`, and\n  `test_an_auto_landing_with_passed_checks_commits_on_rerun` still green.",1)
    open(p,'w',newline="\n").write(s)
    EOF
    sed -n 25,32p .sdlc/work/308-ready-wait-cleared/plan.md
Exit: 0
Output:
      common dir from core's `sdlc._ledger_dir(main)`, `read_gate_attempts()` of the branch's
      `build/gate.md`), and
      `_lead_line()` passes it to `lead_trailer()` for a factory change with a ready mark and events.
    - `scripts/retro.py`: `lead_view()` adds `ready_causes`; `_lead_text()` one sentence.
    - `plugins/factory/scripts/factory.py`: `TRAIN_LOG`, `READY_WAITS`; `accept_build()` hashes at
      `stage: build` too; `cmd_accept()`'s run-and-record body moved into `_accept_attempt()` and
      `_write_accept()` (which also writes a held attempt, `Held: <why>`, and `precheck`'s
      `PRECHECK_BY` line, so `factory_records.landing_accepts()` leaves its attempts out of the

### Call 19

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (121 > 100)
       --> plugins/factory/scripts/landing.py:512:101
        |
    510 |     acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
    511 |     (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its person's steps
    512 |     (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes, each with its whole text
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^
    513 |     (`note_items()`) and the disposition the approver proposed for its first line or its whole
    514 |     text (a seed titled by the note's first sentence when none was; a bug with what the question
        |

    Found 1 error.

### Call 20

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (119 > 100)
       --> plugins/factory/scripts/landing.py:513:101
        |
    511 |     (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its person's steps
    512 |     (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
    513 |     each with its whole text (`note_items()`) and the disposition the approver proposed for its first line or its whole
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    514 |     text (a seed titled by the note's first sentence when none was; a bug with what the question
    515 |     shows of it), its assumed decisions (the open defaults, each with what the build assumed, its
        |

    Found 1 error.

### Call 21

Command:
    sed -n 508,525p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
        """What the batch's yes approves for change `folder`, each part empty when it has none: its
        acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
        (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its person's steps
        (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
        each with its whole text (`note_items()`) and the disposition the approver proposed for its first line or its whole
        text (a seed titled by the note's first sentence when none was; a bug with what the question
        shows of it), its assumed decisions (the open defaults, each with what the build assumed, its
        first `- OPTION:`, and the approver's `- CONFIRM:` reason, each None when it has none), the
        defaults the approver settled,
        each with its reason, never among those to confirm, the `How to recover:` lines its commit
        will carry, and,
        read from its worktree `root` with `cfg`, the agents' nits to file as `[nit]` entries
        (`nit_findings()`'s `file`, with the line the question shows of each); and for an ESCALATE,
        how each of its reasons was cleared (`escalation_lines()`)."""
        proposed, recover = read_proposals(folder)
        notes = note_items(folder)
        undone = []

### Call 22

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old="""    each with its whole text (`note_items()`) and the disposition the approver proposed for its first line or its whole
        text (a seed titled by the note's first sentence when none was; a bug with what the question
        shows of it), its assumed decisions"""
    new="""    each with its whole text (`note_items()`) and the disposition the approver proposed for its
        first line or its whole text (a seed titled by the note's first sentence when none was; a bug
        with what the question shows of it), its assumed decisions"""
    assert old in s
    open(p,'w',newline="\n").write(s.replace(old,new,1))
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (120 > 100)
       --> plugins/factory/scripts/landing.py:515:101
        |
    513 |     each with its whole text (`note_items()`) and the disposition the approver proposed for its
    514 |     first line or its whole text (a seed titled by the note's first sentence when none was; a bug
    515 |     with what the question shows of it), its assumed decisions (the open defaults, each with what the build assumed, its
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^
    516 |     first `- OPTION:`, and the approver's `- CONFIRM:` reason, each None when it has none), the
    517 |     defaults the approver settled,
        |

    Found 1 error.

### Call 23

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old="""    with what the question shows of it), its assumed decisions (the open defaults, each with what the build assumed, its
        first `- OPTION:`, and the approver's `- CONFIRM:` reason, each None when it has none), the
        defaults the approver settled,
        each with its reason,"""
    new="""    with what the question shows of it), its assumed decisions (the open defaults, each with what
        the build assumed, its first `- OPTION:`, and the approver's `- CONFIRM:` reason, each None
        when it has none), the defaults the approver settled, each with its reason,"""
    assert old in s
    open(p,'w',newline="\n").write(s.replace(old,new,1))
    EOF
    sed -n 509,523p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """What the batch's yes approves for change `folder`, each part empty when it has none: its
        acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
        (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its person's steps
        (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
        each with its whole text (`note_items()`) and the disposition the approver proposed for its
        first line or its whole text (a seed titled by the note's first sentence when none was; a bug
        with what the question shows of it), its assumed decisions (the open defaults, each with what
        the build assumed, its first `- OPTION:`, and the approver's `- CONFIRM:` reason, each None
        when it has none), the defaults the approver settled, each with its reason, never among those to confirm, the `How to recover:` lines its commit
        will carry, and,
        read from its worktree `root` with `cfg`, the agents' nits to file as `[nit]` entries
        (`nit_findings()`'s `file`, with the line the question shows of each); and for an ESCALATE,
        how each of its reasons was cleared (`escalation_lines()`)."""
        proposed, recover = read_proposals(folder)
        notes = note_items(folder)

### Call 24

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old="""    when it has none), the defaults the approver settled, each with its reason, never among those to confirm, the `How to recover:` lines its commit
        will carry, and,
        read from its worktree `root` with `cfg`, the agents' nits to file as `[nit]` entries
        (`nit_findings()`'s `file`, with the line the question shows of each); and for an ESCALATE,
        how each of its reasons was cleared (`escalation_lines()`)."""
    new="""    when it has none), the defaults the approver settled, each with its reason, never among those
        to confirm, the `How to recover:` lines its commit will carry, and, read from its worktree
        `root` with `cfg`, the agents' nits to file as `[nit]` entries (`nit_findings()`'s `file`,
        with the line the question shows of each); and for an ESCALATE, how each of its reasons was
        cleared (`escalation_lines()`)."""
    assert old in s
    open(p,'w',newline="\n").write(s.replace(old,new,1))
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 25

Command:
    uv run --group dev pytest -q tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun tests/test_land.py::test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_land.py::test_a_landing_whose_commit_failed_commits_on_rerun
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed in 12.76s

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_factory_loop.py tests/test_train.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 34%]
    ........................................................................ [ 45%]
    ........................................................................ [ 56%]
    ........................................................................ [ 68%]
    ........................................................................ [ 79%]
    ...........................F............................................ [ 91%]
    .................................................
    Command did not complete within its 600s timeout and was moved to the background (ID: b9hn6tpj8). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/72dc614f-

### Call 27

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/72dc614f-dd68-426b-99c3-3032d0598488/tasks/b9hn6tpj8.output; for i in $(seq 60); do grep -q "passed\|failed" "$F" && grep -qE "[0-9]+ (passed|failed)" "$F" && break; sleep 5; done; grep -E "FAILED|passed|failed|Error" "$F" | tail -20
Exit: 0
Output:
    E       AssertionError: factory.py calls these in landing.py; they should stay: ['_commit_failed']
    E       assert not ['_commit_failed']
    tests/test_modules.py:500: AssertionError
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    1 failed, 630 passed, 1 skipped in 704.37s (0:11:44)

### Call 28

Command:
    sed -n 440,505p tests/test_modules.py
Exit: 0
Output:
        ]
        assert assigned == ["factory = None"], assigned


    @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    def test_the_line_between_script_and_module_holds(
        script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    ) -> None:
        """R3: a function moves when it is a named entry or only moved code calls it. One the script
        reaches in the module that isn't named should have stayed; one in the script that only the
        module calls should have moved."""
        script_tree, module_tree = _tree(script), _tree(module)
        module_functions = set(_functions(module_tree))
        stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
        assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
        called_by_module = _reached(module_tree, binding)
        called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
        should_move = []
        for name, node in _functions(script_tree).items():
            if name not in called_by_module or name in called_beside:

### Call 29

Command:
    grep -rn "_commit_failed" plugins scripts tests docs AGENTS.md | grep -v "^plugins/factory/scripts/landing.py:.*def "
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1417:    if stage == "test" or (stage == "shipped" and _commit_failed(root, folder)):
    plugins/factory/scripts/landing.py:1608:        and not _commit_failed(root, folder)
    plugins/factory/scripts/landing.py:1663:    landing_ = meta.get("stage") == "test" or _commit_failed(root, folder)
    plugins/factory/scripts/landing.py:1710:    elif _commit_failed(root, folder):
    plugins/factory/scripts/factory.py:7781:    whose commit failed (`landing._commit_failed()`) keeps the digest: ship writes only in its
    plugins/factory/scripts/factory.py:7785:    uncommitted = stage == "shipped" and landing._commit_failed(root, folder)
    tests/test_land.py:1278:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    tests/test_land.py:1315:    """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the

### Call 30

Command:
    python3 - <<'EOF'
    import re
    lp='plugins/factory/scripts/landing.py'; fp='plugins/factory/scripts/factory.py'
    s=open(lp).read()
    start=s.index("def _commit_failed(root: Path, folder: Path) -> bool:")
    end=s.index("\ndef ", start+10)
    func=s[start:end].rstrip()+"\n"
    s=s[:start]+s[end+1:].lstrip("\n")
    # ensure two blank lines before next def: s[:start] ends with "\n\n\n"? check
    s=re.sub(r"(?<![\w.])_commit_failed\(", "factory._commit_failed(", s)
    open(lp,'w',newline="\n").write(s)
    func=func.replace("factory.","")
    f=open(fp).read()
    f=f.replace("landing._commit_failed(","_commit_failed(")
    f=f.replace("(`landing._commit_failed()`)","(`_commit_failed()`)")
    anchor="def accept_build(root: Path, folder: Path) -> str:"
    f=f.replace(anchor, func+"\n\n"+anchor,1)
    open(fp,'w',newline="\n").write(f)
    print(func)
    EOF
    grep -n "_commit_failed" plugins/factory/scripts/*.py; grep -n "LANDED\b\|^LANDED" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
        """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
        no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
        committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
        if f"\n{LANDED}: " in "\n" + (_git(root, "log", "-1", "--format=%B") or ""):
            return False
        rel = (folder / "intent.md").relative_to(root).as_posix()
        return (
            frontmatter(_git(root, "show", f"HEAD:{rel}") or "").get("stage")
            != "shipped"
        )

    plugins/factory/scripts/factory.py:7776:def _commit_failed(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/factory.py:7794:    whose commit failed (`_commit_failed()`) keeps the digest: ship writes only in its
    plugins/factory/scripts/factory.py:7798:    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    plugins/factory/scripts/landing.py:1417:    if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
    plugins/factory/scripts/landing.py:1608:        and not factory._commit_failed(root, folder)
    plugins/factory/scripts/landing.py:1663:    landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    plugins/factory/scripts/landing.py:1710:    elif factory._commit_failed(root, folder):
    7470:LANDED = "Sdlc-Landed"
    7780:    if f"\n{LANDED}: " in "\n" + (_git(root, "log", "-1", "--format=%B") or ""):

### Call 31

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py && uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && git diff -U2 plugins/factory/scripts/landing.py | grep -n "_status_entries" -B12 | head -30
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    210--    """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
    211--    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    212--    committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
    213--    if f"\n{factory.LANDED}: " in "\n" + (factory._git(root, "log", "-1", "--format=%B") or ""):
    214--        return False
    215--    rel = (folder / "intent.md").relative_to(root).as_posix()
    216--    return (
    217--        factory.frontmatter(factory._git(root, "show", f"HEAD:{rel}") or "").get("stage")
    218--        != "shipped"
    219--    )
    220--
    221--
    222: def _status_entries(root: Path) -> list[tuple[str, str]] | None:
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 32

Command:
    python3 - <<'EOF'
    p='.sdlc/work/308-ready-wait-cleared/plan.md'
    s=open(p).read()
    old="    uncommitted digest while ship has stamped the change and `landing._commit_failed()` holds,"
    new="    uncommitted digest while ship has stamped the change and `_commit_failed()` holds (moved\n    from `landing.py` into `factory.py`, since both now call it: `tests/test_modules.py`),"
    assert old in s
    open(p,'w',newline="\n").write(s.replace(old,new,1))
    EOF
    uv run --group dev pytest -q tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 74%]
    .........................                                                [100%]
    97 passed in 26.14s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun tests/test_land.py::test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_land.py::test_a_landing_whose_commit_failed_commits_on_rerun
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed in 17.53s

### Call 34

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

## Run 2

Session: 72dc614f-dd68-426b-99c3-3032d0598488
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 74%]
    .........................                                                [100%]
    97 passed in 9.08s

