# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fd34e932-c733-4c0a-8f07-3f3d618c8188
Task: build

### Call 1

Command:
    ls .sdlc/work/350-landing-fix-in-own-folder && cat .sdlc/work/350-landing-fix-in-own-folder/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - No change to what the question asks or when.

    ## Open questions

    - Which documents count: the four named, or any tracked file in the folder outside `runs/`,
      `build/`, `reviews/` and `decisions.md`?

    ## Approach

    In `cmd_land_fix()`'s `--commit`, add to `fixed` the tracked paths changed under the change's
    folder that are its own documents (`checks.md`, `spec.md`, `plan.md`, `intent.md`), leaving out
    the run records; `_amend_record()` already amends the folder into the commit, and `_say_fixed()`
    then says the fix. Reword `_not_already_made()`'s "changed nothing outside the change's folder" to
    match. Add a test in `tests/test_land.py` (or `tests/test_train.py`, in-process) where the fix
    removes a `checks.md` section and the train reaches its gate, and one where only run records
    change and it still stops.
    ?? .sdlc/work/350-landing-fix-in-own-folder/
    e5853e5d File 2026-12-13-2
    45a12c25 Close 348-round-gate-narrower
    41c3fca2 The round gate runs only the tests a change can reach

### Call 2

Command:
    grep -n "def cmd_land_fix\|def _not_already_made\|def _amend_record\|def _say_fixed\|changed nothing outside" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2022:def _amend_record(root: Path, folder: Path, also: list[str] = ()) -> str | None:
    2269:def cmd_land_fix(root: Path, ident: str, ask: str | None, commit: bool) -> int:
    2388:def _say_fixed(root: Path, folder: Path, k: int, words: str) -> str | None:
    2425:def _not_already_made(root: Path, folder: Path, n: int) -> list[str]:
    2432:    nothing = "the builder changed nothing outside the change's folder"

### Call 3

Command:
    sed -n 2015,2070p plugins/factory/scripts/landing.py && echo ------- && sed -n 2260,2470p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if mine.get("fix"):
            return mine["fix"]
        old = state.get("fix")
        return old if old and old.get("change") == name else None


    def _train_fix(root: Path, folder: Path, opened: int | None = None, done: bool = False) -> None:
        """The fix a train stores for change `folder` (R9), marked as `land-fix` takes it: the round
        `--ask` opened, then done once `--commit` amended it in, so the train's `fix` step is taken
        once, and a loop killed between the two resumes past the `--ask`. On whichever form the state
        holds it (`_fix_of()`)."""
        named = train_names(root, folder)
        fix = _fix_of(named[0], folder.name) if named else None
        if not fix:
            return
        if opened is not None:
            fix["round"] = opened
        if done:
            fix["done"] = True
        write_train(root, named[0])

### Call 4

