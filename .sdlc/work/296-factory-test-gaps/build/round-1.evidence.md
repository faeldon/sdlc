# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2aec6490-2b71-41bc-b306-b9cf590e2a99
Task: build

### Call 1

Command:
    ls .sdlc/work/296-factory-test-gaps && cat .sdlc/work/296-factory-test-gaps/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      code.
    - No code outside `tests/` changes, unless a new test shows the rule doesn't hold, which is then a
      finding for the review rather than a silent fix.

    ## Approach

    Nits taken in: 2026-12-04-35, 2026-12-04-58, 2026-12-04-62, 2026-12-04-63, 2026-12-05-4.

    - Add or tighten one test for each, beside the tests it names, reusing the files' own helpers and
      fakes; for 2026-12-04-63, drop `decision.md` from the existing test so only the step record
      drives it.
    - For each, check the new test fails with the guarded code removed or reverted (say how in the
      builder's report), so none passes without the code it pins.
    - Mark a test `portable` only where its neighbours are.
    - **Moves O6:** the factory's landing and review rules each have a test that would catch them
      breaking.
    ?? .sdlc/work/296-factory-test-gaps/
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env

### Call 2

Command:
    ls .sdlc/work/296-factory-test-gaps/runs; grep -n "test_person_steps_read_the_run_s_builder_reports" -A60 tests/test_factory_loop.py | head -90; grep -n "def read_upgrade\|upgraded.md" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    1874-    )  # fmt: skip
    1875-    _round(root, 1, code="CHANGES")
    1876-    _verified(root, 1, kept=["code: code fix 1"])
    1877-    out = _verdicts(root, capsys)
    1878-    assert (out["next"], out["exhausted"]) == ("approve", True), out
    1879-    assert out["untestable"] == ["R3: judged by eye"], out
    1880-
    1881-
    1882-def test_the_person_line_is_documented() -> None:
    1883-    """250 R12: the builder's prompt, the factory README and the land skill name the line."""
    1884-    plugin = ROOT / "plugins" / "factory"
    1885-    builder = (plugin / "agents" / "builder.md").read_text(encoding="utf-8")
    plugins/factory/scripts/factory.py:49:`upgrade` its record to `build/round-<P>.upgraded.md` (and, through `sdlc.py upgrade`, the tier and
    plugins/factory/scripts/factory.py:359:# which starts `upgrade to Tier 2` in any case: `upgrade` writes `build/round-<P>.upgraded.md`
    plugins/factory/scripts/factory.py:2330:    return folder / "build" / f"round-{n}.upgraded.md"
    plugins/factory/scripts/factory.py:2410:def read_upgrade(folder: Path) -> tuple[dict | None, list[str]]:
    plugins/factory/scripts/factory.py:2411:    """The upgrade record, `build/round-<P>.upgraded.md`, as its round, the decision it names, that
    plugins/factory/scripts/factory.py:2416:    for path in (folder / "build").glob("round-*.upgraded.md"):
    plugins/factory/scripts/factory.py:5208:    `build/round-<P>.upgraded.md`, `P` one past the newest round built or reviewed, then runs
    plugins/factory/scripts/factory.py:7235:    if any(UPGRADED_FILE_RE.match(p.name) for p in (folder / "build").glob("round-*.upgraded.md")):

### Call 3

Command:
    grep -n "def person_steps" -A30 plugins/factory/scripts/factory.py; sed -n 2320,2460p plugins/factory/scripts/factory.py; grep -n "upgraded" tests/test_factory_loop.py | head -30
Exit: 0
Output:
            "round": n, "decision": entry["id"], "question": entry["text"], "answer": entry["answer"],
            "record": where,
        }, problems  # fmt: skip


    def newest_round(folder: Path) -> int:
        """The newest round built or reviewed: one past it is the round a restart or an upgrade
        starts."""
        reviewed = [
            int(p.name[6:]) for p in (folder / "reviews").glob("round-*")
            if p.is_dir() and p.name[6:].isdigit()
        ]  # fmt: skip
        return max([build_round(folder), *reviewed])


    def next_archive(folder: Path) -> int:
        """The number the next archived decision takes: one past the highest `decision-<n>.md`."""
        names = [ARCHIVE_RE.match(p.name) for p in folder.glob("decision-*.md")]
        taken = [int(m.group(1)) for m in names if m]
        return max(taken, default=0) + 1

### Call 4

Command:
    grep -rn "upgraded.md\|UPGRADED: D" tests/*.py | head -20; grep -n "^def _change\|^def _build_report\|^RECONSIDERED\|^def _decisions\|^def _ledger" -A12 tests/test_factory_loop.py | head -80
Exit: 0
Output:
    tests/factory_helpers.py:352:    (folder / "build" / f"round-{n}.upgraded.md").write_text("UPGRADED: D1\n", encoding="utf-8")
    tests/test_factory_decisions.py:1236:    assert not list((folder / "build").glob("*.upgraded.md"))
    tests/test_factory_decisions.py:1247:    assert (folder / "build" / "round-2.upgraded.md").read_text() == "UPGRADED: D1\n"
    tests/test_factory_decisions.py:1270:    (folder / "build" / "round-2.upgraded.md").write_text("UPGRADED: D1\n", encoding="utf-8")
    tests/test_factory_decisions.py:1275:    assert [p.name for p in (folder / "build").glob("*.upgraded.md")] == ["round-2.upgraded.md"]
    tests/test_factory_decisions.py:1276:    assert (folder / "build" / "round-2.upgraded.md").read_text() == "UPGRADED: D1\n"
    tests/test_factory_decisions.py:1293:    assert [p.name for p in (folder / "build").glob("*.upgraded.md")] == ["round-2.upgraded.md"]
    tests/test_factory_decisions.py:1302:        ("UPGRADED: D2\n", "D2"),
    tests/test_factory_decisions.py:1309:    (folder / "build" / "round-2.upgraded.md").write_text(record, encoding="utf-8")
    tests/test_factory_decisions.py:1485:    assert sdlc.factory_records.UPGRADED_FILE_RE.match("round-12.upgraded.md").group(1) == "12"
    tests/test_sdlc.py:326:        "build__round-2.upgraded.md": "UPGRADED: D1\n",
    tests/test_sdlc.py:372:        (d / "build" / "round-2.upgraded.md").unlink()

### Call 5

Command:
    sed -n 320,370p tests/factory_helpers.py; grep -n "^from\|^import\|_upgraded\|factory_helpers" tests/test_factory_loop.py | head -30; grep -n "def _build_report\|def _change\b\|def _change(" -A12 tests/factory_helpers.py tests/test_factory_loop.py | head -50
Exit: 0
Output:
    tests/factory_helpers.py-64-    root = tmp_path / "repo"
    tests/factory_helpers.py-65-    root.mkdir(parents=True)
    tests/factory_helpers.py-66-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    tests/factory_helpers.py-67-    if config is not None:
    tests/factory_helpers.py-68-        (root / ".sdlc").mkdir()
    tests/factory_helpers.py-69-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    --
    tests/factory_helpers.py:103:def _build_report(root: Path, n: int, *lines: str) -> None:
    tests/factory_helpers.py-104-    folder = root / ".sdlc" / "work" / NAME / "build"
    tests/factory_helpers.py-105-    folder.mkdir(parents=True, exist_ok=True)
    tests/factory_helpers.py-106-    text = "Built slice 1.\n" + "".join(lines) + EVIDENCE
    tests/factory_helpers.py-107-    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    tests/factory_helpers.py-108-    _recorded(folder / f"round-{n}.md")
    tests/factory_helpers.py-109-
    tests/factory_helpers.py-110-
    tests/factory_helpers.py-111-def said_calls(text: str) -> list[dict]:
    tests/factory_helpers.py-112-    """The calls a reply's `## Evidence` says its session ran: each `$ ` line, with the `exit:`
    tests/factory_helpers.py-113-    typed after it before the next one (0 when none). What a test's stand-in session ran, given
    tests/factory_helpers.py-114-    to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""
    tests/factory_helpers.py-115-    lines = text.splitlines()

### Call 6

Command:
    sed -n 16,60p tests/test_factory_loop.py; grep -n "_met_lock" -B3 -A30 plugins/factory/scripts/landing.py | head -90
Exit: 0
Output:
    3347-                    })  # fmt: skip
    3348-                if result["argv"][:2] == ["train", "--eject"]:
    3349-                    undo = {"change": name, "undo": out.get("undo")}
    3350-                    if out.get("problems"):  # a row the ejection couldn't record (180 R5)
    3351-                        undo["problems"] = out["problems"]
    3352-                    undos.append(undo)
    3353-                    print(f"train: ejected {name} ({reading.get('cause')}): undo with "
    3354-                          f"{out.get('undo')}", file=sys.stderr, flush=True)  # fmt: skip
    3355-
    3356-
    3357-def _settle_counter(root: Path) -> None:
    3358-    """`.sdlc/last-id` conflicted, as it is whenever two locally numbered changes land one after
    3359-    the other: never the builder's, it keeps the higher of the two numbers, as `sdlc.py base` does
    3360-    on a fast-forward, so no number is handed out twice."""
    3361-    if factory.COUNTER not in factory._conflicted(root):
    3362-        return
    3363-    sides = [factory._git(root, "show", f":{n}:{factory.COUNTER}") or "" for n in (2, 3)]
    3364-    numbers = [int(s) for s in sides if s.strip().isdigit()]
    3365-    if not numbers:
    3366-        return

