# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 219ec282-6a41-4760-865b-de7eb89e4d47
Task: build

### Call 1

Command:
    ls .sdlc/work/303-held-build-continues .sdlc/work/303-held-build-continues/build && cat .sdlc/work/303-held-build-continues/decisions.md && git status --short
Exit: 0
Output:
      - OPTION: add "unless something changed since your yes" — never overpromises; a longer line on every released hold, and it still doesn't say what changed
      - WHY: the person isn't stuck, since the build shows why before it asks, and nothing starts unapproved
    - [x] D7 (approver round 2, look): tests/test_factory.py: test_the_run_fields_are_the_run_start_names — its docstring says `hold` takes `start`'s digest, but nothing asserts it. The other successful approving holds the reviewers read run wi
    - [x] D8 (approver round 2, look): reconsider the approach — Answer D4 first, then add the one missing assertion by hand, with no new model, requirement rewrite or change of approach. → decided: seen
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_train.py
    ?? .sdlc/work/303-held-build-continues/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/303-held-build-continues/.sdlc/work/303-held-build-continues && cat decision-1.md build/round-3.restart.md && cat build/round-2.md | head -80 && grep -n "D5\|void\|spend" build/round-2.md plan.md | head -30
Exit: 0
Output:
    $ uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_registry.py tests/test_defaults.py tests/test_nothing_l
    $ uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_train.py
    $ uv run --group dev ruff format tests/test_board.py tests/test_land.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .

    I fixed the round 2 gate failure. I haven't rerun the whole suite; the gate's next run will.

    **What failed:** `tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`. My round 1 test `test_the_build_skill_waits_out_a_hold_in_the_open` in `tests/test_factory.py` took a `tmp_path` fixture it never used.

    **The fix:** I removed the argument. Nothing else changed, and `plan.md` and `notes.md` are as they were.

    **What I ran:** `tests/test_suite_shape.py` with that one test passed (3 tests). `ruff check` and `ruff format --check` on `tests/test_factory.py` are clean.

    No new decisions this round.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_factory.py::test_the_build_skill_waits_out_a_hold_in_the_open && uv run --group dev ruff check tests/test_factory.py && uv run --group dev ruff format --check tests/test_fa

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/303-held-build-continues && cat .sdlc/work/303-held-build-continues/plan.md; cat .sdlc/work/303-held-build-continues/notes.md; grep -n "def cmd_hold\|def release_state\|def hold_wait\|def _run_fields\|def run_digest\|RELEASED\|def held_question\|def read_held\|def _held" plugins/factory/scripts/factory.py
Exit: 0
Output:
      Worth a line in `run_digest()`'s docstring if it ever matters.
    - [ ] `released_by()` runs `_start_out()` for each approving held change on every close. That is
      cheap for a few holds. A train closing many changes with many holds open would repeat it.
    - [ ] AGENTS.md's factory paragraph could name the approving hold beside autopilot as a second
      deferred approval. The spec leaves this open, so this change doesn't edit it.

    - [ ] test: tests/test_factory.py: R2/R5 don't pin that `_run_fields()` reads the run the question names. The unit test hashes a hand-made dict, and every other expected digest is computed with `_run_fields()` itself, so dropping or hardcod
    1493:def run_digest(start: dict, check: str | None, sensitive: list[str]) -> str:
    1502:def _run_fields(root: Path, tier: int | None) -> dict:
    1631:def held_question(
    1818:RELEASED_RE = re.compile(r"^RELEASED: (\S+)\s*$")
    1861:                       ("released", RELEASED_RE)):  # fmt: skip
    1876:    if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
    2257:def release_state(root: Path, folder: Path, start: dict) -> dict | None:
    2261:    `RELEASED:`), every id it waits on reads `closed`, no change the yes didn't see waits (`start`
    5572:    `RELEASED: <UTC stamp>`, vouched before it is written, only when `release_state()` says it
    5586:    text = (text if text.endswith("\n") else text + "\n") + f"RELEASED: {stamp}\n"
    5602:def hold_wait(root: Path, ident: str) -> int:
    5639:def cmd_hold(
    5657:    `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses otherwise, naming

### Call 4

Command:
    sed -n 1800,1900p plugins/factory/scripts/factory.py && sed -n 2250,2330p plugins/factory/scripts/factory.py && sed -n 5550,5800p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _scaffold(text: str) -> bool:
        """Whether `text` is still a scaffold, as `sdlc.py`'s `is_unfilled()` reads one."""
        return len(PROMPT_RE.findall(text)) >= UNFILLED_THRESHOLD


    def cmd_write_spec(root: Path, ident: str, by: str | None = None) -> int:
        """Copy `runs/spec-draft.md` into `spec.md`, byte for byte, once the person said yes, or, with
        `by` `autopilot`, once its run's yes did (216 R11), only in a live run's children (R2). Refused,
        writing nothing, with no draft, for a change that isn't a Tier 2 at `stage: plan`, or once
        `spec.md` is no longer its scaffold, so a person's text is never written over."""
        if why := by_refusal(root, by):
            return emit({"refusals": [why]}, 1)
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        draft, spec = folder / SPEC_DRAFT, folder / "spec.md"
        refusals = []
        if not draft.is_file():
            refusals.append(f"no {SPEC_DRAFT.as_posix()}: run agent --task spec first")

### Call 5

Command:
    grep -n "R5\|R6\|R7\|R10\b\|R10\.\|spent\|spend" .sdlc/work/303-held-build-continues/spec.md | head -40; grep -n "released\|--release\|hold " plugins/factory/skills/build/SKILL.md | head -60
Exit: 0
Output:
    186:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --release && \
    190:`hold <NNN> --release` adds `RELEASED:` to `runs/held.md`, so one yes starts one run, and
    193:`released.approves` `spec`, run Step 1's spec-writer, and show its draft and ask Step 2's question
    195:changes> landed; starting the run the hold approved`, show the change and the run as Step 1 does,
    197:`released.starts` false,** show each of `released.why`, naming the change, then go on as below,
    355:nit, go straight to S4: its question offers the hold first, which opens the change with no spec,
    356:held at `stage: plan`, and the spec is drafted when the hold is released, on that day's base, so
    370:Tier 2 asked with no spec draft, whose question offers the hold alone), and refusals (no draft, a
    381:the spec is drafted once the hold is released), and that nothing exists yet but the seed folder.
    444:Step 3's hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
    483:change stays a Tier 2 at `stage: plan`, and its spec is drafted once the hold is released. Then,
    487:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>
    493:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
    512:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --wait
    515:It reads what the hold waits on every half minute and writes nothing. It returns once none is
    516:open, the hold is gone, or the change has moved on, or after nearly two hours with the hold still
    517:waiting, and prints `start`'s `released`. When it exits, read that `released` first. When its
    518:`why` still says `still waits on`, and names nothing else, the hold is only still waiting: run
    519:`hold <NNN> --wait` again, the same way, with no Step 0, no `fresh` and no question. Otherwise
    520:run Step 0 again for this change: its `released` says whether the run starts with no question,