Command:
    grep -n "def checks_clearance\|def _run_loop\|RUN_STEPS\b =\|\"fix\"\|'fix'\|def checks_changed\|checks_since\|def _train_step\|def train_next" plugins/factory/scripts/*.py | head -50
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2834:                          **({"fix": stored[r["change"]]} if r["change"] in stored else {})}
    plugins/factory/scripts/landing.py:2998:            return done("fix", name, ask=fix["ask"], asked=fix.get("round") is not None)
    plugins/factory/scripts/landing.py:3342:    "arbitrate", "mend", "reask", "fix", "close", "stop", "done",
    plugins/factory/scripts/landing.py:3348:RUN_STEPS = {
    plugins/factory/scripts/landing.py:3362:    "fix": (
    plugins/factory/scripts/landing.py:3533:    if nxt == "fix" and reading.get("asked"):
    plugins/factory/scripts/landing.py:3629:def _run_loop(main: Path) -> int:
    plugins/factory/scripts/run_state.py:342:        out["next"], out["round"] = "fix", built
    plugins/factory/scripts/factory.py:5874:    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "fix", "gate", "recheck",
    plugins/factory/scripts/factory.py:5880:    "resolve": "resolve", "train-resolve": "resolve", "land-fix": "fix", "land-review": "review",
    plugins/factory/scripts/factory.py:5934:    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
    plugins/factory/scripts/factory.py:5943:    "spec", "build", "fix", "review", "arbitrate", "rework", "decided", "direct", "mend", "approve",
    plugins/factory/scripts/factory.py:5949:    "spec": "spec-writer", "build": "builder", "fix": "builder", "arbitrate": "arbiter",
    plugins/factory/scripts/factory.py:5957:    "spec": "spec", "approve": "build", "rework": "rework", "fix": "gate-fix", "mend": "mend",
    plugins/factory/scripts/factory.py:5973:TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    plugins/factory/scripts/factory.py:5977:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    plugins/factory/scripts/factory.py:6016:        "fix": {"main": "round rel"},
    plugins/factory/scripts/factory.py:6053:    **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
    plugins/factory/scripts/factory.py:6652:    if task == "fix":
    plugins/factory/scripts/factory.py:6655:            prompt_part("fix", "main", round=rnd, rel=rel),

### Call 5

Command:
    sed -n 1340,1440p plugins/factory/scripts/landing.py && echo ----- && sed -n 2960,3060p plugins/factory/scripts/landing.py && sed -n 3340,3380p plugins/factory/scripts/landing.py
Exit: 0
Output:
        "mend": (("agent", "{change}", "--task", "land-mend", "--role", "{role}"),),
        "fix": (
            ("land-fix", "{change}", "--ask", "{ask}"), ("agent", "{change}", "--task", "land-fix"),
            ("land-fix", "{change}", "--commit"),
        ),
        "close": (("land", "{change}", "--close"),),
    }  # fmt: skip


    # The one ejection the loop makes itself: a gate's fault, which the person's yes approved leaving
    # out ("the change at fault left out with why and the rest landed"). Every other cause pauses.
    RUN_EJECTS = ("gate",)


    # The steps that are the person's: a train that stops, `accept` when the reading doesn't clear
    # its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
    # the approver haven't both cleared; and `reask` (264), a fresh paid session of an agent whose
    # landing reply won't read after its mend. A cleared `accept` the loop runs itself, from
    # `RUN_STEPS`; a `reask` never.
    RUN_STOPS = ("accept", "stop", "reask")

### Call 6

Command:
    grep -n "changed nothing outside\|ALREADY MADE\|def test.*fix" tests/test_land.py tests/test_train.py | head -60
Exit: 0
Output:
    tests/test_land.py:4406:def test_ship_args_and_the_fix_share_one_untracked_list(tmp_path) -> None:
    tests/test_land.py:4424:def test_a_fix_commit_needs_an_ask(tmp_path, capsys) -> None:
    tests/test_land.py:4461:        ("Done.\n\n## Evidence\n$ true\nexit: 0\n", "doesn't say `FIX: ALREADY MADE`", None),
    tests/test_land.py:4471:        # 185 R17: `FIX: ALREADY MADE` named once across the refusals, each line short.
    tests/test_land.py:4497:def test_a_fix_already_made_goes_on_without_a_commit(tmp_path, capsys) -> None:
    tests/test_land.py:4498:    """181 R5: nothing edited, and the builder's report answers `FIX: ALREADY MADE` with its
    tests/test_land.py:4514:def test_a_fix_already_made_is_still_a_signal(tmp_path, capsys) -> None:
    tests/test_land.py:4530:def test_a_fix_asked_with_its_land_round_folder_gone_is_not_a_traceback(
    tests/test_land.py:4549:def test_a_fix_is_asked_by_its_line_in_decisions_md_never_on_a_command_line(
    tests/test_land.py:4584:def test_a_fix_at_landing_is_never_landed_by_auto_later(tmp_path, capsys) -> None:
    tests/test_land.py:5324:def test_a_fix_after_a_kept_round_counts_as_tried(tmp_path) -> None:
    tests/test_land.py:5496:def test_a_landing_fix_is_said_in_the_commit(tmp_path, capsys) -> None:
    tests/test_train.py:2760:def test_train_run_makes_the_stored_fix_once(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:2807:    "FIX: ALREADY MADE\n\naa.txt says it.\n\n## Evidence\n$ grep -c aa aa.txt\n1\nexit: 0\n"
    tests/test_train.py:2828:def test_a_train_fix_already_made_goes_on_to_the_gate(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:2855:def test_a_fix_the_gate_needs_is_made_before_the_gate(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:2919:def test_a_train_makes_a_fix_for_each_change_before_the_gate(tmp_path, capsys, monkeypatch):
    tests/test_train.py:2961:def test_train_begin_refuses_a_bad_fix(tmp_path, capsys, by, fixes, says) -> None:
    tests/test_train.py:2970:def test_a_train_state_with_one_top_level_fix_still_makes_it(tmp_path, capsys, monkeypatch):
    tests/test_train.py:4481:def test_a_kept_change_lands_through_a_fix_at_its_next_landing(tmp_path, capsys) -> None:

### Call 7

Command:
    sed -n 4424,4530p tests/test_land.py && echo ------ && sed -n 5496,5540p tests/test_land.py && echo ----- && sed -n 2740,2860p tests/test_train.py
Exit: 0
Output:
        assert (code, out.get("done")) == (0, True), (out, err)
        assert len(out["landed"]) == 2 and out["ejected"] == [], out
        one = trees[0].name
        steps = [ln.removeprefix("train: ") for ln in err.splitlines() if ln.startswith("train: ")]
        rest = steps[steps.index(f"fix {one}") + 1 :]
        kinds = [step.split()[0] for step in rest]
        assert "gate" in kinds and kinds.index("gate") < rest.index(f"review {one}"), steps
        assert "stopped" not in kinds, steps
        reviewed = {c["agent"] for c in calls() if c["change"] == trees[0].name}
        assert reviewed >= {f"reviewer-{r}" for r in REVIEWED}, reviewed
        assert _git(root, "show", f"{_closes(root)[trees[0].name]}:aa.txt") == "aa"


    @needs_uv
    def test_a_fix_the_gate_needs_is_made_before_the_gate(tmp_path, capsys, monkeypatch) -> None:
        """154: a check that fails until change one's file says `AA`, and the person's fix that
        makes it so: the reading names `fix` for one as soon as it is stacked, before any gate, so
        the tip's first gate is green and both land, none ejected, the fix in one's own commit."""
        root = _repo(tmp_path, check="grep -qx AA aa.txt")
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]

### Call 8

Command:
    grep -n "def fake_claude\|def _ready\|def _loop\|checks.md\|HARMLESS\|land-checks\|approver-checks\|def _repo" tests/test_train.py | head -50
Exit: 0
Output:
    3609:        _judged(folder, "CHECKS: HARMLESS\n", sha="f" * 64)
    3614:    assert said in found["why"] and "checks.md changed since the yes" in found["why"], found
    3620:    """185 R8: a current `CHECKS: HARMLESS` record, written by hand, for a file holding a command
    3624:    _judged(folder, "CHECKS: HARMLESS\n\nFine.\n")
    3637:    """185 R9: a reading names `accept` cleared as approved; `checks.md` is edited before the loop
    3654:    assert "checks.md changed since the yes" in stopped["reason"], stopped
    3661:    assert "checks.md changed since the yes" in stopped["reason"], stopped
    3668:    approver (`agent --task land-checks`), told the approved, current and changed checks; its
    3669:    reply is filed in `build/land-1.checks.md` under `Judged: <sha16>`; HARMLESS, the loop runs
    3678:            "approver": {"reply": "CHECKS: HARMLESS\n\nThe new check only greps bb.txt.\n"},
    3692:    record = _git(root, "show", f"{own}:{rel}/land-1.checks.md")
    3693:    assert record.startswith(f"Judged: {judged}\n\nCHECKS: HARMLESS"), record
    3701:    """185 R6: `agent --task land-checks` refuses a change no live train names, and one whose
    3702:    `checks.md` still hashes to what the yes covered; no session starts."""
    3708:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    3713:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    3715:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", "code", None)
    3717:    (_folder(tree) / "checks.md").unlink()  # removed after the yes: nothing left to judge
    3718:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    3719:    assert code == 1 and "checks.md is gone" in out["refusals"][0], out

### Call 9

Command:
    sed -n 324,380p tests/test_train.py && sed -n 2225,2250p tests/test_train.py && sed -n 3436,3460p tests/test_train.py && sed -n 3660,3700p tests/test_train.py && grep -n "def fake_claude" -A60 tests/*.py | grep -n "write\|reply\|def " | head -30
Exit: 0
Output:
        assert 'Says it: "grep -q bb bb.txt"' in asked_["prompt"], asked_["prompt"]
        assert 'Its file: "test -f bb.txt"' in asked_["prompt"], asked_["prompt"]
        own = _closes(root)[trees[1].name]
        rel = f".sdlc/work/{trees[1].name}/build"
        record = _git(root, "show", f"{own}:{rel}/land-1.checks.md")
        assert record.startswith(f"Judged: {judged}\n\nCHECKS: HARMLESS"), record
        accept = _git(root, "show", f"{own}:{rel}/land-accept.md")
        assert accept.startswith("ACCEPT: PASS") and accept.count("## Attempt") == 2, accept
        assert "Says it: exit 0, passed" in accept, accept


    @needs_uv
    def test_land_checks_refuses_outside_a_changed_train_change(tmp_path, capsys, monkeypatch):
    1:tests/train_driver.py:288:def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):
    4:tests/train_driver.py-291-    does: `reply`, its text (a passing one by default); `write`, files to write in its worktree;
    6:tests/train_driver.py-293-    the first call writes it and `<flag>.started`, then waits for good; `once`, the entry used
    7:tests/train_driver.py-294-    on the agent's first call in that worktree alone, every later call replying `then_reply` (a
    13:tests/train_driver.py-300-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    15:tests/train_driver.py-302-    (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
    21:tests/train_driver.py-308-    def calls() -> list[dict]:

### Call 10

Command:
    grep -n "def drive_train" -A50 tests/train_driver.py && sed -n 288,330p tests/train_driver.py && grep -n "write" tests/train_driver.py | sed -n 1,40p
Exit: 0
Output:
        return calls
    51:    (folder / "reviews" / f"land-{n}" / factory.VERIFIED).write_text(
    83:    `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed`;
    91:    judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
    159:            path.write_text(f"Judged: {judged}\n\n{reply}", encoding="utf-8")
    167:                    reply.write_text(verdict(factory, role), encoding="utf-8")
    181:                    reply.write_text(verdict(factory, role), encoding="utf-8")
    184:                    f.write(f"{role} land-{n}\n")
    193:                    reply.write_text(verdict(factory, role), encoding="utf-8")
    195:                    f.write(f"{role} land-{n} reask\n")
    256:for path, text in (entry.get("write") or {}).items():
    258:    (cwd / path).write_text(text, encoding="utf-8")
    262:        flag.write_text("blocking\\n", encoding="utf-8")
    263:        Path(entry["block"] + ".started").write_text("started\\n", encoding="utf-8")
    270:    f.write(json.dumps({"agent": agent, "change": cwd.name, "start": start, "end": time.time(),
    291:    does: `reply`, its text (a passing one by default); `write`, files to write in its worktree;
    293:    the first call writes it and `<flag>.started`, then waits for good; `once`, the entry used
    300:    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    302:    (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")

### Call 11

Command:
    grep -n "def session_edits" -A40 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    4241-        digest = hashlib.sha256(was).hexdigest() if was is not None else "missing"
    4242-        text += "" if not text or text.endswith("\n\n") else "\n" if text.endswith("\n") else "\n\n"
    4243-        text += f"EDITED: {rel}\nBY: {role}, task {task}, session {session}\nWAS: {digest}\n"
    4244-        if was is not None and rel != EDITED.as_posix():
    4245-            # A session id is read from `runs/<agent>.sessions`, which the agent can edit.
    4246-            tag = re.sub(r"[^A-Za-z0-9-]", "_", session)
    4247-            copy = Path("runs") / f"{Path(rel).name}.{tag}.before"
    4248-            (folder / copy).parent.mkdir(parents=True, exist_ok=True)
    4249-            (folder / copy).write_bytes(was)
    4250-            text += f"COPY: {copy.as_posix()}\n"
    4251-    names = ", ".join(changed)
    4252-    stop = f"the {role} changed {names} in its own session ({task}), which no agent may"
    4253-    try:
    4254-        _vouch(root, folder, path, text)
    4255-    except OSError as e:
    4256-        return f"{stop}; and its record couldn't be written: {e}"
    4257-    path.parent.mkdir(parents=True, exist_ok=True)
    4258-    path.write_text(text, encoding="utf-8", newline="\n")
    4259-    return f"{stop}: see {EDITED.as_posix()}"
    4260-

### Call 12

Command:
    grep -n "^WATCHED\|^EDITED" -A4 plugins/factory/scripts/factory.py; grep -rn "intent.md" plugins/factory/scripts/landing.py | grep -n "write\|stamp" | head
Exit: 0
Output:
    4201:EDITED = Path("runs") / "edited.md"
    4202-# The files no agent may change in its own session: the person's answers, the approved spec, the
    4203-# record of an edit to either, so a later session can't clear a stop by removing it, and the note
    4204-# of a reply whose evidence record couldn't be written, so a session can't put back a version the
    4205-# ledger vouched before its latest line (`evidence.UNRECORDED`, 298 R6).
    4206:WATCHED = ("decisions.md", "spec.md", EDITED.as_posix(), "runs/unrecorded")
    4207-
    4208-
    4209-def watched_texts(folder: Path) -> dict[str, bytes | None]:
    4210-    """Each of `WATCHED` as it stands in change `folder`, its bytes, or None when it isn't there."""

### Call 13

Command:
    grep -n '"intent.md"' plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7481:    return (path.parents[1] / "templates" / "intent.md").as_posix() if path else "intent.md"
    plugins/factory/scripts/factory.py:7711:    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:7812:NIT_SECTIONS = (("intent.md", "## Approach"), ("spec.md", "## Requirements"))
    plugins/factory/scripts/factory.py:7896:    rel = (folder / "intent.md").relative_to(root).as_posix()
    plugins/factory/scripts/factory.py:7907:    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:8039:    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:8806:    path = folder / "intent.md"
    plugins/factory/scripts/factory.py:8999:    path, heading = (folder / "intent.md", "## Approach") if tier == 1 else (
    plugins/factory/scripts/factory.py:9018:    path = folder / "intent.md"
    plugins/factory/scripts/factory.py:9116:    shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
    plugins/factory/scripts/factory.py:9193:    intent = folder / "intent.md"
    plugins/factory/scripts/factory.py:9337:    intent = change / "intent.md"
    plugins/factory/scripts/landing.py:659:    path = folder / "intent.md"
    plugins/factory/scripts/landing.py:1451:    meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    plugins/factory/scripts/landing.py:1508:    stage = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage")
    plugins/factory/scripts/landing.py:1534:    text = (folder / "intent.md").read_text(encoding="utf-8")
    plugins/factory/scripts/landing.py:1691:    out["meta"] = meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    plugins/factory/scripts/landing.py:1783:        if not _set_impact(folder / "intent.md", impact):
    plugins/factory/scripts/landing.py:2325:    meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    plugins/factory/scripts/landing.py:4061:        text = (folder / "intent.md").read_text(encoding="utf-8")

### Call 14

Command:
    for l in 1048 2862 5508 5736 8800 9014; do sed -n "${l},$((l+8))p" plugins/factory/scripts/factory.py; echo ----; done; sed -n 652,665p plugins/factory/scripts/landing.py
Exit: 0
Output:
        path = folder / "intent.md"
        have = depends_ids(path.read_text(encoding="utf-8")) if path.is_file() else []
        values = {int(h) for h in have if h.isdigit()}
        return [n for n in group_depends(ids, seeds) if int(n) not in values]

    ----
            lines += [green if state["green"] else "gate: not cleared" for _ in reasons]
        return lines


    def intent_parts(folder: Path) -> dict:
        """What change `folder` is, quoted from its `intent.md`, never summarised: its `# ` title less
        its `NNN — ` number, and its Problem and Outcome as written; each empty when it has none."""
        path = folder / "intent.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        title = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), "")
        return {
            "title": re.sub(r"^\d+\s+—\s+", "", title),
            "problem": factory._section(text, "## Problem").strip(),
            "outcome": factory._section(text, "## Outcome").strip(),

### Call 15

Command:
    grep -n "^def _ready\|^def _asked\|^FIX_WORDS\|^def _folder\|^MADE_REPORT" -A12 tests/test_land.py | head -80
Exit: 0
Output:
    481-    )
    482-
    483-
    --
    4170:FIX_WORDS = "keep the second line as TWO"
    4171-
    4172-
    4173:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    4174-    """The person's words for a fix, as the land skill writes them: a ticked line at the end of
    4175-    the change's `decisions.md`, whose id, never the words, reaches the command line."""
    4176-    path = folder / "decisions.md"
    4177-    head = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"
    4178-    line = f"- [x] {ident} (person, {kind}): {words}\n"
    4179-    if line not in head:
    4180-        path.write_text(head + line, encoding="utf-8", newline="\n")
    4181-    return ident
    4182-
    4183-
    4184-def _builder_edits(tree: Path, captured: dict):
    4185-    """A stand-in for `claude -p`: the builder's session edits README.md and replies."""

### Call 16

Command:
    uv run --group dev pytest -q tests/test_land.py -k test_a_fix_to_the_changes_own_documents_is_a_fix 2>&1 | tail -15
Exit: 0
Output:
            assert _run(capsys, L.cmd_land_fix, tree, "001", _asked(folder), False)[0] == 0
            (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs" / "builder.sessions").write_text("s-9\n", encoding="utf-8")
            (folder / "build" / "land-1.notes").write_text("a record\n", encoding="utf-8")
            _asked(folder, "a later word", "R2", "direction")
            code, out = _run(capsys, L.cmd_land_fix, tree, "001", None, True)
    >       assert code == 1 and "changed no file" in out["refusals"][0], out
    E       AssertionError: {'change': '001-docs', 'refusals': ["the builder changed nothing outside the change's folder, and wrote no report (build/land-1.md)"]}
    E       assert (1 == 1 and 'changed no file' in "the builder changed nothing outside the change's folder, and wrote no report (build/land-1.md)")

    tests/test_land.py:5545: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix[intent.md-False]
    FAILED tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix[plan.md-True]
    2 failed, 183 deselected in 5.74s

### Call 17

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_land.py'
    s=open(p).read()
    s=s.replace('assert code == 1 and "changed no file" in out["refusals"][0], out','assert code == 1 and "changed nothing but" in out["refusals"][0], out')
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "changed nothing but" tests/test_land.py
Exit: 0
Output:
    5545:    assert code == 1 and "changed nothing but" in out["refusals"][0], out

### Call 18

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    land-fix`) and then every reviewer at the run's depth. `commit`: amend what the builder
        changed outside the folder (`fixed`) into the change's commit through `_amend_record()`, so
        the new `HEAD` is gated again before its review: every tracked path, and each untracked one'''
    new='''    land-fix`) and then every reviewer at the run's depth. `commit`: amend what the builder
        changed (`fixed`) into the change's commit through `_amend_record()`, so the new `HEAD` is
        gated again before its review: each of the change's own `FIX_DOCS` it changed or added, never
        a run record beside them (350), every tracked path outside the folder, and each untracked one'''
    assert old in s; s=s.replace(old,new)
    old='''    nothing = "the builder changed nothing outside the change's folder"'''
    new='''    nothing = "the builder changed nothing but the change's run records"'''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline="\\n" if False else "\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "test_a_fix_to_the_changes_own_documents_is_a_fix or test_a_fix_commit_needs_an_ask or test_a_landing_fix_is_said or already_made" 2>&1 | tail -5
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 179 deselected in 14.98s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_land.py -k test_a_fix_to_the_changes_own_documents_is_a_fix 2>&1 | grep -E "^E  .*refusals|passed|failed" | head -4
Exit: 0
Output:
    2 failed, 183 deselected in 3.76s

### Call 20

Command:
    grep -n "^def _closes\|^REVIEWED\|^from\|^import" tests/test_train.py | head -20 && sed -n 3462,3480p tests/test_train.py
Exit: 0
Output:
    30:from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    31:from uv_run import uv_script
    47:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
        """185 R1: `--begin` records each change's `checks_sha` (its `checks.md`'s sha256, or null
        with none) and its `checks`, each name and command as `sdlc.py preflight` gives them."""
        root = _repo(tmp_path, check="true")
        checked = _ready(root, "checked", {"checked.txt": "checked\n"})
        plain = _ready(root, "plain", {"plain.txt": "plain\n"})
        path = _checks(
            checked, ("Its file", "test -f checked.txt"), ("Says it", "grep -q c checked.txt")
        )
        _begin(root, capsys, "person")
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        mine, other = state["changes"][checked.name], state["changes"][plain.name]
        assert mine["checks_sha"] == _sha(path), mine
        assert mine["checks"] == [
            {"name": "Its file", "command": "test -f checked.txt"},
            {"name": "Says it", "command": "grep -q c checked.txt"},
        ]
        assert other["checks_sha"] is None and other["checks"] == [], other

### Call 21

Command:
    grep -n "^def _closes" -A12 tests/test_train.py
Exit: 0
Output:
    758:def _closes(root: Path) -> dict[str, str]:
    759-    """Each landed change's own commit, by name, from its `Close` on the first-parent line."""
    760-    log = _git(root, "log", "--first-parent", "--format=%H %s", "main").splitlines()
    761-    return {
    762-        line.split(" ", 1)[1][len("Close ") :]: _git(root, "rev-parse", f"{line.split()[0]}^")
    763-        for line in log
    764-        if line.split(" ", 1)[1].startswith("Close ")
    765-    }
    766-
    767-
    768-@needs_uv
    769-def test_a_green_train_of_three_gates_once(tmp_path, capsys) -> None:
    770-    """R5: a train of three with no red gate, no fix and no move runs the base branch's check

### Call 22

Command:
    uv run --group dev pytest -q tests/test_train.py -k test_a_train_fix_that_removes_a_check_reaches_the_gate 2>&1 | tail -25
Exit: 0
Output:
                elif nxt == "reask":
                    n = out["verdict"]["round"]
                    for role in out["verdict"]["reask"]:
                        again = reask or mend
                        if again is not None:
                            again(folder, n, role)
                        else:
                            reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                            reply.write_text(verdict(factory, role), encoding="utf-8")
                        with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
                            f.write(f"{role} land-{n} reask\n")
                elif nxt == "fix":
    >               assert fix is not None, out
                           ^^^^^^^^^^^^^^^
    E               AssertionError: {'under_way': True, 'next': 'fix', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-222/test_a_train_fix_that_removes_0/host/.claude/worktre

    tests/train_driver.py:197: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate
    1 failed, 264 deselected in 5.81s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_train.py -k test_a_train_fix_that_removes_a_check_reaches_the_gate 2>&1 | tail -25
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 264 deselected in 17.34s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_train.py -k test_a_train_fix_that_removes_a_check_reaches_the_gate 2>&1 | grep -oE "changed nothing but[^\"']*|[0-9]+ (passed|failed)" | head -3
Exit: 0
Output:
    1 failed

### Call 25

Command:
    git grep -n "changed nothing outside\|nothing outside the change's folder\|outside the change's folder" -- ':!.sdlc/work' | grep -iv "untracked outside\|uncommitted outside" | head
Exit: 0
Output:
    docs/REFERENCE.md:1103:untracked file outside the change's folder and `.sdlc/last-id`, and `decisions`, a factory run's
    plugins/factory/scripts/factory.py:67:Nothing is written outside the change's folder, and nothing under `.git/`, but by the landing and
    plugins/factory/scripts/landing.py:90:        "its worktree holds edits outside the change's folder ({rest}): commit or remove them, "
    plugins/factory/scripts/landing.py:2026:    dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
    plugins/factory/skills/spec/SKILL.md:142:- Committing, pushing, or anything outside the change's folder.
    scripts/sdlc.py:5357:                f"⚠  --add {p}: not an untracked file outside the change's folder, or named by "
    scripts/sdlc.py:5449:        help="an untracked file outside the change's folder to stage with it; repeatable",
    scripts/sdlc.py:5727:            "uncommitted paths outside the change's folder, to commit or discard first: "
    skills/drop/SKILL.md:42:change goes to `/sdlc:close`, and uncommitted work outside the change's folder is the human's to
    skills/drop/SKILL.md:126:- Committing or discarding work outside the change's folder. The human decides what to keep.

### Call 26

Command:
    git grep -n -i "land-fix\|a fix at landing\|ALREADY MADE" -- plugins/factory/README.md plugins/factory/skills docs | head -20
Exit: 0
Output:
    docs/REFERENCE.md:1355:clone already made. A refused notes push (`notes_push_failed`) doesn't fail the publish, but until
    plugins/factory/README.md:181:  and every reviewer at its depth reads it before it lands; a builder that finds it already made
    plugins/factory/README.md:182:  edits nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate
    plugins/factory/README.md:628:  build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
    plugins/factory/README.md:981:under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`,
    plugins/factory/skills/land/SKILL.md:288:  resolution, if it had one), before any gate: `land-fix <NNN> --ask R<n>`, the change's own
    plugins/factory/skills/land/SKILL.md:289:  builder (`agent <NNN> --task land-fix`), `land-fix <NNN> --commit`; the train then stacks what
    plugins/factory/skills/land/SKILL.md:291:  A builder that finds the fix already made edits nothing and answers `FIX: ALREADY MADE` with its

### Call 27

Command:
    sed -n 176,186p plugins/factory/README.md; sed -n 286,294p plugins/factory/skills/land/SKILL.md; grep -n "fix\b.*prompt\|land-fix" plugins/factory/scripts/factory.py | grep -i "prompt_part\|\"land-fix\":" | head
Exit: 0
Output:
      edits nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate
      and that review all the same. Your words for it go into the change's
      `decisions.md` as a ticked `(person, fix)` line, never on a command line, and a fix that
      changed something is said in its commit, `Fixed while landing (land-<n>): <the words>`. A
      change ejected because its landing review kept changes isn't shipped by hand: its next landing
      of the file it judged; `CHECKS: HARMLESS` clears them, anything else stops at `accept`.
    - **`fix`**: each stored fix, once, as soon as its change sits in the stack (after its conflict's
      resolution, if it had one), before any gate: `land-fix <NNN> --ask R<n>`, the change's own
      builder (`agent <NNN> --task land-fix`), `land-fix <NNN> --commit`; the train then stacks what
      is above it on the fixed commit, so the tip's gate and every reviewer at the run's depth read it.
      A builder that finds the fix already made edits nothing and answers `FIX: ALREADY MADE` with its
      `## Evidence`: `--commit` then amends nothing (`already_made`) and the train goes on to the gate
      and the review as for any fix; with no such answer, an empty fix still stops.
      A fix made while landing stays a signal for the change, so a later landing never passes it by
    5880:    "resolve": "resolve", "train-resolve": "resolve", "land-fix": "fix", "land-review": "review",
    5952:    "train-resolve": "resolver", "land-fix": "builder", "land-arbitrate": "arbiter",
    5958:    "land-mend": "mend", "resolve": "land", "train-resolve": "land", "land-fix": "land",
    6039:        "land-fix": {"main": "ask"},
    7057:    if task == "land-fix":
    7061:            head + prompt_part("land-fix", "main", ask=ask) + f"\n\n{check_line(folder)}",

### Call 28

Command:
    grep -rn "land-fix" plugins/factory/prompts 2>/dev/null | head; grep -n "def prompt_part" -A10 plugins/factory/scripts/factory.py | head -15
Exit: 0
Output:
    plugins/factory/prompts/land-fix.md:1:# land-fix
    6122:def prompt_part(name: str, key: str, /, **values: object) -> str:
    6123-    """Part `key` of prompt file `name`, its placeholders filled with `values`, each as it is: the
    6124-    filled text is never read for placeholders. `_task()` has refused a file that doesn't match
    6125-    before any part is asked for, so a mismatch here is the script's own bug. `name` and `key`
    6126-    are positional, so a placeholder may be called either."""
    6127-    parts = _prompt_file(name)
    6128-    if isinstance(parts, str):
    6129-        raise ValueError(parts)
    6130-    if values.keys() != PROMPT_PARTS[name][key]:
    6131-        raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
    6132-    return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})

### Call 29

Command:
    cat plugins/factory/prompts/land-fix.md
Exit: 0
Output:
    # land-fix

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    The person asked for a fix while landing this change: ${ask} Make it, editing only what the fix needs; run no git command, then report what you changed, ending with ## Evidence. If what it asks for already holds, edit nothing: give FIX: ALR

### Call 30

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  edits nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate
      and that review all the same. Your words'''
    new='''  edits nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate
      and that review all the same. An edit to the change's own `checks.md`, `plan.md` or `intent.md`
      is a fix like any other (its run records never are; `spec.md` stops the run, as any agent's
      edit to it does), and a changed `checks.md` goes to the approver before it runs. Your words'''
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    old='''  and the review as for any fix; with no such answer, an empty fix still stops.'''
    new='''  and the review as for any fix; with no such answer, an empty fix still stops. An edit to the
      change's own `checks.md`, `spec.md`, `plan.md` or `intent.md` is a fix (`FIX_DOCS`), never its
      run records; a `checks.md` it changed goes through `checks` before any `accept`.'''
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/README.md            |  4 +++-
     plugins/factory/scripts/landing.py   | 14 +++++++++---
     plugins/factory/skills/land/SKILL.md |  4 +++-
     tests/test_land.py                   | 33 +++++++++++++++++++++++++++
     tests/test_train.py                  | 44 ++++++++++++++++++++++++++++++++++++
     5 files changed, 94 insertions(+), 5 deletions(-)

### Call 31

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 32

Command:
    python3 - <<'EOF'
    p='.sdlc/work/350-landing-fix-in-own-folder/plan.md'
    s=open(p).read()
    old=s[s.index("  - `_not_already_made()`'s wording"):s.index("  - The docstring")]
    new='''  - `_not_already_made()`'s wording: "changed nothing outside the change's folder" becomes "the
        builder changed nothing but the change's run records", kept under the 160-char line bound
        the tests pin.
    '''
    s=s.replace(old,new)
    s=s.replace('''  hash differs from the `checks_sha` the yes covered, and the train's existing `checks` step (the
      read-only list, the approver's `CHECKS: HARMLESS`) gates it before any `accept`.''','''  hash differs from the `checks_sha` the yes covered, and the train's existing `checks` step (the
      read-only list, the approver's `CHECKS: HARMLESS`) gates it before any `accept`.
    - `plugins/factory/README.md` and `plugins/factory/skills/land/SKILL.md`: one sentence each on
      what counts as a fix. `spec.md` stays in `FIX_DOCS`, but a builder's edit to it is still the
      `runs/edited.md` stop (`WATCHED`), so the docs name only the other three.''')
    s=s.replace('''1. **The documents count, the records don't** (unit, `tests/test_land.py`): red with a fix that
       edits only `checks.md`, refused today;''','''1. **The documents count, the records don't** (unit, `tests/test_land.py`): red with a fix that
       edits only `intent.md` (tracked) or adds `plan.md` (new), refused today;''')
    open(p,'w',newline="\n").write(s)
    EOF
    sed -n 1,30p .sdlc/work/350-landing-fix-in-own-folder/plan.md
Exit: 0
Output:
        anything else) never count. Reuses `_status_entries()`, and `_amend_record()`, which already
        stages the whole folder, so the documents need not be in its `also`; `_say_fixed()` then says
        the fix as for any other.
      - `_not_already_made()`'s wording: "changed nothing outside the change's folder" becomes "the
        builder changed nothing but the change's run records", kept under the 160-char line bound
        the tests pin.
      - The docstring of `cmd_land_fix()` says the documents count.
    - No change to `checks_clearance()`: a fix that edits `checks.md` amends it into the commit, so its
      hash differs from the `checks_sha` the yes covered, and the train's existing `checks` step (the
      read-only list, the approver's `CHECKS: HARMLESS`) gates it before any `accept`.
    - `plugins/factory/README.md` and `plugins/factory/skills/land/SKILL.md`: one sentence each on
      what counts as a fix. `spec.md` stays in `FIX_DOCS`, but a builder's edit to it is still the
      `runs/edited.md` stop (`WATCHED`), so the docs name only the other three.

    ## Work order

    1. **The documents count, the records don't** (unit, `tests/test_land.py`): red with a fix that
       edits only `intent.md` (tracked) or adds `plan.md` (new), refused today; green with `FIX_DOCS`. Same test: only `runs/`,
       `build/` and `decisions.md` changed still refuses, with the new wording.
    2. **A train whose fix removes a `checks.md` section lands** (`tests/test_train.py`, `train

### Call 33

Command:
    uv run --group dev pytest -q tests/test_land.py -k "fix" -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 10.52s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_train.py -k "fix or checks" -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 55.02s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 40%]
    ........................................................................ [ 53%]
    ........................................................................ [ 67%]
    ........................................................................ [ 80%]
    ........................................................................ [ 93%]
    .................................                                        [100%]
    537 passed in 1.77s

### Call 36

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

