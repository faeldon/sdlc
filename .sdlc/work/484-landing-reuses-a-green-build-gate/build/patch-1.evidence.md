# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cfff2721-1968-4446-a908-b64616e229e8
Task: patch

### Call 1

Command:
    cat tests/test_nothing_local.py && cat .sdlc/work/484-landing-reuses-a-green-build-gate/decisions.md | tail -40
Exit: 0
Output:
    # Decisions

    - [x] R1 (person, revise): the intent was edited: Does -19 Also, have a way to track whether we've reused a build gate. I just want to also track maybe in a later retrospective whether this change actually made an impact. Maybe we should mo
    - [x] D1 (builder round 1, default): Never reuse a round gate that ran with a path outside the change folders untracked (`.sdlc/last-id` aside)? Going ahead with never, unless told otherwise. → settled by the approver: The spec's *Contracts
      - OPTION: never reuse it — keeps 217's guarantee that a check reading `git ls-files` judges the committed change; a change that adds a new file gets no reuse, so the reuse fires less often than the intent's figures assume
      - OPTION: reuse it anyway — the reuse fires for more changes; a check that reads git's index can pass on the round and fail on the landed commit, landing it untested, and 217's test `test_a_train_of_one_whose_commit_fails_the_check_is_eje
      - WHY: R5 requires the existing train-of-one tests to pass unchanged, and the constraint "nothing lands less checked than `check` on its final tree" holds only with this rule
      - REASON: spec
    - [x] D2 (builder round 1, finding): The spec assumes the gate tests a tree. A check that reads git's index (`git ls-files`, `git grep`) sees an untracked new file only once `land` commits it, so a matching tree alone doesn't prove the land
    - [x] D3 (code round 1, default): (the builder's D1/D2 are still open) `reusable_gate()` refuses an attempt that ran with untracked paths outside the change folders. This is an extra condition that R2 doesn't list (`Untracked:` line, D1/D2)
      - OPTION: keep the refusal — preserves 217; the reuse fires less often
      - OPTION: drop it — the reuse fires more often; a check reading the index could pass the round and fail on the landed commit
      - WHY: R5 and the guarantee that nothing lands less checked than `check` rest on the refusal.
      - REASON: spec
    - [x] D4 (security round 1, finding): Once a landing reuses a gate, nothing written into the change's own folder after its last round gate is checked by `check`. That includes review replies, `decisions.md` text from `tell` and the landing'
    - [x] D5 (test round 1, finding): `decisions.md` has D1 (default, never reuse when a path was untracked as the round ran) and D2 (finding, the gate tests a tree but a check reading git's index can differ) still unticked. The untracked case
    - [x] D6 (approver round 1, look): `landing.py: reusable_gate()` and `tests/test_nothing_local.py` (D4) — a reused or `land_rest` landing no longer scans text the person wrote after the last round gate (`tell`, reviews, landing records) for
      - RISK: medium: a home path or private term written by the person after the last round gate could reach the public repo unscanned.
    - [x] D7 (approver round 1, look): `landing.py: _reuse_gate()` and the records ledger (D2, D5, and the security Medium) — a matching forged ledger line plus a round record could land with no check run, and a check that reads git's index can
      - RISK: medium: a builder session that writes to the git common dir could land unchecked code.

### Call 2

Command:
    grep -rn "terms.local\|_placeholders\|def _defused\|HOME_RE\|/Users/" --include=*.py scripts plugins/factory/scripts | grep -v "^tests" | head -40; grep -n "nothing_local\|ALWAYS\|always" tests/round_gate.py | head
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:1427:    run = factory._placeholders(factory._own_folder(told, folder.name), root)
    plugins/factory/scripts/factory.py:4927:    is written through `_placeholders()`, as the other records the change commits, so a refusal
    plugins/factory/scripts/factory.py:4960:    problems = [_placeholders(p, root) for p in problems]
    plugins/factory/scripts/factory.py:6150:def _placeholders(text: str, root: Path) -> str:
    plugins/factory/scripts/factory.py:6223:    (r"/Users/[\w.-]+/", "/Users/<name>/"),
    plugins/factory/scripts/factory.py:6231:TERMS_FILE = Path(".sdlc", "terms.local")
    plugins/factory/scripts/factory.py:6257:def _defused(text: str, root: Path | None = None) -> str:
    plugins/factory/scripts/factory.py:8333:    output = _placeholders(output, root)
    plugins/factory/scripts/factory.py:8335:    python = _placeholders(python_found(child_env()), root)
    plugins/factory/scripts/factory.py:8404:    this machine's (`_placeholders()`): the record is committed with the change. git's answers
    plugins/factory/scripts/factory.py:11309:    quoting it is filed through `_placeholders()`)."""
    plugins/factory/scripts/factory.py:11739:    or can't be read. The reply was filed through `_placeholders()`, and, given `root`, each
    plugins/factory/scripts/factory.py:12318:    # this machine's paths, only the marks (`_placeholders()`), cites its own change's folder by
    plugins/factory/scripts/factory.py:12321:    reply = _host_redacted(_placeholders(_own_folder(reply, folder.name), root), root)
    plugins/factory/scripts/factory.py:12508:    reply = _host_redacted(_placeholders(reply, main), main)
    plugins/factory/scripts/factory.py:13071:        output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
    plugins/factory/scripts/factory.py:13073:    lines += [f"- problem: {_placeholders(str(w), root)}\n" for w in found.get("problems") or []]
    plugins/factory/scripts/factory.py:14111:    reply = _host_redacted(_placeholders(reply, main), main)
    30:# with test files that always run, which catch most of a change to it there, and the landing's
    45:    "tests/test_nothing_local.py": "test_land.py borrows its scan; it runs every round itself",

### Call 3

Command:
    sed -n 6140,6300p plugins/factory/scripts/factory.py; sed -n 20,80p tests/round_gate.py
Exit: 0
Output:
    def left_out(changed: str | None) -> list[str]:
        """The files in `TRIGGERS` none of whose triggers is a line of `changed`, sorted: every one
        when nothing changed, and none when `changed` is None, no `SDLC_CHANGED` at all."""
        if changed is None:
            return []
        paths = set(changed.splitlines())
        return sorted(path for path, triggers in TRIGGERS.items() if paths.isdisjoint(triggers))


    def deselect(items: list, changed: str | None, root: Path) -> tuple[list, list]:
        """`items` split into those a round keeps and those it leaves out, each in its order: a test
        is left out when it takes `tmp_path` and its file, relative to `root`, is `left_out()`."""
        out = set(left_out(changed))
        kept, dropped = [], []
        for item in items:
            path = Path(item.path)
            rel = path.relative_to(root).as_posix() if path.is_relative_to(root) else None
            gone = rel in out and "tmp_path" in item.fixturenames
            (dropped if gone else kept).append(item)
        return kept, dropped

### Call 4

Command:
    sed -n 6300,6325p plugins/factory/scripts/factory.py; grep -rn "forbidden_lines" plugins scripts tests docs AGENTS.md | grep -v "^plugins/factory/scripts/factory.py:6290"
Exit: 0
Output:
            path = folder / rel
            text = path.read_text(encoding="utf-8")
            new = _defused(_own_folder(text, folder.name), root)
            if evidence.evidence_record(folder, path) is not None:
                new = _host_redacted(new, root)
            if new != text:
                path.write_text(new, encoding="utf-8", newline="\n")
                changed.append(rel)
    plugins/factory/scripts/factory.py:6281:def forbidden_lines(folder: Path, root: Path | None = None) -> list[str]:
    plugins/factory/scripts/factory.py:6308:    """Rewrite each line in the change's folder that `forbidden_lines()` names, through
    plugins/factory/scripts/factory.py:6317:    for rel in sorted({line.rsplit(":", 1)[0] for line in forbidden_lines(folder, root)}):
    plugins/factory/scripts/factory.py:6326:    left = forbidden_lines(folder, root)
    plugins/factory/scripts/factory.py:12371:    if task == "approve" and (lines := forbidden_lines(folder, root)):
    tests/test_evidence_record.py:430:    assert factory.forbidden_lines(folder, root) == []
    tests/test_evidence_record.py:2165:    match left in a reply (one filed before the pattern) is named by `forbidden_lines()` before
    tests/test_evidence_record.py:2180:    assert factory.forbidden_lines(folder, root) == []
    tests/test_evidence_record.py:2184:    assert factory.forbidden_lines(folder, root) == [f"build/round-1.md:{line}"]
    tests/test_evidence_record.py:2185:    assert factory.forbidden_lines(folder) == [], "the host's patterns only given root"
    tests/test_factory_gate.py:562:    assert factory.forbidden_lines(folder, tree) == ["notes.md:1"]
    tests/test_factory_gate.py:587:    assert factory.forbidden_lines(folder) == []

### Call 5

Command:
    grep -n "def _gate_step\|def cmd_gate\b\|def cmd_gate(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    8204:def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = False) -> int:
    8388:def cmd_gate(

### Call 6

Command:
    grep -n "^def train_names\|^def _train_gate\|^def _named_gate\|^def reusable_gate\|^def _reuse_gate\|^def _matching_attempt\|^def land_rest_for\|^REUSE_SAID\|^def _bisect\|^def gate_kind" plugins/factory/scripts/landing.py
Exit: 0
Output:
    998:REUSE_SAID = (
    3218:def gate_kind(root: Path, folder: Path) -> str | None:
    3411:def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    4059:def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    4082:def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    4326:def reusable_gate(state: dict, name: str) -> dict | None:
    4364:def _matching_attempt(tree: Path, folder: Path, name: str, stacked: str) -> dict | None:
    4386:def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:
    4404:def _reuse_gate(tree: Path, name: str, stacked: str, found: dict) -> str | None:

### Call 7

Command:
    sed -n 3405,3440p plugins/factory/scripts/landing.py; sed -n 4055,4200p plugins/factory/scripts/landing.py; sed -n 4290,4460p plugins/factory/scripts/landing.py
Exit: 0
Output:
        each file the script didn't write (`factory.vouched()`), as `<change>/<record>`, copied from
        never."""
        builds = state.setdefault("builds", [])
        seen = {(b["change"], b["commit"], b["attempt"]) for b in builds}
        forged = []
        for name in train_live(state):
            tree = trees[name]
            folder = tree / factory.work_rel(tree) / name
            path = factory.land_build_path(folder, factory.land_round(folder) or 1)
            if path.is_file() and not factory.vouched(tree, folder, path):
                forged.append(f"{name}/{path.relative_to(folder).as_posix()}")
                continue
            stacked = state["changes"][name].get("stacked") or ""
            for i, attempt in enumerate((factory.read_gate_file(path) or {"attempts": []})["attempts"],
                                        1):  # fmt: skip
                if not attempt["build"] or not stacked.startswith(attempt["build"]):
                    continue
                if (name, stacked, i) in seen:
                    continue
                seen.add((name, stacked, i))

### Call 8

Command:
    grep -n "LANDING_NAMES" -A6 tests/test_modules.py | head -60; grep -n "Waited\|\"waited\"" plugins/factory/scripts/factory.py | head; grep -n "yield" plugins/factory/scripts/factory.py | grep -i "slot\|waited" | head
Exit: 0
Output:
    439:        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
    440-        pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
    441-        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
    442-        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
    443-        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
    444-        pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
    445-    ],
    --
    561:    test_the_named_code_lives_in_its_module(FACTORY_PY, LANDING_PY, LANDING_NAMES)
    562-
    563-
    564-def test_the_run_state_lives_in_run_state() -> None:
    565-    """171 R1, R7, by its own name: the run's reading lives in `run_state.py`, while `verdicts`
    566-    and the records it writes, which the board's copies are pinned to, stay in `factory.py`."""
    567-    test_the_named_code_lives_in_its_module(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES)
    51:`gate` its attempt to `build/round-<N>.gate.md` (with its `Seconds:` and its slot wait, `Waited:`),
    489:WAITED_RE = re.compile(r"^Waited: (\d+(?:\.\d+)?)\s*$")
    8354:        f"Waited: {waited}\n"
    7213:    in the queue (309) and until the machine reports no memory pressure, and yield the first slot
    7429:            yield taken[0], waited

### Call 9

Command:
    grep -n "def _all_checkouts" -B3 -A15 plugins/factory/scripts/factory.py; grep -n "def work_rel" -A10 plugins/factory/scripts/factory.py; grep -n "STEP_GIT_BOUND" -r tests | head -5
Exit: 0
Output:
    1016-    never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
    1017-    that is the file's text, read in place of this checkout's (`_run_fields()`). The base
    1018-    branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
    1019-    with git_memo():
    1020-        return _load_config(root, text)
    1021-
    1569:def work_rel(root: Path) -> str:
    1570-    """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
    1571-    kept here because this script never imports that one."""
    1572-    return ".sdlc/work"
    1573-
    1574-
    1575-def max_runs(cfg: dict) -> int:
    1576-    """The most agent runs one build can take, at the full depth: the builder, the approver, and
    1577-    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
    1578-    upper bound to show before a person approves the cost, whatever depth the diff turns out to
    1579-    need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers
    tests/test_train.py:1288:    `STEP_GIT_BOUND`. One drive serves all four (416)."""
    tests/test_train.py:1314:    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    tests/test_train.py:5640:STEP_GIT_BOUND = 156

### Call 10

Command:
    grep -n '"defuse"' -A3 plugins/factory/scripts/factory.py; sed -n 12360,12380p plugins/factory/scripts/factory.py; grep -n "defuse" plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Output:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in
        # the folder the change will commit, is said now, not first at the landing's gate.
        if task == "approve" and (lines := forbidden_lines(folder, root)):
            why = f"the folder holds lines the repo's scan refuses: {', '.join(lines[:5])}"
            more = f" and {len(lines) - 5} more" if len(lines) > 5 else ""
            return emit(
                {**out, "problem": why + more + f"; factory.py defuse {folder.name.split('-', 1)[0]}"},
                1,
            )
        return emit(out)


    plugins/factory/README.md:1166:file and line; `factory.py defuse NNN` rewrites it the same way.
    plugins/factory/README.md:1288:draft is committed with the change and copied into its `spec.md`), and `defuse` rewrites a

### Call 11

Command:
    grep -n "def test_a_train_of_one_reuses_its_round_gate\|def test_a_round_scope_reuse_runs_land_rest\|def test_a_red_land_rest_ejects\|def _gated\b\|def _gated(\|def _round_scoped\|def _gate_named\|def test_a_train_of_two_never" tests/test_train.py
Exit: 0
Output:
    4768:def _gated(root: Path, capsys, slug: str = "aa", tracked: bool = True) -> Path:
    4799:def _gate_named(root: Path, capsys) -> tuple[list[dict], dict]:
    4875:def test_a_train_of_one_reuses_its_round_gate(tmp_path, capsys) -> None:
    4908:def test_a_train_of_two_never_reuses_the_tips_round_gate(tmp_path, capsys) -> None:
    4921:def _round_scoped(tmp_path: Path, rest: str | None) -> Path:
    4942:def test_a_round_scope_reuse_runs_land_rest(tmp_path, capsys) -> None:
    4995:def test_a_red_land_rest_ejects_the_change(tmp_path, capsys) -> None:

### Call 12

Command:
    grep -n "^def _gated\|^def _round_scoped\|^def _gate_named\|^def _rewrite_round\|^def _round_tree\|^def _gate_field\|^def _landed_gate_text" tests/test_train.py
Exit: 0
Output:
    4768:def _gated(root: Path, capsys, slug: str = "aa", tracked: bool = True) -> Path:
    4781:def _rewrite_round(tree: Path, old: str, new: str, vouch: bool = True) -> None:
    4793:def _round_tree(tree: Path) -> str:
    4799:def _gate_named(root: Path, capsys) -> tuple[list[dict], dict]:
    4921:def _round_scoped(tmp_path: Path, rest: str | None) -> Path:
    4930:def _gate_field(root: Path, name: str) -> str | None:
    4936:def _landed_gate_text(root: Path, name: str) -> str:

### Call 13

Command:
    sed -n 540,590p tests/test_factory_gate.py
Exit: 0
Output:
    ) -> None:
        """The approver ends a build: a line the scan refuses anywhere in the folder, written by
        hand or filed before the rule, stops the change then, naming the file and line and the
        command that rewrites it, never at the landing's gate."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)
        (folder / "notes.md").write_text("Seen in work/" + "046 first.\n", encoding="utf-8")
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "DECISION: READY\n\n**Why.** Fine.\n")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "approve", None, None)
        assert code == 1 and "notes.md:1" in out["problem"], out
        assert "factory.py defuse 008" in out["problem"] and "046" not in out["problem"]
        assert (folder / "decision.md").is_file()
        code, out = _run(capsys, factory.cmd_defuse, root, "008")
        assert code == 0 and out["changed"] == ["notes.md"] and out["left"] == [], out
        assert (folder / "notes.md").read_text(encoding="utf-8") == "Seen in work/<046> first.\n"
        assert factory.forbidden_lines(folder) == []
        (folder / "decision.md").unlink()
        code, out = _run(capsys, factory.cmd_agent, root, "008", "approve", None, None)
        assert code == 0 and "problem" not in out, out

### Call 14

Command:
    grep -rnlE '/Users/[A-Za-z0-9_.-]+/|/home/[A-Za-z0-9_.-]+/|~/[A-Za-z0-9_-]+/|work/[0-9]{3,}\b[^-]' .sdlc/work/ ; ls .sdlc/work/484-landing-reuses-a-green-build-gate/runs/; cat .gitignore | head -30; ls -a .sdlc/work/484-landing-reuses-a-green-build-gate/ .sdlc/work/484-landing-reuses-a-green-build-gate/runs
Exit: 0
Output:
    .sdlc/work/484-landing-reuses-a-green-build-gate/runs:
    .
    ..
    approver.sessions
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 15

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak_in_the_folder or leak_under_the_tip" 2>&1 | tail -30
Exit: 0
Output:
            root = _repo(tmp_path, check="true")
            aa = _gated(root, capsys, "aa")
            bb = _gated(root, capsys, "bb")
            _leaked(aa)
            _begin(root, capsys)
            readings = drive_train(factory, root, capsys)
    >       assert [r["change"] for r in readings if r["next"] == "eject"] == [aa.name], readings
    E       AssertionError: [{'under_way': True, 'next': 'commit', 'change': '001-aa', 'worktree': '/private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2p.../T/pytest-of-jafaeldon/pytest-2929/popen-gw0/test_a_leak_under_the_tip_ejec0/host/.claude/workt
    E       assert [] == ['001-aa']
    E
    E         Right contains one more item: '001-aa'
    E         Use -v to get more diff

    tests/test_train.py:5059: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[reused]
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[land_rest]
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[check]
    FAILED tests/test_train.py::test_a_leak_under_the_tip_ejects_the_change_that_holds_it
    4 failed in 20.30s

### Call 16

Command:
    sed -n 4076,4086p plugins/factory/scripts/landing.py
Exit: 0
Output:
                return step
            if found["scope"] != "full":
                if rest := land_rest_for(trees[name], state["base"], found):
                    step["rest"] = rest[0]
                return step
            if why := _reuse_gate(trees[name], name, state["changes"][name]["stacked"], found):
                return {"next": "stop", "reason": why}
        return step


    def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if l == "    else:" and lines[i+1] == "      try:")
    end = next(i for i in range(start, len(lines)) if lines[i] == "        busy = parking.busy_of(code, output, cfg, root)")
    out = lines[:start+1]
    for l in lines[start+1:end+1]:
        if l.startswith("      ") and l[6] != " ":  # the 2-space-shifted try/except/else lines
            out.append("        " + l[6:])
        elif l.strip():
            out.append("    " + l)
        else:
            out.append(l)
    out += lines[end+1:]
    p.write_text("\n".join(out), encoding="utf-8", newline="\n")
    EOF
    sed -n 8278,8335p plugins/factory/scripts/factory.py
Exit: 0
Output:
                seconds = round(time.monotonic() - start, 1)
                after = _landing_hashes(root, base)
          except SlotWaitExpired as e:
            # The check never ran, so it changed nothing.
            before = after = {}
            busy = dict(MEMORY_BUSY if isinstance(e, MemoryWaitExpired) else SLOT_BUSY)
          else:
            busy = parking.busy_of(code, output, cfg, root)
        changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
        # Busy only with the tree as the check found it: a check that edited the change and answered
        # busy is a failed attempt, or the next attempt's snapshot would take the edit in unseen.
        if busy and not changed and patch:
            # A patch round never parks: the person reruns it once the resource is free.
            why = f"the check said its resource is busy: rerun gate {ident} --patch once it is free"
            return emit({"change": folder.name, "refusals": [why]}, 1)
        if busy and not changed:
            return parking._gate_busy(root, folder, n, busy, cfg, land)
        verdict = "PASS" if code == 0 and not changed else "FAIL"
        # Checked again after the slot wait and the run, before the earlier record is read: one
        # rewritten by hand meanwhile would be vouched along with this attempt.

### Call 18

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if l == "    else:" and lines[i+1] == "      try:")
    end = next(i for i in range(start, len(lines)) if lines[i] == "        busy = parking.busy_of(code, output, cfg, root)")
    out = lines[:start+1]
    for l in lines[start+1:end+1]:
        if l.startswith("      ") and l[6] != " ":
            out.append("  " + l)
        elif l.strip():
            out.append("    " + l)
        else:
            out.append(l)
    out += lines[end+1:]
    p.write_text("\n".join(out), encoding="utf-8", newline="\n")
    EOF
    sed -n 8281,8325p plugins/factory/scripts/factory.py
Exit: 0
Output:
                        code, output = done.returncode, done.stdout + done.stderr
                        exit_text = str(code)
                    except subprocess.TimeoutExpired as e:
                        # A timeout's partial output is bytes even in text mode.
                        partial = [o.decode("utf-8", "replace") if isinstance(o, bytes) else o or "" for
                                   o in (e.stdout, e.stderr)]  # fmt: skip
                        code, output = None, "".join(partial) + f"\ntimed out after {GATE_TIMEOUT}s"
                        exit_text = "timeout"
                    except OSError as e:
                        code, output, exit_text = None, f"didn't run: {e}", "didn't run"
                    seconds = round(time.monotonic() - start, 1)
                    after = _landing_hashes(root, base)
            except SlotWaitExpired as e:
                # The check never ran, so it changed nothing.
                before = after = {}
                busy = dict(MEMORY_BUSY if isinstance(e, MemoryWaitExpired) else SLOT_BUSY)
            else:
                busy = parking.busy_of(code, output, cfg, root)
        changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
        # Busy only with the tree as the check found it: a check that edited the change and answered

### Call 19

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak_in_the_folder or leak_under_the_tip" 2>&1 | tail -30
Exit: 0
Output:
    E               001-aa/notes.md:1
    E             rewrite them (factory.py defuse <id> rewrites the shapes), then land again
    E
    E       assert ('001-aa/notes.md:' in 'GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: echo full-ran\nBuild: 7a8e3b01dcd50707\nExit: leak\nPython: /op...rms.local):\n      001-aa/notes.md:1\n    rewrite them (factory.py defuse <id> re
    E
    E         '-ran' is contained here:
    E            echo full-ran
    E         ?           ++++
    E           Build: 7a8e3b01dcd50707
    E           Exit: leak
    E           Python: /opt/homebrew/anaconda3/bin/python...
    E
    E         ...Full output truncated (9 lines hidden), use '-vv' to show)

    tests/test_train.py:5044: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[reused]
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[land_rest]
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[check]
    3 failed, 1 passed in 10.58s

### Call 20

Command:
    sed -n 8250,8282p plugins/factory/scripts/factory.py
Exit: 0
Output:
            found = landing.reusable_gate(named[0], folder.name) if named else None
            if ran := landing.land_rest_for(root, base, found):
                # 484 R4: what the round check left out, on the tree it passed, told the same paths.
                (command, extra), scope = ran, "land_rest"
                rest = {
                    "from": f"{found['from']} attempt {found['attempt']}, tree {found['tree'][:16]}"
                }
            path = (land_build_path if build else land_gate_path)(folder, n)
            if why := _unvouched_refusal(root, folder, path):
                return emit({"change": folder.name, "refusals": [why]}, 1)
            built = landed_build(root)
            # Before the tree is hashed, so the gate finds it as the record leaves it. The slow gate
            # is a step of its own (470), and in a train the changes under this one show it too.
            _record_land(root, folder, "build" if build else "gate")
            landing.train_gating(root, folder, "build" if build else "gate")
            # 484 D6: the folders close pushes, scanned at every landing gate, whatever it runs.
            leaks = [] if build else landing.leak_lines(root, folder)
        elif not patch:
            n = build_round(folder)
            if n == 0:

### Call 21

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak_in_the_folder or leak_under_the_tip" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 40.54s

### Call 22

Command:
    grep -n '"reusable_gate",\|"land_rest_for",' tests/test_modules.py; grep -n "def test.*git_calls\|STEP_GIT_BOUND\b" tests/test_train.py | head
Exit: 0
Output:
    195:    "reusable_gate",
    196:    "land_rest_for",
    1288:    `STEP_GIT_BOUND`. One drive serves all four (416)."""
    1314:    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    5697:STEP_GIT_BOUND = 156

### Call 23

Command:
    sed -n 1280,1316p tests/test_train.py
Exit: 0
Output:
            def step(*args, **kwargs):
                start = len(calls)
                try:
                    return real(*args, **kwargs)
                finally:
                    counted.append(len(calls) - start)

            monkeypatch.setattr(owner, name, step)

        wrap(factory.landing, "cmd_land")
        wrap(factory.landing, "cmd_land_close")
        wrap(factory, "cmd_gate")
        readings = drive_train(factory, root, capsys, strict=True)
        assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
        read = sum(end - start for start, end in spans)
        assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
        assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
        steps = [(r["next"], r.get("change")) for r in readings]
        gates = [c for step, c in steps if step == "gate"]

### Call 24

Command:
    sed -n 1268,1280p tests/test_train.py | grep -n "def "
Exit: 0
Output:
    11:def test_a_green_train_of_three_gates_once(tmp_path, capsys, monkeypatch) -> None:

### Call 25

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "green_train_of_three_gates_once" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .                                                                        [100%]
    1 passed in 7.18s

### Call 26

Command:
    grep -n "land_rest" plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md AGENTS.md | head -20
Exit: 0
Output:
    plugins/factory/README.md:333:  branch's `[commands] land_rest` runs what it left out, told the same paths (`Scope:
    plugins/factory/README.md:334:  land_rest`). Without `land_rest`, a round check's gate is never reused. The loop says `train:
    docs/REFERENCE.md:32:land_rest = "make rest"                     # what round_check leaves out, for a reused landing gate
    docs/REFERENCE.md:511:reused and nothing runs, or, where the round ran `round_check`, `commands.land_rest` runs in
    docs/REFERENCE.md:512:`check`'s place, told the same `SDLC_CHANGED` (checked by digest) and `SDLC_FORK`. `land_rest` is
    docs/REFERENCE.md:513:your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    docs/REFERENCE.md:515:`round_check` and `land_rest`, passed on its tree as it lands. `commands.build` is the slow
    docs/REFERENCE.md:2158:`seconds`, the median seconds of the landing gate attempts that ran, `check`'s and `land_rest`'s
    docs/REFERENCE.md:2160:`check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a median it needs is
    docs/REFERENCE.md:2449:passed on the tree that lands, and nothing ran), `rest` (`commands.land_rest` ran what its round
    plugins/factory/skills/land/SKILL.md:297:  `commands.land_rest`, what the round left out, in `check`'s place (`Scope: land_rest`). The
    AGENTS.md:403:whose round gate passed on the tree that lands, or run as `[commands] land_rest`, what its round

### Call 27

Command:
    sed -n 322,340p plugins/factory/README.md; echo ----; sed -n 500,520p docs/REFERENCE.md; echo ----; sed -n 290,302p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    `round_check` and `land_rest`, passed on its tree as it lands. `commands.build` is the slow
    gate, run when a changed path matches `build_when`. A factory landing reuses its own earlier green
    build when a patch round's paths, amended in, are all that changed since and touch no
    `build_when` or `[review] sensitive` path, on the same base with the same changes; `check` always
    runs. `commands.scan` looks for drift across the
    whole repo: `/sdlc:health` runs it,
    ----
      a train of one included, on the commit that lands, before any reviewer reads any change,
      recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`.
      A red tip is bisected by prefix, at most ⌈log₂ n⌉ more gates, until the change at fault is
      found. A change alone on the base whose round gate passed on the tree that lands, but for the
      register and its own folder, is never named for `check`: the train reuses that gate itself
      (`Exit: reused`, nothing run) and its reading says `gate_reused`, or, where the round ran
      `round_check`, names `gate` with `rest`, and `gate <NNN> --land` runs the base branch's
      `commands.land_rest`, what the round left out, in `check`'s place (`Scope: land_rest`). The
      change's commit then says how it was gated, `gate=` on its `Sdlc-Landed:` line.
    - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
      stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
      path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
      sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in