### Call 6

Command:
    sed -n 165,215p plugins/factory/skills/build/SKILL.md; sed -n 80,92p .sdlc/work/303-held-build-continues/spec.md
Exit: 0
Output:
    builds on current code. It is a write before this skill's WAIT, by a named exception to
    confirm-before-writing, as ship's `base` is: it moves only the change's own branch, never stashes,
    merges the base or forces, and prints the command that undoes it. Its `state`: `current`,
    `fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; `held` for a run
    that stopped part way at `stage: build`, or one upgraded to Tier 2 at any stage, which moves
    nothing, since its rounds were gated and reviewed on
    the base they had and landing rebases and gates it again; or `refused`, with the worktree as it
    was. A conflict git can't settle is aborted and refused, naming its files: the person resolves it
    **Who starts it.** The supervisor, the person's own build-skill session, starts it, as it already waits out a park with `park --wait`. After an approving hold it runs `hold <NNN> --wait` in the background. That command polls `dep_states()`

    If the supervisor's session has ended, nothing is waiting. The landing then reports the release (R8, R11), and `/sdlc:status` and the board name `/sdlc-factory:build NNN` as starting with no question (R9). That command takes the same `relea

    **When it stops instead.** Each of the intent's stops has its own check:

    - `fresh` refuses: the existing refusal, shown and stopped, after `--release` has spent the yes, so the next `/sdlc-factory:build` asks.
    - The run changed: the digest differs.
    - A wait was dropped: `dep_states()` says `dropped`.
    - An unknown id, a new wait, an unvouched record or a spent record: each its own `why`.

    In each of these the skill shows `why` and asks `start`'s question as it stands, which offers a new hold where something still waits.

