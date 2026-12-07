# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 27a88a83-2891-4e0a-895d-69884e7ad116
Task: build

### Call 1

Command:
    ls .sdlc/work/301-missing-verdict-mends && cat .sdlc/work/301-missing-verdict-mends/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      one `VERDICT:` or `DECISION:` line first; the mend cause is recorded as today's `verdict-lines`
      (or the decision's) cause, so the retrospective counts it.
    - A missing reply file is still `missing` (the role runs), and every other stop keeps its way.
    - Each case has a test that fails on today's code: a verdict-less review and a late decision line
      each read as `mend`, then `reask` after one mend, then `hand`.

    ## Approach

    - Count a reply that `_no_verdict()` (or the decision's no-decision problem) names as a reply in
      `run_state.py`'s `replies`, so the existing ladder takes it, and route its mend through the same
      `--task mend --role` path the disagreeing case uses, the prompt saying which shape the script
      found.
    - Keep `preamble()` and `decision_preamble()` as they are for the disagreeing case; add the
      missing and late cases beside them rather than widening their meaning.
    - **Moves O6:** a run stops for a person only when a role has been asked again and still can't
      answer in the shape the script reads.
    ?? .sdlc/work/301-missing-verdict-mends/
    3efe09ad File 2026-12-07-28
    e90673cc Close 294-open-a-waiting-seed-held
    695ed58e A seed waiting on opened seeds can be opened now and held on their changes

### Call 2

Command:
    cd plugins/factory/scripts && ls && wc -l run_state.py factory.py && grep -n "_no_verdict\|def preamble\|decision_preamble\|MEND_MARKERS\|replies\|def opening\|no_decision\|holds no" run_state.py factory.py | head -80; ls ../../../.sdlc/work/301-missing-verdict-mends/runs
Exit: 0
Output:
    factory.py:5922:            replies.append(text)
    factory.py:5923:    return replies, results
    factory.py:5929:    """Run one headless agent session and return its exit, its replies in order (`_stream()`),
    factory.py:5947:    replies, results = _stream(done.stdout or "")
    factory.py:5950:    if done.returncode or not results or results[-1].get("is_error") or not replies:
    factory.py:5954:    return 0, replies, None, figures, calls
    factory.py:5962:    replies `agent` files, never what the reply says: `verdicts` and `land-verdicts` still read
    factory.py:6455:MEND_MARKERS = (
    factory.py:6457:    ("holds no VERDICT", "verdict-lines"), (evidence.EVIDENCE_NO_SECTION, "no-evidence"),
    factory.py:6467:    `MEND_MARKERS` cause, every arbiter problem `arbiter-answers`, one of no known shape `other`,
    factory.py:6473:        else next((cause for marker, cause in MEND_MARKERS if marker in p), "other")
    factory.py:6902:    code, replies, problem, figures, *streamed = _claude(argv, root)
    factory.py:6915:    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    factory.py:6917:    reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    factory.py:6920:    # its full name (`_own_folder()`), and holds no shape the repo's scan refuses (`_defused()`).
    factory.py:7064:    code, replies, problem, figures, *_ = _claude(argv, main)
    factory.py:7072:    reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    factory.py:8359:    code, replies, problem, figures, *_ = _claude(argv, main)
    factory.py:8366:    reply = next((r for r in reversed(replies) if holds(role, r)), replies[-1])
    builder.sessions

### Call 3

Command:
    sed -n 1955,2075p factory.py; sed -n 2255,2290p factory.py; sed -n 6440,6480p factory.py
Exit: 0
Output:
        (evidence.CITED_RED_RUN, "red-run"),
    )  # fmt: skip


    def mend_causes(role: str, problems: list[str]) -> list[str]:
        """The causes of a mend or reask of `role` answering `problems` (290 R3): each problem's
        `MEND_MARKERS` cause, every arbiter problem `arbiter-answers`, one of no known shape `other`,
        and `other` alone when no problem names the reply. Each cause once, in `MEND_CAUSE_NAMES`
        order. Pure: `agent` records it in `runs/mend-causes`, which nothing in the run reads."""
        found = {
            "arbiter-answers"
            if role == "arbiter"
            else next((cause for marker, cause in MEND_MARKERS if marker in p), "other")
            for p in problems
        } or {"other"}
        return [c for c in MEND_CAUSE_NAMES if c in found]


    def mend_problems(
        root: Path, folder: Path, cfg: dict, state: dict, task: str, target: Path

### Call 4

Command:
    sed -n 6370,6440p factory.py; grep -n "decision_preamble\|preamble(" factory.py landing.py autopilot.py | grep -v "^factory.py:204"; grep -rn "\"verdict\"\|'verdict'\|\[mend\|mend\." ../ -l --include=*.md --include=*.py --include=*.toml | head
Exit: 0
Output:
            where = f"build/round-{state['built']}.md"
            told = evidence_mend(state["problems"], where)
            own = prompt_part("reask", "builder", rel=rel, round=state["built"])
            return f"{head}{own} {told}", folder / where, False
        if role in ("approver", "arbiter"):
            task = "approve" if role == "approver" else "arbitrate"
            own = _task_prompt(
                root, folder, {**state, "next": task, "round": reviewed}, task, role, None
            )
            mend = _task_prompt(root, folder, state, "mend", role, None)
            if isinstance(own, str) or isinstance(mend, str):
    factory.py:3544:    missing `## Evidence`, verdict lines that disagree in the last round (`preamble()`), the
    factory.py:3546:    (`decision_preamble()`), with the roles that have a mend left in `mend`; when every such reply
    factory.py:5856:    return bool(rnd) and role in REVIEWERS and preamble(reply)
    factory.py:6447:        if preamble(reply)
    factory.py:6617:        if preamble(where / f"{role}.md"):
    factory.py:6639:        elif preamble(where / f"{role}.md"):
    factory.py:6847:    resumed = resumed or bool(task == "land-mend" and (role == "arbiter" or preamble(target)))
    landing.py:3790:            if factory.preamble(file):
    (eval):1: no matches found: --include=*.md

### Call 5

Command:
    sed -n 5840,5860p factory.py; sed -n 6590,6660p factory.py; sed -n 6835,6850p factory.py; sed -n 3770,3800p landing.py; grep -n "def prompt_part" -A25 factory.py | head -40
Exit: 0
Output:
    5682-    if isinstance(parts, str):
    5683-        raise ValueError(parts)
    5684-    if values.keys() != PROMPT_PARTS[name][key]:
    5685-        raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
    5686-    return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})
    5687-
    5688-
    5689-# The person's words for a revised spec draft, written to `decisions.md` before the run's gate:
    5690-# the only way free text reaches an agent session, never through a shell argument.
    5691-REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    5692-
    5693-
    5694-def read_revision(folder: Path, ident: str) -> str | None:
    5695-    """The person's words for revision `ident` (`R1`) in `decisions.md`, or None."""
    5696-    path = folder / "decisions.md"
    5697-    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    5698-        m = REVISION_RE.match(line)
    5699-        if m and m.group(1) == ident:
    5700-            return m.group(2)
    5701-    return None

### Call 6

Command:
    cd .. && ls; cat prompts/mend.md 2>/dev/null || find . -name "mend.md"; grep -n '"mend"' scripts/factory.py | head
Exit: 0
Output:
    Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a line i

    ## reason

    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and neve

    ## arbitrate

    The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.
    3372:    out = {"next": "mend", "round": rnd, "limit": old.get("limit"), "role": role,
    5371:PURPOSES = ("spec", "build", "rework", "gate-fix", "mend", "rerun", "land")
    5372:WASTE = ("rework", "gate-fix", "mend", "rerun", "ejected", "dropped")
    5374:    "build", "rework", "review", "arbitrate", "approve", "mend", "land-review", "land-arbitrate",
    5431:    "review", "mend", "arbitrate", "close", "eject",
    5437:    "land-arbitrate": "arbitrate", "land-mend": "mend", "land-checks": "recheck",
    5438:    "land-reask": "mend",
    5447:    "mend": "rerun /sdlc-factory:build {id}, or /sdlc:ship {id}",
    5458:    "mend": (
    5498:    "spec", "build", "fix", "review", "arbitrate", "rework", "decided", "direct", "mend", "approve",

### Call 7

Command:
    cd ../.. && grep -n "PROMPT_PARTS\b" plugins/factory/scripts/factory.py | head -3; grep -n "^DECISION_RE\|^VERDICT_RE" plugins/factory/scripts/factory.py; grep -rln "preamble" tests/ plugins/factory/README.md docs/ | head; grep -n "def test.*preamble\|def test.*disagree" tests/*.py | head -30
Exit: 0
Output:
    5559:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    5627:    (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
    5630:    declared = PROMPT_PARTS[name]
    301:VERDICT_RE = re.compile(r"^VERDICT: (PASS|CHANGES)\s*$")
    308:DECISION_RE = re.compile(r"^DECISION: (READY|ESCALATE)\s*$")
    tests/test_factory_agent.py
    tests/test_train.py
    tests/test_prompts.py
    tests/test_modules.py
    tests/test_factory_seed.py
    tests/test_factory_agent.py:540:def test_a_reviewer_s_disagreeing_verdicts_are_mended_by_the_same_reviewer(
    tests/test_factory_agent.py:580:def test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver(
    tests/test_release.py:312:def test_version_files_that_disagree_or_hold_two_lines_are_problems(tmp_path: Path) -> None:
    tests/test_land.py:3059:def test_a_landing_verdict_that_disagrees_is_mended(tmp_path, capsys) -> None:

### Call 8

Command:
    sed -n 5559,5575p plugins/factory/scripts/factory.py; sed -n 480,680p tests/test_factory_agent.py; grep -n "preamble" tests/test_prompts.py tests/test_modules.py tests/test_train.py tests/test_factory_seed.py | head
Exit: 0
Output:
        )
        calls = []
        monkeypatch.setattr(
            factory,
            "_claude",
            lambda argv, cwd: calls.append(argv) or (0, ["Built again."], None, None),
        )
        assert _verdicts(root, capsys)["mend"] == ["builder"]
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 0, out
    tests/test_modules.py:136:    "decision_preamble",
    tests/test_prompts.py:94:        self.preamble = False
    tests/test_prompts.py:108:        mp.setattr(factory, "preamble", lambda path: self.preamble)
    tests/test_prompts.py:282:    c.preamble = role == "code"
    tests/test_prompts.py:292:    c.preamble = role == "code"
    tests/test_prompts.py:299:    c.preamble = role == "code"
    tests/test_prompts.py:352:    c.preamble = role == "code"
    tests/test_train.py:875:    verdict after a preamble alone is read, as `opening()` says); mended once, it does so again,
    tests/test_train.py:3399:    ids=["harmless", "escalate", "unreadable", "disagreeing", "preamble", "missing", "stale"],
    tests/test_factory_seed.py:424:    assert out["preamble"] == "Here is the draft."

### Call 9

Command:
    sed -n 80,135p tests/test_prompts.py; sed -n 270,360p tests/test_prompts.py; sed -n 3050,3110p tests/test_land.py
Exit: 0
Output:
    @needs_uv
    def test_a_landing_mend_writes_into_its_landing_round(tmp_path, capsys, monkeypatch) -> None:
        """109 R4: `land-mend` runs a new behaviour check, told to run what its claims rest on again,
        and writes its reply over `reviews/land-1/behaviour.md`, never under `reviews/round-*`."""
        root, tree = _landing(tmp_path, capsys)
        folder = _folder(tree)
        reply = folder / "reviews" / "land-1" / "behaviour.md"
        reply.write_text(NO_EXIT, encoding="utf-8")
        before = {p.name: p.read_bytes() for p in (folder / "reviews" / "round-1").iterdir()}
        calls = _replies(monkeypatch, PASSED)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
        prompt = calls[0][calls[0].index("-p") + 1]
        assert "Review landing round 1" in prompt and "## Evidence" in prompt, prompt
        assert "--session-id" in calls[0], "a new behaviour check"
        assert reply.read_text(encoding="utf-8") == PASSED
        after = {p.name: p.read_bytes() for p in (folder / "reviews" / "round-1").iterdir()}
        assert after == before, "the build round untouched"
        assert (folder / "runs" / "mended").read_text(encoding="utf-8") == "behaviour land-1\n"

### Call 10

Command:
    grep -n "^REVIEWERS\|^def _verdicts\|^def _round" plugins/factory/scripts/factory.py tests/test_factory_agent.py; grep -n "def test" tests/test_prompts.py; grep -n "_mend_decision\|\"mend-\|_mend(c\|_mend_" tests/test_prompts.py | head -20; ls tests/fixtures/prompts 2>/dev/null | head
Exit: 0
Output:
    760:def test_a_decided_version_reaches_the_builders_prompt(tmp_path, monkeypatch) -> None:
    784:def test_every_builder_prompt_names_the_approved_versions(tmp_path, monkeypatch) -> None:
    801:def test_a_ledger_with_no_version_sends_todays_prompt(tmp_path, monkeypatch) -> None:
    815:def test_a_version_mismatch_reaches_one_reviewer_as_a_change(tmp_path, monkeypatch) -> None:
    835:def test_an_answered_round_tells_the_mismatch_to_its_own_reviewers(tmp_path, monkeypatch) -> None:
    263:def _mend_confirm(c: Case) -> str:
    273:def _mend_reason(c: Case) -> str:
    279:def _mend(c: Case, role: str) -> str:
    351:def _land_mend(c: Case, role: str) -> str:
    456:    "mend-approver": lambda c: _mend(c, "approver"),
    457:    "mend-confirm": _mend_confirm,
    458:    "mend-reason": _mend_reason,
    459:    "mend-arbiter": lambda c: _mend(c, "arbiter"),
    460:    "mend-verdict": lambda c: _mend(c, "code"),
    461:    "mend-builder": lambda c: _mend(c, "builder"),
    462:    "mend-behaviour": lambda c: _mend(c, "behaviour"),
    477:    "land-mend-arbiter": lambda c: _land_mend(c, "arbiter"),
    478:    "land-mend-verdict": lambda c: _land_mend(c, "code"),
    479:    "land-mend-evidence": lambda c: _land_mend(c, "behaviour"),
    664:def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:

### Call 11

Command:
    sed -n 240,270p tests/test_prompts.py; sed -n 500,640p tests/test_prompts.py; ls tests/fixtures | grep -i prompt
Exit: 0
Output:
        (folder / "intent.md").write_text(INTENT.replace("stage: build", "stage: design"), "utf-8")
        for artifact in ("spec.md", "plan.md"):
            (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
        for args in (["init", "-q", "-b", "main"], ["add", "-A"], ["commit", "-q", "-m", "init"],
                     ["checkout", "-q", "-b", NAME]):  # fmt: skip
            subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
        return root


    @needs_files
    @pytest.mark.parametrize(
        "name, old, new, why",
        [
            ("build", "## upgraded\n", "## upgrade\n", "part upgrade"),
            ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),
            ("build", "build round ${round} to the spec", "build round ${rounds} to", "${rounds}"),
            ("common", "check ${ident}`", "check`", "${ident}"),
            ("build", "Build it: plan.md", "Build it: $5 plan.md", "$"),
        ],
        ids=["missing-part", "extra-part", "unfilled-placeholder", "unnamed-placeholder", "stray-$"],

### Call 12

Command:
    sed -n 6850,6870p plugins/factory/scripts/factory.py; sed -n 120,150p tests/test_modules.py; sed -n 3536,3552p plugins/factory/scripts/factory.py
Exit: 0
Output:
        "candidates",
        "review_debt",
        "change_risk",
          `decisions.md` or `spec.md` in its own session (the vouched `runs/edited.md`,
          `edit_problems()`) is one, never mended: the person restores the file.

        What has been built and what has been reviewed are compared by round: a builder report newer
        than the last complete review round is always reviewed, whether it came from a rework or from
        an answer the person gave, so no build reaches the approver unreviewed.

        A stop names its `way` on (`WAYS`): `ship` when `HEAD` moved, `mend` when every problem is a
        missing `## Evidence`, verdict lines that disagree in the last round (`preamble()`), the
        arbiter's unread answers in the last round, or decision lines that disagree
        (`decision_preamble()`), with the roles that have a mend left in `mend`; when every such reply
        problem's role has used its mend, `reask` with the roles to ask afresh in `reask` (264), and
        once those are used too, `hand`; `parked` when the one problem is a park past its deadline,
        `rerun` otherwise. A role is mended once a round and asked afresh once a round, each counted
        from `runs/mended` (`mended()`, `reasked()`).

        Run `decisions` first: this reads the ledger as it stands, and writes nothing, but with

### Call 13

Command:
    grep -n "^def _verdicts\|^def _round\|^def _change\|^def _run\b\|^def _run(" -A12 tests/test_factory_agent.py | head -80; grep -n "\"reask\", \"code\"\|REASK, \"code\"\|\"reask\"," tests/test_factory_agent.py | head
Exit: 0
Output:
    574:    assert (out["next"], out["way"], out["mend"]) == ("stop", "reask", []), out
    1198:    assert _verdicts(root, capsys)["way"] == "reask", "mended once already, as the verifier"
    1436:        "reask", ["behaviour", "code"], []
    1487:    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
    1498:    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
    1510:    assert (row["purpose"], row["task"], row["round"]) == ("rerun", "reask", 1), row
    1530:        code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", role, None)
    1832:    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)

### Call 14

Command:
    sed -n 1,80p tests/test_factory_agent.py | grep -n "import\|^from\|_verdicts\|_round\|_change"; sed -n 1420,1545p tests/test_factory_agent.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["x"]))

        def refused(role: str | None, words: str) -> None:
            before = _files(folder)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", role, None)
            assert code == 1 and words in out["refusals"][0], out
            assert _files(folder) == before and not calls

        refused(None, "reask needs --role")
        refused("builder", "not a reask for builder")  # its mend is left
        _spent(_change(tmp_path / "spent"), "builder")
        root = tmp_path / "spent" / "repo"
        folder = root / ".sdlc" / "work" / NAME
        refused("code", "not a reask for code")
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        refused("builder", "autopilot never asks one")
        monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
            f.write("builder 1 reask\n")
        refused("builder", "asked afresh once in round 1")

### Call 15

Command:
    grep -n "mend-causes\|MEND_CAUSES" plugins/factory/scripts/factory.py | head -5; grep -rn "mend-causes" tests/*.py | head -3
Exit: 0
Output:
    5542:MEND_CAUSES = Path("runs") / "mend-causes"
    6469:    order. Pure: `agent` records it in `runs/mend-causes`, which nothing in the run reads."""
    6948:        with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
    tests/test_factory_agent.py:1813:    that line with the stop's causes to `runs/mend-causes`; `runs/mended` holds no cause, and a
    tests/test_factory_agent.py:1843:    """290 R10: `runs/mend-causes`, garbled or not, changes no reading of the run, and only
    tests/test_land.py:3117:    """290 R1, R2: a landing mend and a landing reask each write `runs/mend-causes`'s line, the

### Call 16

Command:
    sed -n 1808,1842p tests/test_factory_agent.py
Exit: 0
Output:
        assert code == 1 and not causes.exists() and not mended.exists(), out
        # The mended reply cites a command its session never ran: the reask's cause, not the mend's.
        again = "Built it.\n\n## Evidence\n\n$ ./check.sh\n"
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [again], None, None, []))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 0, out
        assert causes.read_text(encoding="utf-8") == "builder 1 no-record\n"
        assert mended.read_text(encoding="utf-8") == "builder 1\n"
        assert _verdicts(root, capsys)["way"] == "reask"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
        assert code == 0, out
        assert causes.read_text(encoding="utf-8").splitlines() == [
            "builder 1 no-record", "builder 1 reask never-run"
        ]  # fmt: skip
        assert mended.read_text(encoding="utf-8") == "builder 1\nbuilder 1 reask\n"
        assert not set(factory.MEND_CAUSE_NAMES) & set(mended.read_text(encoding="utf-8").split())


    @pytest.mark.portable
    def test_mend_causes_decide_nothing(tmp_path, capsys) -> None:

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "missing_verdict_is_mended or late_decision_is_mended or disagreeing_decisions_are_mended" 2>&1 | tail -15
Exit: 0
Output:
            decision.write_text("Every round passed. DECISION: READY\n\nFine.\n", encoding="utf-8")
            out = _verdicts(root, capsys)
    >       assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...SS', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision': None,
    E       assert ('stop', 'rerun', []) == ('stop', 'mend', ['approver'])
    E
    E         At index 1 diff: 'rerun' != 'mend'
    E         Use -v to get more diff

    tests/test_factory_agent.py:668: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver
    FAILED tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed
    FAILED tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed
    3 failed, 150 deselected in 6.27s

### Call 18

Command:
    grep -n '"mend": {' plugins/factory/scripts/factory.py
Exit: 0
Output:
    5606:        "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",

### Call 19

Command:
    sed -n 5604,5610p plugins/factory/scripts/factory.py
Exit: 0
Output:
            "decided": {"main": "decided answer", "version": "decided version",
                        "reviews": "round rel", "again": "decided answer"},
            "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",
                     "reason": "", "arbitrate": "problems"},
            "reask": {"builder": "rel round"},
            "resolve": {"main": "files", "gone": "gone inbox"},
            "train-resolve": {"main": "count base change files",

### Call 20

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "missing_verdict_is_mended or late_decision_is_mended or disagreeing_decisions_are_mended or disagreeing_verdicts" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 149 deselected in 5.16s

### Call 21

Command:
    sed -n 445,470p tests/test_prompts.py; grep -n "^def _reviewed" -A8 tests/test_prompts.py
Exit: 0
Output:
        "mend-verdict": lambda c: _mend(c, "code"),
        "mend-builder": lambda c: _mend(c, "builder"),
        "mend-behaviour": lambda c: _mend(c, "behaviour"),
        "reask-builder": lambda c: _reask(c, "builder"),
        "reask-verdict": lambda c: _reask(c, "code"),
        "land-reask-evidence": lambda c: _land_reask(c, "behaviour"),
        "resolve": lambda c: _resolve(c, gone=False),
        "resolve-inbox": lambda c: _resolve(c, gone=True),
        "train-resolve": lambda c: c.land("train-resolve", "resolver"),
        "train-resolve-deleted": _train_resolve_deleted,
        "land-fix": _land_fix,
    156:def _reviewed(rnd: int, **over) -> dict:
    157-    """A state at round `rnd`, every round before it reviewed by every reviewer in `REVIEWS`."""
    158-    rounds = [{"round": r, "reviews": REVIEWS, "verified": KEPT} for r in range(1, rnd + 1)]
    159-    return _state(round=rnd, rounds=rounds, **over)
    160-
    161-
    162-def _spec_revise(c: Case) -> str:
    163-    c.write(
    164-        "decisions.md", "# Decisions\n\n- [x] R1 (person, revise): drop R3, it's out of scope\n"

### Call 22

Command:
    python3 - <<'EOF'
    p='tests/test_prompts.py'
    s=open(p).read()
    s=s.replace('''def _reask(c: Case, role: str) -> str:''','''def _mend_unanswered(c: Case, role: str) -> str:
        """301: a reply holding no answer line at all, the reviewer's verdict or the approver's
        decision run on after prose, is asked again for one, told which the script found."""
        if role == "approver":
            c.write("decision.md", "Every round passed. DECISION: READY\\n")
            problems = [factory.NO_DECISION]
        else:
            c.write(f"reviews/round-1/{role}.md", "I'll start by reading the diff.\\n")
            problems = [factory._no_verdict(1, role)]
        state = _reviewed(1, next="stop", problems=problems, mend=[role])
        return c.task(state, "mend", role)


    def _reask(c: Case, role: str) -> str:''',1)
    s=s.replace('''    "mend-verdict": lambda c: _mend(c, "code"),
    ''','''    "mend-verdict": lambda c: _mend(c, "code"),
        "mend-no-verdict": lambda c: _mend_unanswered(c, "code"),
        "mend-no-decision": lambda c: _mend_unanswered(c, "approver"),
    ''',1)
    open(p,'w',newline='\n').write(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "mend_no" 2>&1 | tail -2; git status --short; cat tests/fixtures/prompts/mend-no-*.txt 2>/dev/null || find tests -name "mend-no-*"
Exit: 0
Output:
    96 deselected in 0.03s
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M tests/test_factory_agent.py
     M tests/test_prompts.py
    ?? .sdlc/work/301-missing-verdict-mends/
    (eval):25: no matches found: tests/fixtures/prompts/mend-no-*.txt

### Call 23

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-no-verdict]" "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-no-decision]" 2>&1 | tail -2; git status --short tests; grep -n "^RECORDED" tests/test_prompts.py
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.50s
     M tests/test_factory_agent.py
     M tests/test_prompts.py
    ?? tests/prompts/mend-no-decision.txt
    ?? tests/prompts/mend-no-verdict.txt
    29:RECORDED = Path(__file__).resolve().parent / "prompts"

### Call 24

Command:
    cat tests/prompts/mend-no-decision.txt tests/prompts/mend-no-verdict.txt; echo ---; cat tests/prompts/mend-verdict.txt
Exit: 0
Output:
    Your reply holds no DECISION: line, so the script can't read your decision: it reads only a line that starts with DECISION: READY or DECISION: ESCALATE, never one run on after a sentence. Reply again, the whole reply, with one DECISION: lin
    Your reply holds VERDICT: lines that disagree, so the script can't read your verdict. Reply again, the whole reply, with one VERDICT: line as the first line and nothing before it.

### Call 25

Command:
    grep -n "disagree" plugins/factory/README.md AGENTS.md docs/*.md plugins/factory/agents/*.md plugins/factory/skills/*/*.md 2>/dev/null
Exit: 0
Output:
    plugins/factory/README.md:368:  answers the script can't read (verdict or decision lines that disagree, none of them first, or
    plugins/factory/README.md:834:it, and the risks to weigh. A call you disagree with is
    plugins/factory/agents/approver.md:40:still open; a reviewer and the builder disagreeing over a round without resolution; the build
    plugins/factory/agents/approver.md:53:finding still open, a disagreement, a departure from the spec, a requirement with no test, a
    plugins/factory/agents/approver.md:109:    Critical or High finding still open, a disagreement, a departure from the spec, a requirement
    AGENTS.md:386:holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    docs/REFERENCE.md:1666:JSON come from one function, so they never disagree.
    plugins/factory/agents/reviewer-ui.md:77:repo's styling disagree) is not a CHANGE: raise it as `- DECISION: [blocking] ...` or
    plugins/factory/skills/decide/SKILL.md:64:disagrees with is fixed forward: a new seed through `/sdlc:idea`, or a revert once the change has
    plugins/factory/skills/autopilot/SKILL.md:48:`land-check` won't take. A call you disagree with is fixed forward, by a revert or
    plugins/factory/skills/autopilot/SKILL.md:161:review, and that a call they disagree with is fixed forward.
    plugins/factory/skills/build/SKILL.md:726:     disagree, none of them first (that reviewer resumed, asked to reply again with one
    plugins/factory/skills/build/SKILL.md:727:     `VERDICT:` line first), the approver's decision lines that disagree (`approver`, resumed for

### Call 26

Command:
    sed -n 364,374p plugins/factory/README.md; sed -n 382,390p AGENTS.md; sed -n 720,735p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), a READY decision that leaves an open default it may not carry to the landing
    (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `-
    ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in
    `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
         with none, a third red gate in a round, or `HEAD` moving (an agent committed) is a stop:
         never patch a verdict in, and never reset a commit. **A stop whose
         `way` is `mend` is the one kind this run can mend itself,** once for each role its `mend`
         names: a missing `## Evidence`, or a cited command the session never ran, ran with no exit
         or, the builder's, ran red (the builder resumed, or a new behaviour check for that round,
         told each command and asked to run what its claims rest on again), a reviewer's verdict lines that
         disagree, none of them first (that reviewer resumed, asked to reply again with one
         `VERDICT:` line first), the approver's decision lines that disagree (`approver`, resumed for
         one `DECISION:` line first),
         or answers in `verified.md` the script couldn't read (`arbiter`, resumed with what the
         script found). Each reply is written over the old one.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task mend --role <a role in mend>
         ```

### Call 27

Command:
    python3 - <<'EOF'
    import re
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w',newline='\n').write(s.replace(a,b))
    rep('plugins/factory/README.md','''  answers the script can't read (verdict or decision lines that disagree, none of them first, or
      an arbiter's answers in another shape)''','''  answers the script can't read (verdict or decision lines that disagree, none of them first, a
      build round's reply with no verdict or decision line at all, or an arbiter's answers in another
      shape)''')
    rep('AGENTS.md','''holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), a READY''','''holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), or, in the build loop, none at all (`unanswered()`), a READY''')
    rep('plugins/factory/skills/build/SKILL.md','''a reviewer's verdict lines that
         disagree, none of them first (that reviewer resumed, asked to reply again with one
         `VERDICT:` line first), the approver's decision lines that disagree (`approver`, resumed for
         one `DECISION:` line first),''','''a reviewer's verdict lines that
         disagree, none of them first, or no verdict line at all (that reviewer resumed, asked to reply
         again with one `VERDICT:` line first), the approver's decision lines that disagree, or none
         the script reads (`approver`, resumed for one `DECISION:` line first),''')
    rep('plugins/factory/scripts/factory.py','''missing `## Evidence`, verdict lines that disagree in the last round (`preamble()`), the
        arbiter's unread answers in the last round, or decision lines that disagree
        (`decision_preamble()`), with''','''missing `## Evidence`, a last-round reply with no verdict read, its lines disagreeing
        (`preamble()`) or none at all (`unanswered()`, 301), the arbiter's unread answers in the last
        round, or a decision with none read, its lines disagreeing (`decision_preamble()`) or none at
        all, with''')
    EOF
    git diff --stat
Exit: 0
Output:
     AGENTS.md                             |  2 +-
     plugins/factory/README.md             |  5 +--
     plugins/factory/prompts/mend.md       |  8 +++++
     plugins/factory/scripts/factory.py    | 53 ++++++++++++++++++----------
     plugins/factory/scripts/run_state.py  |  7 ++--
     plugins/factory/skills/build/SKILL.md |  6 ++--
     tests/test_factory_agent.py           | 65 +++++++++++++++++++++++++++++++++--
     tests/test_prompts.py                 | 15 ++++++++
     8 files changed, 131 insertions(+), 30 deletions(-)

### Call 28

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_agent.py tests/test_prompts.py && uv run --group dev ruff check plugins/factory/scripts tests/test_factory_agent.py tests/test_prompts.py && git diff plugins/factory/scripts/
Exit: 0
Output:
         problems += [p for found in mendable.values() for p in found]
    +    # A last-round reply with no verdict read, its lines disagreeing or none at all (301).
         for role in factory.REVIEWERS if last else ():
    -        if factory.preamble(folder / "reviews" / f"round-{last['round']}" / f"{role}.md"):
    +        if factory.verdict_unread(folder / "reviews" / f"round-{last['round']}" / f"{role}.md"):
                 mendable.setdefault(role, []).append(factory._no_verdict(last["round"], role))
         # The arbiter's answers in the last round the script couldn't read, and the approver's
    -    # decision lines that disagree: each its own agent's to give again.
    +    # decision lines that disagree, or none at all (301): each its own agent's to give again.
         if last:
             path = folder / "reviews" / f"round-{last['round']}" / factory.VERIFIED
             _, wrong = factory.read_verified(path, last["round"], last["reviews"])
             if wrong:
                 mendable["arbiter"] = wrong
    -    if decision_preamble(folder):
    +    if decision_preamble(folder) or factory.unanswered(folder / "decision.md", factory.DECISION_RE):
             mendable["approver"] = [factory.NO_DECISION]
         # A READY resting on an open default it may not carry to the landing: the approver's to give
         # again, a line it may give for each, or ESCALATE.
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 29

Command:
    uv run --group dev pytest -q -n auto tests/test_prompts.py tests/test_factory_agent.py tests/test_modules.py tests/test_land.py tests/test_skills.py 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_verdict_after_prose_is_read - Asse...
    FAILED tests/test_factory_agent.py::test_a_second_reply_never_replaces_the_verdict
    2 failed, 991 passed in 50.84s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_a_verdict_after_prose_is_read tests/test_factory_agent.py::test_a_second_reply_never_replaces_the_verdict 2>&1 | grep -E "^E|test_factory_agent.py:[0-9]+:" | head -20
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'security': {'verdict': 'PASS', '...S', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert ('stop', 'mend') == ('stop', 'rerun')
    E
    E         At index 1 diff: 'mend' != 'rerun'
    E         Use -v to get more diff
    tests/test_factory_agent.py:464: AssertionError
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'security': {'verdict': 'PASS', '...S', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert ('stop', 'mend') == ('stop', 'rerun')
    E
    E         At index 1 diff: 'mend' != 'rerun'
    E         Use -v to get more diff
    tests/test_factory_agent.py:387: AssertionError

### Call 31

Command:
    sed -n 360,470p tests/test_factory_agent.py
Exit: 0
Output:
        reply.write_text("Status: reviewed\nVERDICT: CHANGES\n- CHANGE: code fix 1\n", "utf-8")
        out = _verdicts(root, capsys)
        assert out["next"] == "arbitrate" and out["rounds"][0]["reviews"]["code"]["changes"] == [
            "code fix 1"
        ], out
        reply.write_text("VERDICT: PASS\n", encoding="utf-8")
        decision = folder / "decision.md"
        decision.write_text("I read every round.\n\nDECISION: READY\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["decision"]) == ("done", "READY"), out
        decision.unlink()
        reply.write_text("I couldn't review it.\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out


    def test_a_cost_line_written_mid_rebase_goes_into_the_resolved_commit(tmp_path, capsys) -> None:
        """The builder's resolve run appends to the change's committed `runs/costs.jsonl` while the
        landing's rebase is stopped: `resolve --continue` stages it, or git refuses to continue."""
        root, tree = _from_main(tmp_path)

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_factory_agent.py'
    s=open(p).read()
    a='''    # No reply holds a verdict: the last is filed, and it stops the run as it would have.
        monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps(["Reading the diff.", "I ran out."]))
        (folder / "reviews" / "round-1" / "code.md").unlink()
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
        filed = (folder / "reviews" / "round-1" / "code.md").read_text(encoding="utf-8")
        assert filed == "I ran out.\\n"
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out'''
    b=a.replace("it stops the run as it would have.","a stop the reviewer is mended for (301).").replace('("stop", "rerun"), out','("stop", "mend", ["code"]), out').replace('(out["next"], out["way"]) == ("stop", "mend"','(out["next"], out["way"], out["mend"]) == ("stop", "mend"')
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    prose kept in the file, with no mend; a reply with no verdict is still a stop."""'''
    b='''    prose kept in the file, with no mend; a reply with no verdict is still a stop, mended (301)."""'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    reply.write_text("I couldn't review it.\\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out'''
    b=a.replace('(out["next"], out["way"]) == ("stop", "rerun")','(out["next"], out["way"]) == ("stop", "mend")')
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff format --check tests/test_factory_agent.py && uv run --group dev pytest -q -n auto tests/test_factory_agent.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    .........                                                                [100%]
    153 passed in 6.13s
    [This command modified 1 file you've previously read: tests/test_factory_agent.py. Call Read before editing.]

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 301
Exit: 1
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2704/popen-gw1/test_a_stop_names_its_way0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10f341490>

        @pytest.mark.portable
        def test_a_stop_names_its_way(tmp_path, capsys) -> None:
            """R4: HEAD moved is ship, a missing evidence alone is mend, anything else is rerun."""
            root = _change(tmp_path / "verdict")
            _round(root, 1)
            _review(root, 1, "code", "Looks fine to me!")
    >       assert _verdicts(root, capsys)["way"] == "rerun"
    E       AssertionError: assert 'mend' == 'rerun'
    E
    E         - rerun
    E         + mend

    tests/test_factory_loop.py:441: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    FAILED tests/test_factory_loop.py::test_a_stop_names_its_way - AssertionError...
    2 failed, 4865 passed, 30 skipped in 371.87s (0:06:11)

### Call 34

Command:
    sed -n 434,470p tests/test_factory_loop.py; sed -n 384,390p AGENTS.md
Exit: 0
Output:
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "an agent committed")
        _, out = _record(root, capsys, head)
        assert out["way"] == "ship"
        assert "/sdlc:ship 008" in _stopped(root).read_text(encoding="utf-8")

        assert "way" not in _verdicts(_change(tmp_path / "clear"), capsys), "only a stop has a way"


    def test_a_third_red_gate_names_rerun(tmp_path, capsys) -> None:
        """R4, the fourth fixture: a third red gate in a round is fixed by its cause, then rerun."""
        root = _change(tmp_path)
        _gate_config(root, "exit 3")
    own `exit:` lines, by the rules `plugins/factory/scripts/evidence.py`'s docstring states, loaded
    and bound as `landing.py` is; a reply whose evidence fails,
    holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), or, in the build loop, none at all (`unanswered()`), a READY decision that leaves an open default it may not carry to the landing
    (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `-
    ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in
    `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run

### Call 35

Command:
    python3 - <<'EOF'
    p='tests/test_factory_loop.py'
    s=open(p).read()
    a='''    """R4: HEAD moved is ship, a missing evidence alone is mend, anything else is rerun."""
        root = _change(tmp_path / "verdict")
        _round(root, 1)
        _review(root, 1, "code", "Looks fine to me!")
        assert _verdicts(root, capsys)["way"] == "rerun"
    '''
    b='''    """R4: HEAD moved is ship, a missing evidence alone is mend, anything else is rerun. A reply
        with no verdict is a mend too (301); a CHANGES that lists no change is no reply to mend."""
        root = _change(tmp_path / "verdict")
        _round(root, 1)
        _review(root, 1, "code", "Looks fine to me!")
        assert _verdicts(root, capsys)["way"] == "mend"
        _review(root, 1, "code", "VERDICT: CHANGES\\n")
        assert _verdicts(root, capsys)["way"] == "rerun"
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    _review(root, 1, "code", "Looks fine to me!")
        assert _verdicts(root, capsys)["way"] == "rerun", "a missing evidence and another problem"'''
    b='''    _review(root, 1, "code", "VERDICT: CHANGES\\n")
        assert _verdicts(root, capsys)["way"] == "rerun", "a missing evidence and another problem"'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    p='AGENTS.md'
    s=open(p).read()
    a='''holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), or, in the build loop, none at all (`unanswered()`), a READY decision that leaves an open default it may not carry to the landing
    (`uncarried()`), an ESCALATE'''
    b='''holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), or, in the build loop, none at all (`unanswered()`), a READY decision
    that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "^def _review" -A6 tests/factory_helpers.py tests/test_factory_loop.py | head -10