### Call 28

Command:
    grep -n "^#" .sdlc/work/484-landing-reuses-a-green-build-gate/plan.md; tail -15 .sdlc/work/484-landing-reuses-a-green-build-gate/plan.md
Exit: 0
Output:
    17:## Files to change
    52:## Work order
    68:## Tests
    95:## Departures from the plan, as built
    132:## Rollback
      `Untracked: <n>`, the paths outside the change folders and the id counter that were untracked
      as it ran (`factory._unseen_paths()`), and `reusable_gate()` never reuses one with any. Without
      this, R5's existing train-of-one tests would not pass unchanged. A change that adds a new file
      is gated in full.

    ## Rollback

    `git revert` undoes the code. What it leaves behind:

    - `Worktree:`/`Changed:` lines in committed gate records, which older readers skip.
    - `gate=` fields on landed commits' `Sdlc-Landed` lines, which `parse_trailers()` reads as an
      extra field that no older reader uses.
    - Records-ledger lines in the git common dir, which vouch for records only by their hash.

    None needs undoing.

### Call 29

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_train.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_train.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted

### Call 30

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak or reusable_gate or round_gate or round_scope or land_rest or gate_was_reused or commit_fails_the_check or green_train_of_three or no_check_says"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................                                                  [100%]
    23 passed in 47.94s