### Call 7

Command:
    grep -n "_met_lock\|LOCK_TRIES\|_run_retried\|index.lock" tests/test_train.py | head -30
Exit: 0
Output:
    2114:    "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\n"
    2136:    """268: a step that fails on git's lock (`index.lock` held by another git process) is run
    2153:    """268: a step that meets git's lock on every try stops after `LOCK_TRIES`, naming the lock
    2162:    assert code == 1 and len(ran) == factory.landing.LOCK_TRIES > 1, (out, ran)
    2164:    assert "another git process" in stopped["reason"] and "index.lock" in stopped["reason"], out

### Call 8

Command:
    sed -n 2080,2200p tests/test_train.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None:
        """171 R13: an agent whose JSON holds `problem`, though it exited 0, stops the loop, naming
        the problem."""
        problem = {"out": {"problem": "the arbiter's reply holds no KEPT or DROPPED line"}}
        code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("arbitrate"), problem)
        assert code == 1 and len(ran) == 1, (out, ran)
        assert out["stopped"]["reason"] == problem["out"]["problem"], out


    @pytest.mark.portable
    def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None:
        """171 R13: `resolve` named with no conflicted file stops the loop before any agent starts,
        telling the person to run git status in the change's worktree."""
        reading = _step("resolve", files=[])
        code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, reading)
        assert code == 1 and ran == [], (out, ran)
        assert "with no conflicted file" in out["stopped"]["reason"], out

### Call 9

Command:
    grep -n "def _task_prompt" -A80 plugins/factory/scripts/factory.py | grep -n "answered\|review" ; grep -n "answered" tests/test_prompts.py | head; grep -n "^def \|^from\|^import" tests/test_prompts.py | head -60