Exit: 0
Output:
    tests/factory_helpers.py:87:def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    tests/factory_helpers.py-88-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    tests/factory_helpers.py-89-    folder.mkdir(parents=True, exist_ok=True)
    tests/factory_helpers.py-90-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    tests/factory_helpers.py-91-    tail = EVIDENCE if role == "behaviour" else ""
    tests/factory_helpers.py-92-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    tests/factory_helpers.py-93-    (folder / f"{role}.md").write_text(text, encoding="utf-8")

### Call 36

Command:
    python3 - <<'EOF'
    p='tests/test_factory_loop.py'
    s=open(p).read()
    s=s.replace('_review(root, 1, "code", "VERDICT: CHANGES\\n")','_review(root, 1, "code", "VERDICT: CHANGES")')
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_stop_names_its_way tests/test_feature_map.py::test_agents_md_fits_100_columns && uv run --group dev ruff format --check tests/test_factory_loop.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .F                                                                       [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [388] == []
    E
    E         Left contains one more item: 388
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 1 passed in 8.24s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_stop_names_its_way tests/test_feature_map.py && uv run --group dev ruff format --check tests/test_factory_loop.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........F                                                              [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [389] == []
    E
    E         Left contains one more item: 389
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 10 passed in 1.60s

### Call 38

Command:
    sed -n 386,392p AGENTS.md | awk '{print length": "$0}'
Exit: 0
Output:
    95: holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    93: `decision_preamble()`), or, in the build loop, none at all (`unanswered()`), a READY decision
    96: that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no
    144: reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in
    97: `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
    94: mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    96: `--task land-mend`, recorded in `runs/mended`); a reply still unread after its mend is a `reask`

### Call 39

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_stop_names_its_way tests/test_feature_map.py && uv run --group dev ruff format --check tests/test_factory_loop.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........F                                                              [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [390] == []
    E
    E         Left contains one more item: 390
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 10 passed in 5.77s

### Call 40

Command:
    sed -n 386,394p AGENTS.md | awk '{print length": "$0}'
Exit: 0
Output:
    95: holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    93: `decision_preamble()`), or, in the build loop, none at all (`unanswered()`), a READY decision
    96: that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no
    90: reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of
    151: backticks is read unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
    94: mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    96: `--task land-mend`, recorded in `runs/mended`); a reply still unread after its mend is a `reask`
    94: stop, one fresh session of that role a round, the landing's counted apart, run only behind the
    99: person's yes (`--task reask` or `--task land-reask`, recorded there too, `reasked()`), and after it

### Call 41

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_stop_names_its_way tests/test_feature_map.py && uv run --group dev ruff format --check tests/test_factory_loop.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........F                                                              [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [391] == []
    E
    E         Left contains one more item: 391
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 10 passed in 1.15s

### Call 42

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    lines=open(p).read().split('\n')
    start=385  # 0-based index of line 386
    # greedy reflow from start until a produced line ends where an original line ends
    out=[];cur='';i=start
    while True:
        for w in lines[i].split(' '):
            if cur and len(cur)+1+len(w)>100:
                out.append(cur);cur=w
            else:
                cur=f"{cur} {w}" if cur else w
        i+=1
        # if cur fits and next original line can't add its first word, close here
        nxt=lines[i].split(' ')[0]
        if len(cur)+1+len(nxt)>100 or i-start>40:
            out.append(cur);break
    lines[start:i]=out
    open(p,'w',newline='\n').write('\n'.join(lines))
    EOF
    git diff -U0 AGENTS.md | head -40; awk 'length>100{print NR}' AGENTS.md
Exit: 0
Output:
    diff --git a/AGENTS.md b/AGENTS.md
    index d4288ab3..65156fab 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -387,5 +387,5 @@ holding verdict or decision lines that disagree, none of them first (`opening()`
    -`decision_preamble()`), a READY decision that leaves an open default it may not carry to the landing
    -(`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `-
    -ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in
    -`factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
    -mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    +`decision_preamble()`), or, in the build loop, none at all (`unanswered()`), a READY decision
    +that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no
    +reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of
    +backticks is read unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a
    +`verified.md` the script can't read, is the one stop a run mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    12
    391

### Call 43

Command:
    git show HEAD:AGENTS.md | awk 'length>100{print NR": "length}'; sed -n 391,393p AGENTS.md
Exit: 0
Output:
    12: 103
    `verified.md` the script can't read, is the one stop a run mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    `--task land-mend`, recorded in `runs/mended`); a reply still unread after its mend is a `reask`
    stop, one fresh session of that role a round, the landing's counted apart, run only behind the

### Call 44

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_stop_names_its_way tests/test_feature_map.py && uv run --group dev ruff format --check tests/test_factory_loop.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed in 2.64s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 45

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_loop.py tests/test_prompts.py tests/test_feature_map.py tests/test_modules.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 37%]
    ........................................................................ [ 43%]
    ........................................................................ [ 50%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 69%]
    ........................................................................ [ 75%]
    ........................................................................ [ 81%]
    ........................................................................ [ 87%]
    ........................................................................ [ 94%]
    ...................................................................      [100%]
    1147 passed in 82.25s (0:01:22)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    377 files already formatted