### Call 31

Command:
    sed -n 334,347p plugins/factory/README.md
Exit: 0
Output:
      land_rest`). Without `land_rest`, a round check's gate is never reused. The loop says `train:
      gate reused from round-<N> on <change>`, and the change's `runs/land-train.md` a `REUSED GATE:`
      line. Its commit's `Sdlc-Landed:` line says how it was gated, `gate=full|reused|rest|train|none`,
      for the retrospective's `gated` figures. Every landing gate, a reused or `land_rest` one too,
      first scans the folder of each change it covers, in its own worktree, for what the repo's leak
      scan refuses (a home path, a change cited by its bare number, a term in the main checkout's
      `.sdlc/terms.local`): a hit is a red gate with nothing run (`Exit: leak`), naming each file and
      line, never the text, and `factory.py defuse NNN` rewrites them. A red gate, or one that
      changes the tree, starts no reviewer: the builder fixes it, at most twice a round, and a third
      red gate stops the change for you. Light runs are gated like full ones. The gate's command
      can't be changed by the change, but the script it runs (a `check.sh`) is in the change's tree: list it in
      `[review] sensitive` to have an edit to it reviewed at the full depth and named at ship.
    - **Records the script vouches for.** Before it writes a gate, build or accept record
      (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,

### Call 32

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_skills.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 47%]
    ........................................................................ [ 57%]
    ........................................................................ [ 66%]
    ........................................................................ [ 76%]
    ........................................................................ [ 85%]
    ........................................................................ [ 95%]
    ...................................                                      [100%]
    755 passed in 27.10s

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 484
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: cfff2721-1968-4446-a908-b64616e229e8
Task: patch-mend
Replaced: 444057943eef1ade

### Call 1

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak_in_the_folder or leak_under_the_tip"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 9.96s

### Call 2

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "green_train_of_three_gates_once"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .                                                                        [100%]
    1 passed in 6.56s