Exit: 0
Output:
    495:def _marked(text: str, root: Path) -> str:
    502:def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    508:def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    518:def test_every_recorded_copy_is_a_case() -> None:
    566:def test_no_prompt_prose_in_the_script() -> None:
    573:def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
    593:def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
    607:import json, os, sys
    614:def _repo(tmp_path: Path) -> Path:
    642:def test_a_prompt_file_that_doesnt_match_is_refused(
    664:def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:
    675:def test_a_missing_prompt_file_is_a_refusal(tmp_path, monkeypatch) -> None:
    684:def test_filled_text_is_never_read_as_a_placeholder(tmp_path, monkeypatch) -> None:
    700:def test_the_land_fix_prompt_tells_a_fix_already_made(tmp_path, monkeypatch) -> None:
    712:def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:
    726:def test_prompts_are_read_from_the_plugin_alone(tmp_path, monkeypatch) -> None:
    739:def test_prompt_files_hold_no_path() -> None:
    750:def test_the_factory_readme_names_the_prompts_folder() -> None:
    760:def test_a_decided_version_reaches_the_builders_prompt(tmp_path, monkeypatch) -> None:
    771:def _builder_prompts(c: Case) -> dict[str, str]:

### Call 10

Command:
    sed -n 6195,6240p plugins/factory/scripts/factory.py; sed -n 140,212p tests/test_prompts.py; grep -n "2026-12-04-62\|2026-12-04-35\|2026-12-04-58\|2026-12-04-63\|2026-12-05-4\b" -A6 .sdlc/work/inbox.md
Exit: 0
Output:
    521-
    522-Theme: tests
    523-Paths: tests/test_prompts.py
    524-Cost: S
    --
    528:## [2026-12-04-63] [nit] `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py` change is reverted.
    529-
    530-Raised by the test review of 272-handback-step-verdicts-names, round 1: tests/test_board.py:885: `test_a_handback_step_fills_the_track` also writes `decision.md`, which makes every step done on its own, so it can't fail if the `board.py
    531-
    532-Theme: tests
    533-Paths: tests/test_board.py
    534-Cost: S
    --
    565:## [2026-12-05-4] [nit] the intent's constraint "an ejection the person chose is never undone by a later success" has no test.
    566-
    567-Raised by the test review of 279-train-resolver-fixes, round 1: tests/test_train.py: the intent's constraint "an ejection the person chose is never undone by a later success" has no test. `train_names()` returns None for a non-live chan
    568-
    569-Theme: tests
    570-Paths: tests/test_train.py
    571-Cost: S

### Call 11

Command:
    grep -n '"answered") or state' plugins/factory/scripts/factory.py; sed -n 6238,6260p plugins/factory/scripts/factory.py; grep -n "_review_versions" -A10 tests/test_prompts.py | head -30; grep -n "def version_mismatches" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3066-        for line in unfenced_lines(path.read_text(encoding="utf-8")):
    3067-            # Files sort as text (`round-10` before `round-2`): the higher round wins.
    3068-            v = VERSION_LINE_RE.match(line)
    3069-            if v and r >= named.get(v.group(1), (0, ""))[0]:
    3070-                named[v.group(1)] = (r, v.group(2))
    3071-    found = []
    3072-    for d in sorted(read_ledger(folder), key=lambda d: int(d["id"][1:])):
    3073-        if not d.get("version"):
    3074-            continue
    3075-        r, text = named.get(d["id"], (None, None))
    3076-        if text != d["version"]:
    3077-            found.append({"id": d["id"], "approved": d["version"], "named": text, "round": r})
    3078-    return found
    3079-
    3080-
    3081-def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
    3082-    """What the person has to decide on a change at `stage: test`, for `/sdlc-factory:decide`,
    3083-    writing nothing: the approver's `decision`; `items`, every open ledger line in id order, each
    3084-    with the reply that raised it (`reply_path()`), its question, its options (the default first;
    3085-    none on a ledger from before them), why the default was chosen, and the approver's reason for

### Call 12

Command:
    sed -n 805,830p tests/test_prompts.py; grep -n "def test_a_handback_step_fills_the_track" -B2 -A30 tests/test_board.py
Exit: 0
Output:
    922-    has no track at all."""
    923-    folder = _run_at(repo, "review")
    924-    _write(folder / "decision.md", "DECISION: ESCALATE\n\nAsk them.\n")
    925-    intent = folder / "intent.md"
    926-    intent.write_text(intent.read_text(encoding="utf-8").replace("stage: build", "stage: test"),
    927-                      encoding="utf-8", newline="\n")  # fmt: skip
    928-    assert _states(_cards(repo)["016-draft-tags"]) == ["done"] * 6
    929-    stopped = _run_at(repo, "stop", None, name="017-draft-stop")
    930-    _write(stopped / factory.STOPPED, factory.stop_text("017-draft-stop", "rerun", ["it broke"]))
    931-    assert _cards(repo)["017-draft-stop"]["progress"] is None
    932-    assert _cards(repo)["003-draft-export"]["progress"]["steps"][-1]["state"] == "done", "READY"
    933-
    934-
    935-@pytest.mark.portable
    936-def test_reviews_count_up_as_they_land(repo) -> None:
    937-    """R5: `n` is counted on every request from the round's folder; `m` is the record's."""
    938-    folder = _run_at(repo, "review", 2)
    939-    review = _cards(repo)["016-draft-tags"]["progress"]["steps"][2]
    940-    assert review["label"] == "reviews 0/4"
    941-    _write(folder / "reviews" / "round-2" / "code.md", "VERDICT: PASS\n")

### Call 13

Command:
    sed -n 60,140p tests/test_prompts.py; sed -n 826,840p tests/test_prompts.py; grep -n "\"answered\"\] = \|\"answered\": {" plugins/factory/scripts/*.py | head
Exit: 0
Output:
            path = self.folder / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

        def task(self, state: dict, task: str, role: str, decided: str | None = None, **kw) -> str:
            planned = factory._task(self.root, self.folder, state, task, role, decided, **kw)
            assert not isinstance(planned, str), planned
            return planned[0]

        def land(self, task: str, role: str) -> str:
            self.write("reviews/land-1/.keep", "")
        c = Case(tmp_path / "none", monkeypatch)
        c.ledger = VERSIONED[:1]
        c.write("build/round-1.md", "Built.\n- VERSION: D1: fig-v12\n")
        state = _state(next="review", missing=["code"], reviewers=["code"])
        told = _marked(c.task(state, "review", "code"), c.root)
        assert told == (RECORDED / "review.txt").read_text(encoding="utf-8")
    plugins/factory/scripts/run_state.py:342:    out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None
    plugins/factory/scripts/factory.py:2203:    run["answered"] = {}
    plugins/factory/scripts/factory.py:6919:        out["answered"] = record_answer(root, folder, target, decided, before)

### Call 14

Command:
    grep -n "resolve.*--continue\|\"--continue\"\|def test.*eject" tests/test_train.py | head -40; grep -n "def train_names" -A25 plugins/factory/scripts/landing.py
Exit: 0
Output:
    2222-
    2223-
    2224-def persons_impact(root: Path, folder: Path) -> str | None:
    2225-    """The impact the person gave change `folder` at the landing, stored on its entry in the
    2226-    train under way (`train --begin --impact`, 275 R3); None when they gave none."""
    2227-    named = train_names(root, folder)
    2228-    return named[1].get("impact") if named else None
    2229-
    2230-
    2231-def _train_fail(root: Path, folder: Path, why: str) -> None:
    2232-    """A landing command's refusal, told to the train that names the change: its next reading
    2233-    ejects the change, and the rest of the train goes on (R8)."""
    2234-    named = train_names(root, folder)
    2235-    if named is None:
    2236-        return
    2237-    state, mine = named
    2238-    mine["failed"] = why
    2239-    write_train(root, state)
    2240-
    2241-

### Call 15

Command:
    git log --all --oneline | grep -i "279\|resolver" | head; grep -n "_train_clear\|def _train_ok\|pop(\"failed\"\|\"failed\", None\|train_names(" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    5a7c2a0c Close 279-train-resolver-fixes
    4d9f6608 A train's resolver leaves no stray files, and a fixed refusal lets the train go on
    5fcc2856 Close 149-landing-resolver-agent
    3b82dc72 Step 1: one resolver for the change folder, .sdlc/work/ by default, every path built from it
    plugins/factory/scripts/landing.py:158:    In a train, the tip's PASS covers every change stacked under it (`train_names()`)."""
    plugins/factory/scripts/landing.py:165:    named = train_names(root, folder)
    plugins/factory/scripts/landing.py:1637:        _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
    plugins/factory/scripts/landing.py:1884:    train (`train_names()`), only the next change to close: the base's tip is checked against the
    plugins/factory/scripts/landing.py:1939:    named = train_names(root, folder)
    plugins/factory/scripts/landing.py:2148:    named = train_names(root, folder)
    plugins/factory/scripts/landing.py:2216:def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    plugins/factory/scripts/landing.py:2227:    named = train_names(root, folder)
    plugins/factory/scripts/landing.py:2234:    named = train_names(root, folder)
    plugins/factory/scripts/landing.py:2242:def _train_cleared(root: Path, folder: Path) -> None:
    plugins/factory/scripts/landing.py:2247:    named = train_names(root, folder)
    plugins/factory/scripts/landing.py:3513:    named = train_names(root, folder)
    plugins/factory/scripts/landing.py:3732:    _train_cleared(root, folder)
    plugins/factory/scripts/factory.py:4892:        if n == 0 and landing.train_names(root, folder) is not None:
    plugins/factory/scripts/factory.py:6522:        named = landing.train_names(root, folder)
    plugins/factory/scripts/factory.py:6569:        named = landing.train_names(root, folder)

### Call 16

Command:
    sed -n 2242,2260p plugins/factory/scripts/landing.py; sed -n 3700,3740p plugins/factory/scripts/landing.py; grep -n "def train_live" -A12 plugins/factory/scripts/landing.py; sed -n 1270,1330p tests/test_train.py
Exit: 0
Output:
        hook.write_text("#!/bin/sh\necho 'hook says no' >&2\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)


    @needs_uv
    def test_a_rerun_commit_that_lands_clears_the_trains_refusal(tmp_path, capsys) -> None:
        """279: a train change whose landing commit is refused reads `eject`; once the cause is gone,
        `land` run again makes the commit, which clears the refusal, and the train goes on."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\n"})
        _begin(root, capsys, "person")
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
        _refusing_commits(root, True)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "hook says no" in out["refusals"][0], out
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
        _refusing_commits(root, False)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")

### Call 17

Command:
    grep -n "def _eject\|def train_eject\|def cmd_train_eject\|\"ejected\"\] = True\|ejected=True" plugins/factory/scripts/landing.py | head; grep -n "_failed\b\|def _failed" tests/test_train.py | head -3; grep -n "cmd_train, root, .*eject\|eject=" tests/test_train.py | head
Exit: 0
Output:
    1265:def _failed(root: Path, name: str) -> str | None:
    1291:    assert _failed(root, tree.name), "the refusal is the train's"
    1297:    assert _failed(root, tree.name) is None
    2263:    code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=trees[1].name)
    2392:        code, out = _run(capsys, factory.landing.cmd_train, root, eject="2")

### Call 18

Command:
    sed -n 1255,1270p tests/test_train.py; sed -n 2240,2290p tests/test_train.py; grep -n "\[\"ejected\"\]\|\"ejected\": True\|ejected\"\] =" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    @needs_uv
    def test_train_run_stops_at_a_refusal(tmp_path, capsys, monkeypatch) -> None:
        """147 R4: a step command that refuses stops the loop with its words; the rerun's reading
        names the change's ejection, cause `refusal`, which the loop leaves to the person."""
        root, trees = _three(tmp_path, check="true")
        fake_claude(tmp_path, monkeypatch)
        _begin(root, capsys)
        out = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")[-1]
        tree = Path(out["worktree"])
        (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
        code, out, _ = _loop(root, capsys)
        assert code == 1 and out["stopped"]["next"] == "stack", out
        assert out["stopped"]["reason"].startswith("uncommitted outside"), out
        (tree / "stray.txt").unlink()
        code, out, _ = _loop(root, capsys)
        stopped = out["stopped"]
        assert code == 1 and (stopped["next"], stopped["cause"]) == ("eject", "refusal"), out
        assert stopped["change"] == tree.name and "/sdlc-factory:land" in stopped["way_on"]
        assert not out["ejected"], "the loop ejected nothing itself"

### Call 19

Command:
    grep -n "_tier1_run\|_upgraded\b" tests/test_factory_loop.py | head -3; grep -n "^def _states\|^def _run_at\|^def _cards" -A25 tests/test_board.py | head -80
Exit: 0
Output:
    827-    "gate": ["done", "current", "todo", "todo", "todo", "todo"],
    828-    "fix": ["done", "current", "todo", "todo", "todo", "todo"],
    829-    "review": ["done", "done", "current", "todo", "todo", "todo"],
    830-    "arbitrate": ["done", "done", "done", "current", "todo", "todo"],
    831-    "rework": ["done", "done", "done", "done", "current", "todo"],
    832-    "approve": ["done", "done", "done", "done", "done", "current"],
    833-    "decide": ["done", "done", "paused", "todo", "todo", "todo"],
    834-    "done": ["done"] * 6,
    835-}
    836-
    837-
    838-@pytest.mark.portable
    839-@pytest.mark.parametrize("step", list(TRACKS))
    840-def test_a_factory_card_shows_its_step_track(repo, step) -> None:
    841-    """R4: the record's step is current, those before it done, those after it to do."""
    842-    _run_at(repo, step, None if step in ("decide", "done") else 1, after="review")
    843-    progress = _cards(repo)["016-draft-tags"]["progress"]
    844-    assert [s["name"] for s in progress["steps"]] == list(board.TRACK)
    845-    assert [s["state"] for s in progress["steps"]] == TRACKS[step]
    846-    assert progress["step"] == step and progress["limit"] == 3

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    t = p.read_text()
    t = t.replace("    _touch,\n    _verdicts,", "    _tier1_run,\n    _touch,\n    _upgraded,\n    _verdicts,", 1)
    anchor = "\n\ndef test_a_person_step_still_reworks("
    new = '''

    def test_person_steps_start_at_the_upgrade_round(tmp_path) -> None:
        """250 R2: a run upgraded to Tier 2 (`build/round-<P>.upgraded.md`) reads its steps from round
        P on: the Tier 1 rounds before it are not the current run's."""
        root, folder = _tier1_run(tmp_path)
        _build_report(root, 1, "- PERSON: a Tier 1 step, the person\\n")
        _upgraded(root, folder, 2)
        _build_report(root, 2, "- PERSON: R4: upload the logo, the person\\n")
        assert factory.read_upgrade(folder)[0]["round"] == 2
        assert factory.person_steps(folder) == ["R4: upload the logo, the person"]
    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t)

    p = Path("tests/test_board.py")
    t = p.read_text()
    old = '''    folder = _run_at(repo, "handback", None)
        _write(folder / "decision.md", "DECISION: READY\\n\\nAll pass.\\n")
        assert _states'''
    new = '''    _run_at(repo, "handback", None)  # no decision.md: the step record alone fills the track
        assert _states'''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_board.py::test_a_handback_step_fills_the_track
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 46ms
    ..                                                                       [100%]
    2 passed in 5.72s

### Call 21

Command:
    grep -n "handback" scripts/board.py | head
Exit: 0
Output:
    81:# `handback`, the decision in and only the move to `stage: test` owed, are past them all. An
    603:    if step in ("handback", "done"):

### Call 22

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_board.py::test_a_handback_step_fills_the_track 2>&1 | tail -8
Exit: 0
Output:
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: 'NoneType' object is not subscriptable

    tests/test_board.py:822: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round
    FAILED tests/test_board.py::test_a_handback_step_fills_the_track - TypeError:...
    2 failed in 1.19s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E       AssertionError: assert ['a Tier 1 st..., the person'] == ['R4: upload ..., the person']
    E
    E         At index 0 diff: 'a Tier 1 step, the person' != 'R4: upload the logo, the person'
    E         Left contains one more item: 'R4: upload the logo, the person'
    E         Use -v to get more diff

### Call 24

Command:
    git checkout -- scripts/board.py plugins/factory/scripts/factory.py && git status --short
Exit: 0
Output:
     M tests/test_board.py
     M tests/test_factory_loop.py
    ?? .sdlc/work/296-factory-test-gaps/

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    anchor = "\n\n@pytest.mark.portable\ndef test_train_run_never_retries_a_refusal("
    new = '''

    @pytest.mark.portable
    def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
        """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
        it is tried once and stops as itself; a step's `problem` naming the lock is git's lock."""
        said = lambda argv, **kw: {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}  # noqa: E731
        met = factory.landing._met_lock
        assert met(said(["land", "002-bb"])), "a landing command's stderr"
        assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
        problem = said(["gate", "--land"], said="", out={"problem": LOCKED})
        assert met(problem), "a problem the script words is never the host's output"
        assert not met(said(["land", "002-bb"], code=0)), "a step that succeeded met nothing"
        ran = _answers(monkeypatch, [{"code": 1, "said": LOCKED}, {}])
        readings = iter([_step("gate"), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        out = json.loads(capsys.readouterr().out)
        assert code == 1 and len(ran) == 1, (out, ran)
        assert "another git process" not in out["stopped"]["reason"], out
    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1))
    EOF
    grep -n "def _step\b\|def _step(" -A12 tests/test_train.py tests/factory_helpers.py | head -30; grep -n '"gate"' plugins/factory/scripts/landing.py | grep -i "argv\|\[\"gate\"" | head
Exit: 0
Output:
    tests/factory_helpers.py-276-# ---------------------------------------------------------------- an escalated change sent back
    tests/factory_helpers.py-277-
    tests/factory_helpers.py-278-
    tests/factory_helpers.py-279-RECONSIDERED = (
    tests/factory_helpers.py-280-    "DECISION: ESCALATE\n\nThe export kept failing review.\n\n"
    tests/test_train.py:2079:def _step(nxt: str, **parts) -> dict:
    tests/test_train.py-2080-    return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}
    tests/test_train.py-2081-
    tests/test_train.py-2082-
    tests/test_train.py-2083-@pytest.mark.portable
    tests/test_train.py-2084-def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py-2085-    """264 R9: a landing reading naming `reask` stops the loop, which runs nothing: no ejection
    tests/test_train.py-2086-    and no agent. The stop names the change, each role and that a fresh session is a paid run,
    tests/test_train.py-2087-    and its way on is `land-reask` for each role, then the landing again, or leaving it out."""
    tests/test_train.py-2088-    verdict_ = {"round": 1, "reask": ["behaviour", "code"], "mend": [], "problems": ["x"]}
    tests/test_train.py-2089-    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("reask", verdict=verdict_))
    tests/test_train.py-2090-    assert code == 1 and ran == [], out
    tests/test_train.py-2091-    stopped = out["stopped"]
    3252:    if result["code"] and result["argv"][0] not in ("gate", "accept"):
    3332:                failed = result["code"] and result["argv"][0] not in ("gate", "accept")

### Call 26

Command:
    grep -n "RUN_STEPS\b" plugins/factory/scripts/landing.py | head -3; grep -n "^RUN_STEPS" -A25 plugins/factory/scripts/landing.py | grep -n "gate\|accept"; sed -n 3318,3334p plugins/factory/scripts/landing.py
Exit: 0
Output:
    10:3010-    "accept": (("accept", "{change}"),),
    23:3023-# The one ejection the loop makes itself: a gate's fault, which the person's yes approved leaving
    25:3025-RUN_EJECTS = ("gate",)
            groups, stopped = _run_plan(main, reading)
            if stopped is not None:
                return _run_end(main, reading, undos, stopped)
            for group in groups:
                for result in _run_retried(main, group):
                    out = result["out"] or {}
                    if result["argv"][-1] == "--close" and out.get("push_failed"):
                        return _run_end(main, reading, undos, {
                            "next": nxt, "change": name, "cause": None,
                            "reason": f"{name} landed, but its push was refused",
                            "way_on": out["push_failed"],
                        })  # fmt: skip
                    # A red gate or a failed check is the next reading's to read (R3); a refusal
                    # still stops the loop.
                    failed = result["code"] and result["argv"][0] not in ("gate", "accept")
                    if failed or out.get("problem") or out.get("refusals"):
                        why = out.get("problem") or "; ".join(out.get("refusals") or [])

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    old = '''    """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
        it is tried once and stops as itself; a step's `problem` naming the lock is git's lock."""'''
    new = '''    """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
        it is tried once and left to the next reading; a step's `problem` naming the lock is git's."""'''
    t = t.replace(old, new, 1)
    old = '''    assert code == 1 and len(ran) == 1, (out, ran)
        assert "another git process" not in out["stopped"]["reason"], out
    '''
    new = '''    assert (code, out.get("done")) == (0, True) and len(ran) == 1, (out, ran)
    '''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.42s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Output:
            """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
    E       assert (not True)
    E        +  where True = <function _met_lock at 0x1078ebba0>({'argv': ['gate', '--land'], 'code': 1, 'said': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process seems to be running in this r
    E        +    where {'argv': ['gate', '--land'], 'code': 1, 'said': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process seems to be running in this repository", 'out': None} = <function test

### Call 29

Command:
    git checkout -- plugins/factory/scripts/landing.py && grep -n 'words = \[out.get("problem") or "", \*(out.get("refusals") or \[\])\]' plugins/factory/scripts/landing.py
Exit: 0
Output:
    3251:    words = [out.get("problem") or "", *(out.get("refusals") or [])]

### Call 30

Command:
    uv run --group dev pytest -q tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock 2>&1 | grep -E "^E |passed|failed" | head -3; git checkout -- plugins/factory/scripts/landing.py && git status --short
Exit: 0
Output:
            """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
    E       AssertionError: a problem the script words is never the host's output
    E       assert False
     M tests/test_board.py
     M tests/test_factory_loop.py
     M tests/test_train.py
    ?? .sdlc/work/296-factory-test-gaps/

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    t = p.read_text()
    anchor = "    told = _marked(c.task(state, \"review\", \"code\"), c.root)\n    assert told == (RECORDED / \"review.txt\").read_text(encoding=\"utf-8\")\n"
    assert t.count(anchor) == 1
    new = anchor + '''

    @needs_files
    def test_an_answered_round_tells_the_mismatch_to_its_own_reviewers(tmp_path, monkeypatch) -> None:
        """274 R7: a round only answers wrote (257) is reviewed by the answered round's reviewers, so
        the one told a version mismatch is picked from those, never from the run's full list."""
        said = "D1: approved @ fig-v12, round 1's report names fig-v10"
        answered = {"round": 2, "narrowed": True, "why": "", "decisions": ["D1"],
                    "delta": ["src/a.py"], "reviewers": ["test"]}  # fmt: skip
        told = {}
        for role in ("code", "test"):
            c = Case(tmp_path / role, monkeypatch)
            c.ledger = VERSIONED
            c.write("build/round-1.md", "Built.\\n- VERSION: D1: fig-v10\\n")
            state = _state(next="review", round=2, missing=["code", "test"],
                           reviewers=["code", "test"], answered=answered)  # fmt: skip
            told[role] = c.task(state, "review", role)
        assert [r for r, t in told.items() if said in t] == ["test"], told
    '''
    p.write_text(t.replace(anchor, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers 2>&1 | grep -E "^E |passed|failed|skipped" | head -5
Exit: 0
Output:
    1 passed in 0.26s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers 2>&1 | grep -E "^E |passed|failed" | head -3; git checkout -- plugins/factory/scripts/factory.py && git status --short
Exit: 0
Output:
    E       AssertionError: {'code': 'Change folder: .sdlc/work/008-reopen-drafts. Worktree: /private/var/folders/77/7hp7dyv131s3j_278136t8cr0000g...at that answer changed: read those paths, and the change only as far as they reach. Settled, ne
    E       assert ['code'] == ['test']
    E
     M tests/test_board.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
     M tests/test_train.py
    ?? .sdlc/work/296-factory-test-gaps/

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    anchor = "\n\ndef _refusing_commits(root: Path, refuse: bool) -> None:"
    new = '''

    @needs_uv
    def test_an_ejection_the_person_chose_outlives_a_later_resolve(tmp_path, capsys) -> None:
        """279: a refused resolution the person ejects stays ejected: a `resolve --continue` that then
        finishes clears no refusal and puts nothing back in the train."""
        root, trees = _conflicting(tmp_path)
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        tree = trees[1]
        _resolving(tree, ["README.md"])
        backup = tree / "README.md.bak"
        backup.write_text("second's one\\ntwo\\nthree\\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", out
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
        code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=tree.name)
        assert code == 0, ejected
        before = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][tree.name]
        backup.unlink()
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        print("RESOLVE", code, out)
        after = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][tree.name]
        assert after == before and after["ejected"] and after["failed"], (before, after)
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert tree.name in [e["change"] for e in reading["ejected"]], reading
    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1))
    EOF
    uv run --group dev pytest -q -s tests/test_train.py::test_an_ejection_the_person_chose_outlives_a_later_resolve 2>&1 | grep -E "^E |RESOLVE|passed|failed" | head -10
Exit: 0
Output:
    RESOLVE 1 {'state': 'refused', 'refusals': ['no rebase under way: nothing to continue']}
            print("RESOLVE", code, out)
    >       assert after == before and after["ejected"] and after["failed"], (before, after)
    E       AssertionError: ({'worktree': '<tmp>/pytest-of-<user>/pytest-2447/test_an_ejecti...': 'c1deada41ab8d817c7be7aefff855752974fd94a', 'on': '1730249ca1da6827255b9f53d767db42a3756923'
    E       assert ({'worktree': ...d': None, ...} == {'worktree': ...d': None, ...}
    E
    E         Omitting 15 identical items, use -vv to show
    E         Use -v to get more diff and 'the resolution left README.md.bak, the backup an in-place sed writes beside the file it edits: delete it in its worktree (rm -- README.md.bak), then factory.py resolve 002 --continue, or eject 002 from
    1 failed in 7.31s

### Call 34

Command:
    grep -n "\"ejected\"\]\s*=\|\[\"ejected\"\] =\|ejected\": \|mine\[\"ejected\"\]\|\.update(ejected" plugins/factory/scripts/landing.py | head; grep -n "def _state_file" -A4 tests/test_train.py
Exit: 0
Output:
    2484:                          "stacking": None, "landed": None, "ejected": None, "failed": None,
    2575:        "ejected": [{"change": e["change"], "reason": e["reason"],
    2934:    mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
    3228:            "ejected": [{"change": e["change"], "reason": e["reason"],
    481:def _state_file(root: Path) -> Path:
    482-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    483-    return Path(common) / factory.landing.TRAIN_STATE
    484-
    485-

### Call 35

Command:
    sed -n 2915,2945p plugins/factory/scripts/landing.py
Exit: 0
Output:
                # A resolution a review or a refusal stopped on is never replayed (289 R5).
                (folder / LAND_RESOLUTION).unlink(missing_ok=True)
            factory._record_land(tree, folder, "eject", [f"ejected from the train: {reason}"])
            if problem := _record_ejection(folder, cause, state.get("began")):
                out["problems"].append(problem)
            _write_train_record(tree, folder, state, name)
            _amend_record(tree, folder)
        first = train_live(state)[0] == name
        mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
                    failed=None, conflict=None, replayed=None)  # fmt: skip
        state["ejections"].append({"change": name, "reason": reason, "cause": cause, "first": first})
        write_train(main, state)
        out.update(undo=undo, head=(factory._git(tree, "rev-parse", "HEAD") or "")[:12])
        return factory.emit(out)


    def _train_stop(main: Path, state: dict) -> int:
        reason = state.get("stop_reason") or "the train was stopped"
        put_back, problems = [], []
        for name in train_live(state):

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    start = t.index("\n\n@needs_uv\ndef test_an_ejection_the_person_chose_outlives_a_later_resolve(")
    end = t.index("\n\ndef _refusing_commits(root: Path, refuse: bool) -> None:")
    new = '''

    def _refused_resolution(tmp_path: Path, capsys) -> tuple[Path, Path, Path]:
        """A train whose second change's resolution was refused on a sed backup, the train's next
        reading `eject`: (root, its worktree, the backup)."""
        root, trees = _conflicting(tmp_path)
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        tree = trees[1]
        _resolving(tree, ["README.md"])
        backup = tree / "README.md.bak"
        backup.write_text("second's one\\ntwo\\nthree\\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", out
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
        return root, tree, backup


    def _entry(root: Path, name: str) -> dict:
        return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]


    @needs_uv
    def test_an_ejected_change_stays_ejected_after_resolve_continue(tmp_path, capsys) -> None:
        """279 (nit 2026-12-05-4): the person's `train --eject` puts the change back, its rebase
        with it, so a `resolve --continue` after it has nothing to finish and the change stays out."""
        root, tree, backup = _refused_resolution(tmp_path, capsys)
        code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=tree.name)
        assert code == 0 and ejected["state"] == "ejected", ejected
        before = _entry(root, tree.name)
        backup.unlink()
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", out
        assert _entry(root, tree.name) == before and before["ejected"], before
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert tree.name in [e["change"] for e in reading["ejected"]], reading


    @needs_uv
    def test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry(tmp_path, capsys) -> None:
        """279: a change the train records as ejected while its rebase is still under way, the
        refusal kept, is left as it is by a `resolve --continue` that then finishes: the refusal is
        cleared only while the change is live (`_train_cleared()`), so nothing brings it back."""
        root, tree, backup = _refused_resolution(tmp_path, capsys)
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["changes"][tree.name]["ejected"] = "the person's choice"
        path.write_text(json.dumps(state), encoding="utf-8", newline="\\n")
        before = _entry(root, tree.name)
        assert before["failed"], "the refusal is kept"
        backup.unlink()
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert _entry(root, tree.name) == before
        live = factory.landing.train_live(json.loads(path.read_text(encoding="utf-8")))
        assert tree.name not in live, live
    '''
    p.write_text(t[:start] + new + t[end:])
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry 2>&1 | grep -E "^E |passed|failed" | head -10
Exit: 0
Output:
    2 passed in 13.96s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry 2>&1 | grep -E "^E  |passed|failed" | head -6; git checkout -- plugins/factory/scripts/landing.py && git status --short
Exit: 0
Output:
    E       AssertionError: {'worktree': '<tmp>/pytest-of-<user>/pytest-2451/test_an_ejected...e': '8707e169c6c7c79ea034e6a847277990682a69f2', 'on': '0b7da08d9e2aa02c243d9cc7175754bccc970ab4
    E       assert ({'worktree': ...d': None, ...} == {'worktree': ...d': None, ...}
    E
    E         Omitting 14 identical items, use -vv to show
    E         Differing items:
    E         {'failed': 'resolve 002 --continue found no rebase under way: run git status in its worktree to see where it stands'} != {'failed': None}
     M tests/test_board.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
     M tests/test_train.py
    ?? .sdlc/work/296-factory-test-gaps/

### Call 38

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry 2>&1 | grep -E "^FAILED|passed|failed"; git checkout -- plugins/factory/scripts/landing.py && git status --short plugins scripts
Exit: 0
Output:
    E         {'failed': 'resolve 002 --continue found no rebase under way: run git status in its worktree to see where it stands'} != {'failed': None}
            assert before["failed"], "the refusal is kept"
    E         {'failed': None} != {'failed': 'the resolution left README.md.bak, the backup an in-place sed writes beside the file it edits: delete it in its worktree (rm -- README.md.bak), then factory.py resolve 002 --continue, or eject 002 f
    FAILED tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue
    FAILED tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
    2 failed in 19.39s

### Call 39

Command:
    uv run --group dev ruff check tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py && uv run --group dev ruff format --check tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    4 files already formatted

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    old = '''    said = lambda argv, **kw: {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}  # noqa: E731
        met'''
    new = '''    def said(argv: list[str], **kw) -> dict:
            return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}

        met'''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    git diff --stat
Exit: 0
Output:
     tests/test_board.py        |  3 +-
     tests/test_factory_loop.py | 13 ++++++++
     tests/test_prompts.py      | 18 +++++++++++
     tests/test_train.py        | 79 ++++++++++++++++++++++++++++++++++++++++++++++
     4 files changed, 111 insertions(+), 2 deletions(-)

### Call 41

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_factory_loop.py::test_person_steps_read_the_run_s_builder_reports tests/test_board.py::test_a_handback_step_fills_the_track tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_prompts.py::test_a_version_mismatch_reaches_one_reviewer_as_a_change tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry tests/test_train.py::test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed in 64.78s (0:01:04)

### Call 42

Command:
    uv run --group dev ruff check tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py && uv run --group dev ruff format --check tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
        --> tests/test_train.py:2230:1
         |
    2229 |     it is tried once and left to the next reading; a step's `problem` naming the lock is git's."""
    2230 +
    2231 |     def said(argv: list[str], **kw) -> dict:
         |

    1 file would be reformatted, 3 files already formatted

### Call 43

Command:
    uv run --group dev ruff format tests/test_train.py && git diff --stat
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted
     tests/test_board.py        |  3 +-
     tests/test_factory_loop.py | 13 ++++++++
     tests/test_prompts.py      | 18 +++++++++++
     tests/test_train.py        | 80 ++++++++++++++++++++++++++++++++++++++++++++++
     4 files changed, 112 insertions(+), 2 deletions(-)
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 44

Command:
    uv run --group dev ruff check tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py && uv run --group dev ruff format --check tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py && uv run --group dev pytest -q tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    4 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 2.24s

## Run 2

Session: 2aec6490-2b71-41bc-b306-b9cf590e2a99
Task: fix

### Call 1

Command:
    grep -nE "FAILED|Error|error|^E " .sdlc/work/296-factory-test-gaps/build/round-1.gate.md | head -30; wc -l .sdlc/work/296-factory-test-gaps/build/round-1.gate.md
Exit: 0
Output:
    89:    E       TypeError: _entry() missing 1 required positional argument: 'name'
    91:    tests/test_train.py:419: TypeError
    93:    FAILED tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once
          94 .sdlc/work/296-factory-test-gaps/build/round-1.gate.md

### Call 2

Command:
    grep -n "def _entry\|_entry(root, tree.name)" tests/test_train.py
Exit: 0
Output:
    409:def _entry(name: str, **parts) -> dict:
    1319:def _entry(root: Path, name: str) -> dict:
    1330:    before = _entry(root, tree.name)
    1334:    assert _entry(root, tree.name) == before and before["ejected"], before
    1349:    before = _entry(root, tree.name)
    1354:    assert _entry(root, tree.name) == before

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    t = t.replace("def _entry(root: Path, name: str) -> dict:", "def _train_entry(root: Path, name: str) -> dict:", 1)
    n = t.count("_entry(root, tree.name)")
    assert n == 4
    t = t.replace("_entry(root, tree.name)", "_train_entry(root, tree.name)")
    p.write_text(t)
    EOF
    grep -n "def _entry\|def _train_entry\|_train_entry(root, tree.name)" tests/test_train.py
Exit: 0
Output:
    409:def _entry(name: str, **parts) -> dict:
    1319:def _train_entry(root: Path, name: str) -> dict:
    1330:    before = _train_entry(root, tree.name)
    1334:    assert _train_entry(root, tree.name) == before and before["ejected"], before
    1349:    before = _train_entry(root, tree.name)
    1354:    assert _train_entry(root, tree.name) == before

### Call 4

Command:
    for f in tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py; do grep -oE "^def [a-zA-Z_0-9]+" $f | sort | uniq -d; done; echo done
Exit: 0
Output:
    done

### Call 5

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    Command did not complete within its 120s timeout and was moved to the background (ID: bnrlzki62). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-296-factory-test-gaps/2aec6490-2

### Call 6

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 296
Exit: 0
Output:
    ........................................................................ [ 66%]
    ........................................................................ [ 67%]
    ........................................................................ [ 69%]
    ........................................................................ [ 70%]
    ........................................................................ [ 72%]
    ........................................................................ [ 73%]
    ........................................................................ [ 75%]
    ........................................................................ [ 76%]
    ........................................................................ [ 78%]
    ........................................................................ [ 79%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 87%]
    ........................................................................ [ 88%]
    ........................................................................ [ 89%]
    ........................................................................ [ 91%]
    ................
    Command did not complete within its 600s timeout and was moved to the background (ID: beqr7fw65). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-296-factory-test-gaps/2aec6490-2

### Call 7

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-296-factory-test-gaps/2aec6490-2b71-41bc-b306-b9cf590e2a99/tasks/beqr7fw65.output; for i in $(seq 100); do grep -qE "passed|failed|error" "$f" && break; sleep 5; done; tail -15 "$f"
Exit: 0
Output:
    ........................................................................ [ 72%]
    ........................................................................ [ 73%]
    ........................................................................ [ 75%]
    ........................................................................ [ 76%]
    ........................................................................ [ 78%]
    ........................................................................ [ 79%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 87%]
    ........................................................................ [ 88%]
    ........................................................................ [ 89%]
    ........................................................................ [ 91%]
    ..................

### Call 8

Command:
    ps -eo pid,etime,pcpu,command | grep -E "pytest|claude -p|factory.py|sdlc.py" | grep -v grep | cut -c1-220 | head -30; uptime
Exit: 0
Output:
     9908       00:02   3.6 <path-to-clone>/.claude/worktrees/296-factory-test-gaps/.venv/bin/python <path-to-clone>/.claude/worktrees/296-factory-test-gaps/plugins/factory/scr
    10062       00:02   0.0 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.p
    10088       00:02  13.4 <home>/.cache/uv/environments-v2/sdlc-be4949f1be702364/bin/python <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.py close 001
    10391       00:02   0.3 <path-to-clone>/.claude/worktrees/296-factory-test-gaps/.venv/bin/python <path-to-clone>/.claude/worktrees/296-factory-test-gaps/plugins/factory/scr
    10694       00:02   0.0 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/scripts/s
    10717       00:02   7.0 <home>/.cache/uv/environments-v2/sdlc-cfc300426314c577/bin/python <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/scripts/sdlc.py preflight 003-cc
    10764       00:02   0.0 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.p
    10782       00:02  13.9 <home>/.cache/uv/environments-v2/sdlc-be4949f1be702364/bin/python <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.py close 001-bb
    10892       00:02   9.5 <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/.venv/bin/python <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/plugins/f
    11000       00:01   0.0 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/scripts/s
    11021       00:01   9.3 <home>/.cache/uv/environments-v2/sdlc-cfc300426314c577/bin/python <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/scripts/sdlc.py preflight 002-bb
    11044       00:01   0.0 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.p
    11065       00:01  16.8 <home>/.cache/uv/environments-v2/sdlc-be4949f1be702364/bin/python <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.py preflight 003-cc
    11250       00:01   0.0 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.p
    11271       00:01  14.1 <home>/.cache/uv/environments-v2/sdlc-be4949f1be702364/bin/python <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.py close 002
    11331       00:01   0.1 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.p
    11335       00:01   0.1 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.p
    11339       00:01  10.9 <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/.venv/bin/python <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/plugins/f
    11346       00:01   0.1 <home>/.local/share/mise/installs/uv/0.13.5/uv-aarch64-apple-darwin/uv run --quiet --script <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/sdlc.p
    17:49  up 15 days,  5:40, 2 users, load averages: 96.90 80.55 65.48

### Call 9

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-296-factory-test-gaps/2aec6490-2b71-41bc-b306-b9cf590e2a99/tasks/beqr7fw65.output; for i in $(seq 110); do grep -qE " passed| failed|rror" "$f" && break; sleep 5; done; tail -12 "$f"
Exit: 0
Output:
    ........................................................................ [ 76%]
    ........................................................................ [ 78%]
    ........................................................................ [ 79%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 87%]
    ........................................................................ [ 88%]
    ........................................................................ [ 89%]
    ........................................................................ [ 91%]
    ........................

### Call 10

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 40.99s

### Call 11

Command:
    uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 12

Command:
    ls .sdlc/work/296-factory-test-gaps/; grep -n "select\|\[tool.ruff" pyproject.toml
Exit: 0
Output:
    build
    intent.md
    plan.md
    runs
    26:[tool.ruff]
    30:[tool.ruff.lint]
    31:select = ["E", "F", "I", "UP", "B", "SIM"]

### Call 13

Command:
    tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-296-factory-test-gaps/2aec6490-2b71-41bc-b306-b9cf590e2a99/tasks/beqr7fw65.output
Exit: 0
Output:
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