### Call 7

Command:
    grep -n 'released\|release_state' plugins/factory/scripts/factory.py | sed -n 1,80p; grep -n "def record_closes" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    4679-    if not path.is_file() or vouched(root, folder, path):
    4680-        return None
    4681-    rel = path.relative_to(folder).as_posix()
    4682-    return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
    4683-            "was run")  # fmt: skip
    4684-
    4685-
    4686-def landed_build(root: Path) -> str:
    4687-    """The change as a landing gates it: its commit, rebased onto the base branch."""
    4688-    return (_git(root, "rev-parse", "HEAD") or "")[:16]
    4689-
    4690-
    4691-# The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
    4692-# run at `stage: test` it clears the approver's `gate` reasons, while its last attempt is a PASS on
    4693-# the build as it stands. Copies of `sdlc.py`'s `HAND_GATE`, `_hand_paths()`, `_hand_digests()`,
    4694-# `_hand_hash()` and `hand_build()`, pinned to them by `tests/test_hand_gate.py`; the record reads
    4695-# through `read_gate_file()`. Never a round's: `verdicts` and the gate history never read it.
    4696-HAND_GATE = Path("build") / "gate.md"
    4697-
    4698-

### Call 8

Command:
    sed -n 2370,2420p plugins/factory/scripts/factory.py; grep -n "start <NNN>\|start --for\|factory.py start" plugins/factory/skills/*/SKILL.md | head
Exit: 0
Output:
            # A register id: the seed form, which opens no change before the yes (261 R4).
            return cmd_seed_start(root, args.id, args.purpose)
        return cmd_start(root, args.id, args.purpose)


    def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
        """A reply's answer line, `(index, match)`, or None: its first line when that matches;
        otherwise the first line that does, when every line that matches names the same answer, the
        prose before it kept where it stands; otherwise (none, or lines that disagree) no answer. The
        one reader of a verdict or a decision: `board.py` and `sdlc.py` read with copies, pinned by
        a shared table of cases (`tests/fixtures/opening-cases.json`)."""
        if lines and (m := regex.match(lines[0])):
            return 0, m
        found = [(i, m) for i, line in enumerate(lines) if (m := regex.match(line))]
    plugins/factory/skills/build/SKILL.md:11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
    plugins/factory/skills/build/SKILL.md:86:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build
    plugins/factory/skills/build/SKILL.md:363:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <id> --for build
    plugins/factory/skills/build/SKILL.md:574:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
    plugins/factory/skills/spec/SKILL.md:11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
    plugins/factory/skills/spec/SKILL.md:33:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for spec

### Call 9

Command:
    grep -rn '"start"\|cmd_start(' plugins/factory/scripts/*.py | grep -v "def cmd_start" | head; grep -n "def test_a_release_is_spent_once\|def test_a_released_hold_starts_only_when_nothing_changed\|def test_the_run_fields_are_the_run_start_names" tests/test_factory.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:224:    "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
    plugins/factory/scripts/factory.py:2400:    "start",
    plugins/factory/scripts/factory.py:2409:    return cmd_start(root, args.id, args.purpose)
    plugins/factory/scripts/factory.py:2638:        r["start"] = r["round"] in starts
    plugins/factory/scripts/factory.py:2865:        items.append({"id": m.group(3), "start": i, "end": j, "prefix": m.group(1),
    plugins/factory/scripts/factory.py:2881:    lines[item["start"] : item["end"]] = [moved]
    plugins/factory/scripts/autopilot.py:79:PLACES = ("waiting", "spec", "start", "building", "ready", "landed", "held")
    plugins/factory/scripts/autopilot.py:93:    "start": (("stage", "{num}", "build"),),
    plugins/factory/scripts/autopilot.py:725:    if mine["place"] in ("spec", "start"):
    plugins/factory/scripts/autopilot.py:1506:                mine["place"] = "spec" if mine["tier"] == 2 else "start"
    974:def test_a_released_hold_starts_only_when_nothing_changed(tmp_path, capsys, case) -> None:
    1023:def test_a_release_is_spent_once(tmp_path, capsys) -> None:
    1216:def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:

### Call 10

Command:
    sed -n 6990,7180p tests/test_factory.py; sed -n 7400,7475p tests/test_factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    sed -n 880,1070p tests/test_factory.py; sed -n 1210,1275p tests/test_factory.py
Exit: 0
Output:
            assert state["starts"] is False, key
            assert "a restart, an upgrade or a reask under way" in " | ".join(state["why"]), key
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace(
            "stage: design", "stage: build"), encoding="utf-8", newline="\n")  # fmt: skip
        files = _files(folder)
        code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, True)
        assert code == 1 and _files(folder) == files, out
        assert any("past where a hold stands" in r for r in out["refusals"]), out


    @pytest.mark.portable
    def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:
        """303 R10, round 1: the wait gets the two hours its bound assumes, its return is read before
        Step 0 so a hold still waiting is waited on again with no question, and the report says the
        run starts by itself only while the session stays open."""
        skill = _flat("plugins/factory/skills/build/SKILL.md")
        assert "`timeout: 7200000`" in skill
        assert "with no Step 0, no `fresh` and no question" in skill
        assert "only while this session stays open" in skill

### Call 12

Command:
    python3 - <<'EOF'
    p='tests/test_factory.py'
    s=open(p).read()
    old='''    _write(root / ".sdlc" / "config.toml", '[review]\\nsensitive = ["docs/"]\\n')
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "a run of its own")'''
    new='''    gate = '[commands]\\ncheck = "make check"\\n'
        _write(root / ".sdlc" / "config.toml", gate + '[review]\\nsensitive = ["docs/"]\\n')
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "a run of its own")'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    assert run == factory.run_digest(fields, None, ["docs/"])
        _write(root / ".sdlc" / "config.toml", '[review]\\nsensitive = ["scripts/"]\\n')'''
    new='''    assert run == factory.run_digest(fields, "make check", ["docs/"])
        code, held = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", run)
        assert code == 0 and held["approves"] == "build", held
        _write(root / ".sdlc" / "config.toml", gate + '[review]\\nsensitive = ["scripts/"]\\n')'''
    assert s.count(old)==1; s=s.replace(old,new)
    s=s.replace('''    run `start` names, key for key; `start`'s `hold.run` is taken by `hold`, and is another digest
        once the base branch's `[review] sensitive` list changes."""''','''    run `start` names, key for key; `start`'s `hold.run`, with a gate and a sensitive list, is taken
        by `hold`, and is another digest, which `hold` refuses, once the base branch's
        `[review] sensitive` list changes."""''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory.py::test_the_run_fields_are_the_run_start_names
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 2.99s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_factory.py::test_the_run_fields_are_the_run_start_names 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Output:
                assert fields[key] == out[key], key
            assert (fields["mode"], fields["rounds"], fields["ui"]["serve"]) == (
            assert fields["models_at"]["full"]["builder"] == "sonnet", fields["models_at"]
            assert run == factory.run_digest(fields, "make check", ["docs/"])
    >       assert code == 0 and held["approves"] == "build", held

### Call 14

Command:
    grep -n "^def _waits\|^def _approved\|^def _run(" -A14 tests/test_factory.py | head -60
Exit: 0
Output:
    101-    _open(root, "288-open-one")
    102-    _open(root, "028-near-id")
    103-    _open(root, "289-shipped-one", stage="shipped")
    104-    _open(root, "290-closed-one")
    --
    521:def _approved(tmp_path: Path, capsys, on: str = "288", stage: str = "design") -> tuple:
    522-    """`_held_tree()` held on `on` by the hold `start` offered, its run approved: the host, the
    523-    change's checkout and folder, and `start`'s `hold`."""
    524-    tree = _held_tree(tmp_path, depends=f"[{on}]", stage=stage)
    525-    hold = _waits(capsys, tree)["hold"]
    526-    code, out = _run(capsys, factory.cmd_hold, tree, "008", on, hold["approves"], hold["run"])
    527-    assert code == 0, out
    528-    return tmp_path / "host", tree, tree / ".sdlc" / "work" / "008-reopen-drafts", hold
    529-
    530-
    531-def test_an_approving_hold_records_its_run_and_is_vouched(tmp_path, capsys, monkeypatch) -> None:
    532-    """303 R3: `hold --approves --run` writes `HELD:`, `SINCE:`, `APPROVES:` and `RUN:`, vouched
    533-    by the records ledger; a rerun with the same ids, approval and run changes no byte; without
    534-    `--approves` the record is 291's two lines."""
    535-    root, tree, folder, hold = _approved(tmp_path, capsys)

### Call 15

Command:
    python3 - <<'EOF'
    p='tests/test_factory.py'
    s=open(p).read()
    anchor='''def _pauses(monkeypatch, then=None, most: int = 3) -> list[float]:'''
    new='''def test_a_stop_that_asks_spends_the_yes(tmp_path, capsys, monkeypatch) -> None:
        """303 D5: a `start` whose approving hold stops, so the skill asks its question, spends the
        yes (`RELEASED:`, vouched, named as `released.voided`): once the cause clears, the next
        `start` approves nothing, so the later answer wins. A hold that starts is left to
        `--release`, and under autopilot `start` writes nothing."""
        root, tree, folder, _ = _approved(tmp_path, capsys)
        _close(root, "288-open-one")
        record = folder / "runs" / "held.md"
        text = record.read_text(encoding="utf-8")
        assert _waits(capsys, tree)["released"]["starts"] is True
        assert record.read_text(encoding="utf-8") == text, "a hold that starts is --release's"
        _write(root / ".sdlc" / "factory.toml", "rounds = 2\\n")
        _git(root, "commit", "-qm", "fewer rounds")
        monkeypatch.setattr(factory, "autopilot_running", lambda _root: True)
        assert _waits(capsys, tree)["released"]["starts"] is False
        assert record.read_text(encoding="utf-8") == text, "autopilot's start writes nothing"
        monkeypatch.undo()
        state = _waits(capsys, tree)["released"]
        assert state["starts"] is False and state["voided"], state
        assert record.read_text(encoding="utf-8") == text + f"RELEASED: {state['voided']}\\n"
        assert factory.vouched(tree, folder, record) and factory.held_approves(folder) is None
        _git(root, "rm", "-q", ".sdlc/factory.toml")
        _git(root, "commit", "-qm", "rounds as they were")
        assert _waits(capsys, tree)["released"] is None, "the cause cleared, and nothing starts"


    '''
    assert s.count(anchor)==1; s=s.replace(anchor,new+anchor)
    open(p,'w').write(s)
    EOF
    grep -n 'factory.toml' tests/test_factory.py | sed -n 1,5p; uv run --group dev pytest -q tests/test_factory.py::test_a_stop_that_asks_spends_the_yes 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Output:
    989:        _write(root / ".sdlc" / "factory.toml", "rounds = 2\n")
    1056:    _write(root / ".sdlc" / "factory.toml", "rounds = 2\n")
    1066:    _git(root, "rm", "-q", ".sdlc/factory.toml")
    1248:    _write(root / ".sdlc" / "factory.toml", BASE_FACTORY)
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-3294/test_a_stop_that_asks_spends_t0/host', 'commit', '-qm', 'fewer rounds']' returne
    1 failed in 2.56s

### Call 16

Command:
    python3 - <<'EOF'
    p='tests/test_factory.py'
    s=open(p).read()
    old='''    _write(root / ".sdlc" / "factory.toml", "rounds = 2\\n")
        _git(root, "commit", "-qm", "fewer rounds")
        monkeypatch'''
    new='''    _write(root / ".sdlc" / "factory.toml", "rounds = 2\\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "fewer rounds")
        monkeypatch'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory.py::test_a_stop_that_asks_spends_the_yes 2>&1 | grep -E "^E|^>|passed|failed" | head
Exit: 0
Output:
    >       assert state["starts"] is False and state["voided"], state
    E       KeyError: 'voided'
    1 failed in 3.32s

### Call 17

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    out, folder = _start_out(root, ident, purpose)
        if not out["refusals"]:
    '''
    new='''    out, folder = _start_out(root, ident, purpose)
        released = out.get("released")
        if released and not released["starts"] and not out["refusals"] and not autopilot_running(root):
            # A stop that asks spends the yes (303 D5): the answer to the question it asks wins.
            try:
                released["voided"] = spend_hold(root, folder)
            except OSError as e:
                out["refusals"].append(f"couldn't spend the hold's yes before asking again: {e}")
        if not out["refusals"]:
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    """Whether a factory step may start on this change now, and what it will run with
        (`_start_out()`); with none refused, what the change closes, recorded in the ledger."""'''
    new='''    """Whether a factory step may start on this change now, and what it will run with
        (`_start_out()`); with none refused, what the change closes, recorded in the ledger. An
        approving hold that doesn't start (`released.starts` false) leads to the question, so its yes
        is spent first (`spend_hold()`, 303 D5), its stamp `released.voided`: whatever the person
        answers now is the answer, and a cause that clears later starts nothing. Never under
        autopilot, which asks nothing."""'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    text = held_record(folder)["text"]
        stamp = _stamp_of(_clock())
        text = (text if text.endswith("\\n") else text + "\\n") + f"RELEASED: {stamp}\\n"
        path = folder / HELD
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            why = f"couldn't vouch for {HELD.as_posix()}, so wrote nothing: {e}"
            return emit({**out, "refusals": [why]}, 1)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return emit'''
    new='''    try:
            stamp = spend_hold(root, folder)
        except OSError as e:
            why = f"couldn't vouch for {HELD.as_posix()}, so wrote nothing: {e}"
            return emit({**out, "refusals": [why]}, 1)
        return emit'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''def hold_release(root: Path, ident: str) -> int:'''
    new='''def spend_hold(root: Path, folder: Path) -> str:
        """Spend the approving hold in `folder`: `RELEASED: <UTC stamp>` added to `runs/held.md`,
        vouched before it is written, so the record approves nothing again; the stamp. Raises OSError,
        writing nothing, when the ledger can't vouch for it. `hold --release` spends it on its run,
        and `start` on the question a stop asks (303 D5)."""
        text = held_record(folder)["text"]
        stamp = _stamp_of(_clock())
        text = (text if text.endswith("\\n") else text + "\\n") + f"RELEASED: {stamp}\\n"
        path = folder / HELD
        _vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return stamp


    def hold_release(root: Path, ident: str) -> int:'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory.py::test_a_stop_that_asks_spends_the_yes 2>&1 | grep -E "^E|^>|passed|failed" | head
Exit: 0
Output:
    1 passed in 3.71s

### Call 18

Command:
    grep -n "RELEASED" plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    plugins/factory/README.md:62:`released`, and with `released.starts` the skill runs `hold <NNN> --release` (its `RELEASED:`
    plugins/factory/README.md:572:                                vouched, and RELEASED: once hold --release spent it;
    plugins/factory/skills/build/SKILL.md:190:`hold <NNN> --release` adds `RELEASED:` to `runs/held.md`, so one yes starts one run, and

### Call 19

Command:
    sed -n 56,70p plugins/factory/README.md; sed -n 566,576p plugins/factory/README.md
Exit: 0
Output:
    `released`, and with `released.starts` the skill runs `hold <NNN> --release` (its `RELEASED:`
    line: one yes, one run), `fresh`, and the builder, asking nothing. A seed held with no spec
    (`yes, draft the spec once <numbers> land`) approves only its spec-writer, and its draft is still
    shown and asked. A released hold stops and asks instead, naming why, when `fresh` refuses, when
    the base branch's factory config or gate changed since the yes (the digest differs), when a change
    it waited on was dropped, or when a new wait has appeared. `hold until <numbers> land, then ask
    me`, typed, holds without approving, as a hold made before 303 reads. A landing that closes the
    last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`), and
    `/sdlc:status` and the board show what the change waits on, and name `/sdlc-factory:build NNN`
      runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
                                    deadline and the attempts: a busy host's park, vouched as a gate
                                    record is, removed by the next attempt that isn't busy
      runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; for a hold
                                    whose yes approved the run, APPROVES: build or spec, RUN: its
                                    digest and SEEN: the overlaps the yes was told the train absorbs,
                                    vouched, and RELEASED: once hold --release spent it;
                                    written by hold, read by start, the landing, status and the board
                                    at plan or design
      build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
                                    opened round land-<n>, so the fix's own new files are told from

### Call 20

Command:
    python3 - <<'EOF'
    import re
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''it waited on was dropped, or when a new wait has appeared. `hold until'''
    new='''it waited on was dropped, or when a new wait has appeared; `start` spends the yes before that
    question (`released.voided`), so its answer is the one that counts, and a cause that clears later
    starts nothing. `hold until'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''                                vouched, and RELEASED: once hold --release spent it;'''
    new='''                                vouched, and RELEASED: once hold --release spent it,
                                    or start did before a stop's question;'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    old='''`released.starts` false,** show each of `released.why`, naming the change, then go on as below,
    and ask `start`'s question.'''
    new='''`released.starts` false,** show each of `released.why`, naming the change, then go on as below,
    and ask `start`'s question. `start` has spent the earlier yes (`released.voided`, its stamp), so
    say so: this answer is the one that counts, and a no leaves nothing approved.'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 50,75p plugins/factory/README.md | cut -c1-101 | awk 'length>100'
Exit: 0
Output:
    (Bash completed with no output)

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_factory.py'
    s=open(p).read()
    old='''    assert "only while this session stays open" in skill
    '''
    new='''    assert "only while this session stays open" in skill
        assert "`released.voided`" in skill and "a no leaves nothing approved" in skill, "303 D5"
        readme = _flat("plugins/factory/README.md")
        assert "`released.voided`" in readme and "or start did before a stop's question" in readme
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    p='.sdlc/work/303-held-build-continues/plan.md'
    s=open(p).read()
    old='''- **`hold.plain` is a key of its own**'''
    new='''- **A stop that asks spends the yes (D5, the person's answer, round 3).** `cmd_start()`, when an
      approving hold's `released.starts` is false and nothing is refused, adds `RELEASED:` through
      `spend_hold()`, the write `hold --release` also uses, and names its stamp `released.voided`, so
      the answer to the question that follows always wins, and a cause that clears later starts
      nothing. Never under autopilot. Reusing `RELEASED:` keeps every reader, `factory_records.py`'s
      pinned copy included, as it is. Test: `test_a_stop_that_asks_spends_the_yes`.
    - **D4 stays as built (D1):** the digest reads the base branch's `factory.toml`, and the approving
      answer is offered whatever the checkout's run fields say.
    - **`hold.plain` is a key of its own**'''
    assert s.count(old)==1; s=s.replace(old,new)
    s=s.replace('''| R6 | `test_a_release_is_spent_once` |''','''| R6 | `test_a_release_is_spent_once`; D5: `test_a_stop_that_asks_spends_the_yes` |''')
    open(p,'w').write(s)
    EOF
    grep -n "^def _flat" tests/test_factory.py
Exit: 0
Output:
    1157:def _flat(rel: str) -> str:

### Call 22

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_land.py tests/test_train.py tests/test_suite_shape.py tests/test_windows.py 2>&1 | tail -3
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bhc5fdblj). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/219ec28

### Call 23

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    411 files already formatted

### Call 24

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py -k "hold or released or release or run_fields or stop_that_asks or held"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............................................                          [100%]
    47 passed in 28.68s

### Call 25

Command:
    for i in $(seq 60); do grep -qE "passed|failed|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/219ec282-6a41-4760-865b-de7eb89e4d47/tasks/bhc5fdblj.output && break; sleep 10; done; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-303-held-build-continues/219ec282-6a41-4760-865b-de7eb89e4d47/tasks/bhc5fdblj.output
Exit: 0
Output:
    ........................................................................ [ 97%]
    ...............................s............                             [100%]
    1670 passed, 30 skipped in 899.11s (0:14:59)

    [exited with code 0]

## Run 2

Session: 219ec282-6a41-4760-865b-de7eb89e4d47
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory.py::test_the_run_fields_are_the_run_start_names tests/test_factory.py::test_a_stop_that_asks_spends_the_yes tests/test_factory.py::test_the_build_skill_waits_out_a_hold_in_the_open
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 17.26s

