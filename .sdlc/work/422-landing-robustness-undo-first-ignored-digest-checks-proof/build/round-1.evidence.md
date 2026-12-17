# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0127bc7c-0b26-4286-85c5-7fdb1a5b0dd2
Task: build

### Call 1

Command:
    cd .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof && ls -la && cat intent.md spec.md plan.md; ls reviews build 2>/dev/null; cat decisions.md notes.md 2>/dev/null
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 2

Command:
    ls -la .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof
Exit: 0
Output:
    total 16
    drwxr-xr-x@ 4 jafaeldon  staff   128 Dec 17 17:44 .
    drwxr-xr-x@ 4 jafaeldon  staff   128 Dec 17 17:44 ..
    -rw-r--r--@ 1 jafaeldon  staff  4497 Dec 17 17:44 intent.md
    drwxr-xr-x@ 4 jafaeldon  staff   128 Dec 17 17:49 runs

### Call 3

Command:
    ls .sdlc/work/422-*/runs; cat .sdlc/work/422-*/runs/* 2>/dev/null | head -50; grep -n "_bring_up_behind\|def fresh_branch\|def _unlanded\|def _tree_hashes\|def accept_build\|_tree_hashes(" plugins/factory/scripts/*.py
Exit: 0
Output:
    machine-waits.jsonl
    0127bc7c-0b26-4286-85c5-7fdb1a5b0dd2
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-17T09:52:05Z", "until": "2026-12-17T09:52:05Z", "wall": 0.402, "cpu": 0.022, "peak_kb": null}
    {"step": "command", "kind": "agent", "since": "2026-12-17T09:44:51Z", "until": "2026-12-17T09:49:52Z", "pool": 301.1, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-17T09:49:54Z", "until": "2026-12-17T09:52:05Z", "pool": 130.5, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-17T09:52:10Z", "until": "2026-12-17T09:52:15Z", "pool": 5.0, "memory": 0.0, "took": true}
    plugins/factory/scripts/factory.py:4477:def _tree_hashes(root: Path, base: str) -> dict[str, str]:
    plugins/factory/scripts/factory.py:4501:    hashes = _tree_hashes(root, base)
    plugins/factory/scripts/factory.py:6767:            before = _tree_hashes(root, base)
    plugins/factory/scripts/factory.py:6782:            after = _tree_hashes(root, base)
    plugins/factory/scripts/factory.py:9995:def fresh_branch(root: Path, name: str, base: str | None) -> tuple[str, str | None, str | None]:
    plugins/factory/scripts/factory.py:10218:def accept_build(root: Path, folder: Path) -> str:
    plugins/factory/scripts/factory.py:10232:    for p, h in sorted((_tree_hashes(root, base) if base else {}).items()):
    plugins/factory/scripts/landing.py:319:            now = factory._tree_hashes(root, base)
    plugins/factory/scripts/landing.py:856:    now = factory._tree_hashes(root, base)
    plugins/factory/scripts/landing.py:862:def _unlanded(root: Path, base: str, paths: list[str]) -> set[str]:
    plugins/factory/scripts/landing.py:879:# on the base before its first stack (`_bring_up_behind()`), said in its signal and the question.
    plugins/factory/scripts/landing.py:1112:    before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
    plugins/factory/scripts/landing.py:3318:    brought, left = _bring_up_behind(cfg, picked, base)
    plugins/factory/scripts/landing.py:3369:def _bring_up_behind(

### Call 4

Command:
    sed -n 4460,4530p plugins/factory/scripts/factory.py; echo ----; sed -n 6750,6800p plugins/factory/scripts/factory.py; echo ----; sed -n 9990,10070p plugins/factory/scripts/factory.py; echo ----; sed -n 10210,10250p plugins/factory/scripts/factory.py
Exit: 0
Output:
        digest = hashlib.sha256()
        for p, h in sorted((_tree_hashes(root, base) if base else {}).items()):
            digest.update(f"{h}  {p}\n".encode())
        checks = folder / "checks.md"
        digest.update(checks.read_bytes() if checks.is_file() else b"")
        return digest.hexdigest()[:16]


    def _accept_by() -> str | None:
        """The `By:` line for an attempt `cmd_accept()` records: `TRAIN_BY` for a `train --run`
        child, `AUTOPILOT_BY` for an `autopilot --run` child (each told by its loop's marker,
        `loop_marker()`), else None, a person's run."""
        if loop_marker(landing.TRAIN_RUN_ENV):
            return TRAIN_BY
        if loop_marker(AUTOPILOT_RUN_ENV):
            return AUTOPILOT_BY
        return None


    @memo_call

### Call 5

Command:
    sed -n 300,330p plugins/factory/scripts/landing.py; echo ----; sed -n 835,900p plugins/factory/scripts/landing.py; echo ----; sed -n 3230,3440p plugins/factory/scripts/landing.py
Exit: 0
Output:
                            f"{ask}: ask for both in one line of its decisions.md")  # fmt: skip
            tree = Path(at["worktree"])
            if read_fix_words(tree / factory.work_rel(tree) / at["change"], ask) is None:
                return {}, (f"{ask} isn't a `- [x] {ask} (person, fix): …` line in {at['change']}'s "
                            "decisions.md")  # fmt: skip
            stored[at["change"]] = {"ask": ask, "round": None, "done": False}
        for name, ask in carried.items():
            # The person's new line for the change takes the carried one's place.
            stored.setdefault(name, {"ask": ask, "round": None, "done": False})
        return stored, None


    def _persons_impacts(
        picked: list[dict], by: str | None, impacts: list[str]
    ) -> tuple[dict[str, str], str | None]:
        """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
        on `--by person`, each change in the batch, each part one of `IMPACTS`, one part a change.
        One equal to the approver's (`read_impact()`) is no change, and left out. Or why not."""
        if impacts and by != "person":
            return {}, ("train --begin --impact needs --by person: an impact is given in the person's "

### Call 6

Command:
    grep -n '\["pre"\]\|"pre":\|get("pre")' plugins/factory/scripts/landing.py | head -30; grep -n "def _train_stop\|def _train_eject\|def _put_back\|def _stack_next\|def write_train\|def _behind_base" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    2037:    out: dict = {"refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None}
    2062:    out["pre"] = pre
    3184:    if not mine.get("pre") or head == mine["pre"]:
    3188:    done = _git_run(tree, ["reset", "-q", "--keep", mine["pre"]])
    3196:            factory._git(tree, "checkout", "-q", mine["pre"], "--", path)
    3338:            r["change"]: {"worktree": r["worktree"], "pre": None, "on": None, "stacked": None,
    3547:        if mine.get("pre") is None:
    3548:            mine["pre"] = head
    3618:        if tree is None or not state["changes"][other].get("pre") or factory._rebasing(tree):
    3885:    if mine.get("pre"):
    3920:        if mine.get("pre"):
    4439:    kept, pre = mine.get("conflict") or {}, mine.get("pre")
    plugins/factory/scripts/landing.py:1353:def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
    plugins/factory/scripts/landing.py:2964:def write_train(root: Path, state: dict | None) -> None:
    plugins/factory/scripts/landing.py:3174:def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
    plugins/factory/scripts/landing.py:3862:def _train_eject(main: Path, state: dict, ident: str) -> int:
    plugins/factory/scripts/landing.py:3904:def _train_stop(main: Path, state: dict) -> int:

### Call 7

Command:
    sed -n 2955,2990p plugins/factory/scripts/landing.py; echo ----; sed -n 3170,3215p plugins/factory/scripts/landing.py; echo -----; sed -n 3520,3560p plugins/factory/scripts/landing.py; echo ----; sed -n 3860,3960p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # `LOCK_HELD_ENV` tells a handed-off close. `--cancel` writes `TRAIN_CANCEL`, read between steps.


    TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"


    TRAIN_CANCEL = "sdlc-factory-train.cancel"


    TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"


    RUN_UNDER_WAY = "a train --run is under way: wait for it to end, or train --cancel"


    # Every `next` a train's reading can name.
    TRAIN_STEPS = (
        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
        "arbitrate", "mend", "reask", "fix", "close", "stop", "done",
    )  # fmt: skip

### Call 8

Command:
    grep -n "^FIX_DOCS\|def _landing_commit\|\"on\"\]\|get(\"on\")\|relanded" plugins/factory/scripts/landing.py | head -30; sed -n 3600,3640p plugins/factory/scripts/landing.py; sed -n 4430,4460p plugins/factory/scripts/landing.py
Exit: 0
Output:
            return False
        rel = folder.relative_to(root).as_posix() + "/" + LAND_RESOLUTION.as_posix()
        shown = _git_run(root, ["show", f"{pre}:{rel}"], binary=True)
        try:
            text = shown.stdout.decode("utf-8") if shown.returncode == 0 else ""
        except UnicodeDecodeError:
            return False
        if not text or not factory.vouched_text(root, folder, LAND_RESOLUTION.as_posix(), text):
            return False
        results: dict[str, str] = {}
        for line in text.splitlines()[1:]:
            parts = line.split(" ", 3)
            if len(parts) != 4 or (kept.get(parts[3]) or [])[:2] != parts[:2] or "-" in parts[:3]:
                return False
            results[parts[3]] = parts[2]
        if set(results) != set(kept):
            return False
        for path, ids in kept.items():
            if len(ids) != 4 or SYMLINK_MODE in ids[2:] or (root / path).is_symlink():
                return False

### Call 9

Command:
    grep -n "def cmd_base" scripts/sdlc.py; sed -n "$(grep -n 'def cmd_base' scripts/sdlc.py | cut -d: -f1),+45p" scripts/sdlc.py; sed -n 3157,3172p plugins/factory/scripts/landing.py
Exit: 0
Output:
            """`resolvable`: a conflict `resolve` can take on, so ship resolves instead of stopping."""
            report.update(action="refused", reason=reason, to=_git(tree, "rev-parse", "HEAD"),
                          resolvable=resolvable)  # fmt: skip
            return emit(1)

    def _landing_commit(tree: Path, name: str) -> str | None:
        """The branch's tip when it is the landing's commit (`Sdlc-Landed:` on it, its intent
        shipped), else None. The tip's message and its intent come from one `git show` (407), split
        at the `%x00` after the message; a tip with no intent fails it, which is None either way."""
        head = factory._git(tree, "rev-parse", f"refs/heads/{name}")
        if not head:
            return None
        path = f"{head}:{factory.work_rel(tree)}/{name}/intent.md"
        code, out = factory._git_call(tree, ("show", "-s", "--format=%B%x00", head, path), "text")
        if code != 0:
            return None
        body, _, intent = out.partition("\0")
        if f"\n{factory.LANDED}: " not in "\n" + body.strip():
            return None
        return head if factory.frontmatter(intent.strip()).get("stage") == "shipped" else None

### Call 10

Command:
    grep -n '"undo"\|undo=' scripts/sdlc.py | head -20
Exit: 0
Output:
    6070:                    "from": None, "to": None, "undo": None, "reason": None,
    6136:    report.update(to=_git(tree, "rev-parse", "HEAD"), undo=f"git -C {tree} reset --keep {before}")
    6339:                    "resolved": [], "base": None, "undo": None, "reason": None}  # fmt: skip
    6359:    report["undo"] = f"sdlc.py resolve {branch} --abort" + (
    6445:        report.update(state="aborted", undo=None)
    6471:        report["undo"] = (
    6476:        report["undo"] = f"sdlc.py resolve {branch} --abort"
    8073:        "undo": None,
    8119:        report.update(next=new, tag=tag, undo=f"git tag -d {tag} && git reset --keep HEAD~1")

### Call 11

Command:
    sed -n 6460,6480p scripts/sdlc.py
Exit: 0
Output:
            _git(tree, "update-ref", "-d", ref[kind])
        _git(tree, "update-ref", ref["start"], before)
        aside = None
        if _dirty_paths(tree):
            _git(tree, "add", "-A")
            if err := _git_err(tree, "commit", "-q", "--no-verify", "-m", ASIDE_MESSAGE):
                _git(tree, "reset", "-q")
                return refuse(f"couldn't set the work aside: {err}")
            aside = _git(tree, "rev-parse", "HEAD")
            _git(tree, "update-ref", ref["aside"], aside or "")
            report["undo"] = (
                f"sdlc.py resolve {branch} --abort (the work as it was is commit {(aside or '')[:12]}, "
                f"{ref['aside']})"
            )
        else:
            report["undo"] = f"sdlc.py resolve {branch} --abort"
        _set_pending(tree, branch, [])
        err = _git_err(tree, "rebase", "-q", trunk)
        if err and not _rebasing(tree):
            if aside:

### Call 12

Command:
    grep -n "def _changed_paths\|def _git_forget\|def _base_ignored\|def memo_call\|def _git_z\b\|def _git(" plugins/factory/scripts/*.py; sed -n "$(grep -n 'def _changed_paths' plugins/factory/scripts/factory.py | cut -d: -f1),+30p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        fast = _base_command(root, base, "round_check")
        if fast is None:
            return check, "full", None, None
        fork, paths = _changed_with_fork(root, base)
        joined = "\n".join(paths)
        if fork is None:
            why = "no merge base with the base branch"
        elif any("\n" in p for p in paths):
            why = "a changed path holds a newline"
        elif len(joined.encode("utf-8")) > CHANGED_MAX:
            why = f"the changed paths are longer than {CHANGED_MAX} bytes"
        else:
            return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
        return check, "full", f"ran [commands] check: {why}", None


    def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
        """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
        it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`. Copied
        from `sdlc.py`, and pinned to it by a test."""

### Call 13

Command:
    sed -n 570,720p plugins/factory/scripts/factory.py; sed -n "$(grep -n 'def _changed_with_fork' plugins/factory/scripts/factory.py | cut -d: -f1),+30p" plugins/factory/scripts/factory.py; sed -n 2837,2870p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if not rules:
            return set()
        gitdir = factory._git(root, "rev-parse", "--absolute-git-dir")
        if not gitdir:
            return set()
        try:
            with tempfile.TemporaryDirectory() as scratch:
                where = Path(scratch)
                for rel in rules:
                    code, text = factory._git_call(root, ("show", f"{ref}:{rel}"), "text")
                    if code:
                        return set()
                    (where / rel).parent.mkdir(parents=True, exist_ok=True)
                    (where / rel).write_text(text, encoding="utf-8", newline="\n")
                # The repository's own git dir, read and never written, with the scratch directory as
                # its working tree: its ignore files are the base's alone, and `--no-index` reads no
                # index. Its `info/exclude` and `core.excludesFile` already hide what they match from
                # `git status`, so nothing they add is ever asked about.
                done = _git_run(
                    where, ["check-ignore", "--no-index", "-z", "--stdin"],

### Call 14

Command:
    ls plugins/factory/agents/; grep -n "revert" plugins/factory/agents/*.md | head -20; grep -rn "only a revert\|revert could" tests/*.py plugins/factory/tests 2>/dev/null | head
Exit: 0
Output:
    reviewer-behaviour.md
    reviewer-code.md
    reviewer-docs.md
    reviewer-security.md
    reviewer-test.md
    reviewer-ui.md
    reviewer-ux.md
    spec-writer.md
    plugins/factory/agents/approver.md:56:that would fail without it nor a `checks.md` check that proves it (only a revert could fail it), a
    plugins/factory/agents/approver.md:115:    revert could fail it), or what touches a destructive operation, a secret or a published interface the
    plugins/factory/agents/builder.md:46:- **Rollback**: what `git revert` wouldn't undo (data written, something published), and how.
    plugins/factory/agents/builder.md:96:A requirement only a deliberate revert could break (a file moved, a key renamed, a line added) is
    plugins/factory/agents/builder.md:106:> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    plugins/factory/agents/builder.md:115:<Why only a revert could fail it, in a sentence.>
    plugins/factory/agents/reviewer-code.md:68:   only a revert could fail it and the change's `checks.md` holds the check that proves it: then
    plugins/factory/agents/reviewer-code.md:104:proves it (only a revert could fail it), a wrong abstraction, poor error handling); PASS otherwise.
    plugins/factory/agents/reviewer-test.md:63:- **How each test could fail.** A test in the suite that only reverting the change could fail (a
    plugins/factory/agents/spec-writer.md:45:  the gate checks. A requirement only a deliberate revert could break (a file removed, a name
    tests/test_acceptance.py:58:def _check(name: str, command: str, why: str = "Only a revert could fail it.") -> str:
    tests/test_skills.py:2131:        "proves it (only a revert could fail it), a destructive operation and a secret stay looks"

### Call 15

Command:
    sed -n 60,72p plugins/factory/agents/reviewer-code.md; sed -n 100,106p plugins/factory/agents/reviewer-code.md; sed -n 52,60p plugins/factory/agents/approver.md; sed -n 45,65p plugins/factory/agents/arbiter.md; sed -n 2105,2150p tests/test_skills.py
Exit: 0
Output:
            "proves it (only a revert could fail it), a destructive operation and a secret stay looks"
            in flat
        )
        assert "`- ESCALATED: look: <what to look at> — <why>`" in flat


    def test_decide_names_what_a_look_asks_to_see() -> None:
        """182: decide's look question names the look's target and says what each answer records."""
        flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "names what to look at" in flat and "the reason's text before ` — `" in flat
        assert "`seen` records it as acknowledged and accepted as built" in flat
        assert "`checked something` records what they verified" in flat


    def test_decide_asks_each_look_and_runs_nothing_for_a_gate() -> None:
        """145 R12: a look item is asked in a dialog of its own, `seen` or `checked something`, and
        recorded as the person's words; a gate reason is told, never run."""
        flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "`seen` and `checked something`" in flat
        assert "→ decided: seen" in flat

### Call 16

Command:
    grep -rn "holds the check that proves it\|checks.md\` check that" tests/ | head
Exit: 0
Output:
    tests/test_skills.py:2130:        "requirement with neither a test that would fail without it nor a `checks.md` check that "

### Call 17

Command:
    grep -rn "reviewer-code.md\|reviewer_code" tests/*.py | head -20; grep -n "def test.*arbiter" tests/*.py | head
Exit: 0
Output:
    tests/test_archive.py:653:        (["plugins/factory/agents/reviewer-code.md"], {"agents": ["sdlc-factory:reviewer-code"]}),
    tests/test_factory_decisions.py:1932:        "agents/reviewer-code.md": ["version mismatch", "`- CHANGE:`"],
    tests/test_factory_docs.py:273:    agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-code.md").read_text("utf-8")
    tests/test_factory_agent.py:1263:def test_the_arbiter_writes_verified_md(tmp_path, capsys, claude, monkeypatch) -> None:
    tests/test_factory_agent.py:1302:def test_an_old_verifier_session_is_resumed_as_the_arbiter(tmp_path, capsys, claude, monkeypatch):
    tests/test_factory_agent.py:1811:def test_reviewers_arbiter_and_approver_are_told_the_directions(tmp_path, capsys, monkeypatch):
    tests/test_retro.py:2821:def test_agents_by_role_groups_verifier_with_arbiter(tmp_path: Path) -> None:
    tests/test_retro.py:4707:def test_rework_with_no_arbiter_record_is_unattributed() -> None:

### Call 18

Command:
    sed -n 260,300p tests/test_factory_docs.py
Exit: 0
Output:
    def _read(rel: str) -> str:
        return " ".join((ROOT / rel).read_text(encoding="utf-8").split())


    def test_reference_names_every_docs_key() -> None:
        """R12.2: every `[docs]` key `config` knows is named, as `docs.<key>` or in the `[docs]`
        example, and `docs.reviewed` both ways."""
        text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        example = text.split("\n[docs]\n", 1)[1].split("\n\n", 1)[0]
        named = [k for k in sdlc.CONFIG_KEYS["docs"] if f"docs.{k}" in text or f"\n{k} = " in example]
        assert named == list(sdlc.CONFIG_KEYS["docs"])
        assert "`docs.reviewed`" in text and "\nreviewed = [" in example


    def test_the_factory_readme_has_a_row_for_every_reviewer() -> None:
        """R12.3."""
        rows = {
            line.split("|")[1].strip(): line
            for line in (ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").splitlines()
            if line.startswith("| `")

### Call 19

Command:
    grep -rn "_bring_up_behind\|brought_up\|left_out" tests/*.py | head -20
Exit: 0
Output:
    tests/test_archive.py:2302:def test_a_ref_left_before_a_failed_merge_is_brought_up_to_main(tmp_path, gh, capsys) -> None:
    tests/test_factory_eval.py:257:    assert out["paths"] == ["other.md"] and out["left_out"] == ["README.md"]
    tests/test_findings.py:166:def test_a_malformed_section_is_a_problem_and_left_out(tmp_path, section, problem) -> None:
    tests/test_land.py:1975:    left_out = "Nits taken in: 2026-11-17-11\n  - 2026-11-17-1 is left out"
    tests/test_land.py:1976:    assert named(left_out) == ["2026-11-17-11"], "a sub-bullet naming an id retires nothing"
    tests/test_land.py:4510:def test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack(tmp_path, capsys):
    tests/test_land.py:4523:    assert code == 0 and out["state"] == "begun" and out["left_out"] == [], out
    tests/test_land.py:4524:    assert list(out["brought_up"]) == [tree.name], out
    tests/test_land.py:4533:def test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was(tmp_path, capsys):
    tests/test_land.py:4551:    assert code == 0 and out["brought_up"] == {}, out
    tests/test_land.py:4552:    assert [o["change"] for o in out["left_out"]] == [stale.name], out
    tests/test_sdlc.py:2179:def test_a_key_left_out_reads_as_none() -> None:
    tests/test_skills.py:1835:    assert "It fixes nothing and files nothing." in review and "`left_out`" in review
    tests/test_upstream.py:242:    assert shown["left_out"] == ["Files"]
    tests/test_upstream.py:331:    assert "What happens: it named the host" in shown["left_out"]

### Call 20

Command:
    sed -n 4440,4570p tests/test_land.py
Exit: 0
Output:
        assert code == 0 and out["brought_up"] == {}, out
        assert [o["change"] for o in out["left_out"]] == [stale.name], out
        assert _git(stale, "rev-parse", "HEAD") == head, "never moved"
        assert (stale / "README.md").read_text(encoding="utf-8").startswith("stale's one\n")
        code, out = _run(capsys, L.cmd_train, root)
        assert (out["next"], out["change"]) == ("commit", late.name), out
        assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(stale.name, "refusal")], out
        assert "conflicts with main in README.md" in out["ejected"][0]["reason"], out


    def test_the_behind_bound_is_the_base_branchs(tmp_path) -> None:
        """289 R2: `[land] behind` is read from the base branch alone, a whole number above 0,
        default 20; a change's own is never read, and a bad value warns and leaves the default."""
        root = _repo(tmp_path)
        assert factory.load_config(root)[0]["land"]["behind"] == 20, "the default"
        _git(root, "checkout", "-q", "-b", "change")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 5\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a change lowers its own bound")

### Call 21

Command:
    grep -n "TRAIN_LOG\|_log_train(" plugins/factory/scripts/*.py scripts/*.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7391:TRAIN_LOG = "sdlc-factory-trains.jsonl"
    plugins/factory/scripts/landing.py:2950:def _log_train(root: Path, row: dict) -> None:
    plugins/factory/scripts/landing.py:2951:    """Append `row` to the train log (`factory.TRAIN_LOG`, 308 R4) in the git common dir: a
    plugins/factory/scripts/landing.py:2958:        with (where / factory.TRAIN_LOG).open("a", encoding="utf-8", newline="\n") as f:
    plugins/factory/scripts/landing.py:2966:    (`_log_train()`) with the `began` of the state it removes."""
    plugins/factory/scripts/landing.py:2977:            _log_train(root, {"began": began, "ended": factory._utc_now()})
    plugins/factory/scripts/landing.py:3358:    _log_train(main, {"began": state["began"]})
    scripts/closing.py:408:    log = where / records.TRAIN_LOG if where else None
    scripts/factory_records.py:210:TRAIN_LOG = "sdlc-factory-trains.jsonl"
    scripts/factory_records.py:1580:    """Every train's span in the train log (`TRAIN_LOG`): each `began` to the `ended` logged with

### Call 22

Command:
    sed -n 1578,1610p scripts/factory_records.py
Exit: 0
Output:
                for s in spans:
                    if s[1] is None and s[0] != began:
                        s[1] = max(s[0], began)
                spans.append([began, None])
                continue
            # An end closes the latest open begin with its `began`, else stands alone.
            at = next((s for s in reversed(spans) if s[0] == began and s[1] is None), None)
            if at is not None:
                at[1] = ended
            else:
                spans.append([began, ended])
        found = [(s, e if e is not None else closed) for s, e in spans]
        return [(s, e) for s, e in found if s <= e]


    # ---------------------------------------------------------------- the gate record
    #
    # `sdlc.py gate` records a hand gate's attempt in the change's `build/gate.md`, in the shape
    # `factory.py gate` writes `build/round-<N>.gate.md`, so the board and status read both alike.
    CLONE_MARK = "<path-to-clone>"

### Call 23

Command:
    grep -n "relanded\|def _ready\b\|def _ready(\|def _repo(\|def _run(" tests/test_land.py | head -20
Exit: 0
Output:
    70:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    441:def _repo(tmp_path: Path) -> Path:
    452:def _ready(

### Call 24

Command:
    sed -n 60,80p tests/test_land.py; sed -n 441,520p tests/test_land.py; grep -n "train --stop\|stop=True" tests/test_land.py | head -10; grep -rln "relanded" tests/
Exit: 0
Output:
        _train(root, capsys, [first, second])
        for tree in (first, second):
            code, out = _run(capsys, factory.landing.cmd_train, root)
            assert (out["next"], out["change"]) == ("commit", tree.name), out
            code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "auto")
            assert (code, out["state"]) == (0, "committed"), out
            assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
        code, out = _run(capsys, factory.landing.cmd_train, root)
        assert (out["next"], out["change"]) == ("stack", second.name), "the first never moved"
        assert out["onto"] == _git(first, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.landing.cmd_resolve, second, "002", False, onto=out["onto"])
        assert (code, out["state"], out["conflicted"], out["round"]) == (
            0,
            "conflict",
            ["README.md"],
            1,
        )
        code, out = _run(capsys, factory.landing.cmd_train, root)
        assert (out["next"], out["files"]) == ("resolve", ["README.md"]), out
    tests/test_train.py

### Call 25

Command:
    grep -n "relanded" tests/test_train.py | head; grep -n "^def _\|^from\|^import" tests/test_train.py | head -40
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 26

Command:
    grep -n "relanded" tests/test_train.py | head; grep -n "^def _\|^from\|^import" tests/test_train.py | head -40
Exit: 0
Output:
    37:def _load(name: str, path: Path):
    52:def _in_process(request, monkeypatch) -> None:
    70:def _editor_fails(monkeypatch) -> None:
    80:def _git(root: Path, *args: str) -> str:
    87:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    96:def _plain_repo(tmp_path: Path) -> Path:
    109:def _shipped(root: Path, slug: str, counter: bool = True) -> tuple[Path, Path]:
    214:def _close_env() -> dict[str, str]:
    344:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    362:def _ready(
    409:def _folder(tree: Path) -> Path:
    413:def _move(root: Path, n: int) -> None:
    446:def _entry(name: str, **parts) -> dict:
    484:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    492:def _keeping(name: str):
    509:def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
    517:def _first_parent(root: Path) -> list[str]:
    521:def _state_file(root: Path) -> Path:
    784:def _gate_attempts(root: Path, rev: str, name: str) -> list[dict]:
    804:def _closes(root: Path) -> dict[str, str]:

### Call 27

Command:
    grep -rn "_unlanded\|base ignores\|base_ignored" tests/*.py | head -20
Exit: 0
Output:
    tests/test_land.py:2023:    """405: the base ignores `gen/` by a line it added after the change branched. A file there,
    tests/test_land.py:2036:    _git(root, "commit", "-q", "-am", "the base ignores gen/")
    tests/test_land.py:2043:    # from the script, whatever the base ignores.
    tests/test_modules.py:181:    # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
    tests/test_modules.py:182:    "_unlanded",
    tests/test_modules.py:1175:    ("landing.py", "_base_ignored"): ["{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}"],
    tests/test_modules.py:1255:    ("landing.py", "_base_ignored"): [

### Call 28

Command:
    sed -n 2015,2075p tests/test_land.py; sed -n 170,190p tests/test_modules.py; grep -rn "gate output\|a gate's output the base ignores\|def test.*snapshot.*ignor\|ignored" tests/test_factory*.py | head
Exit: 0
Output:
        "checks_sha",
        # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
        "cmd_precheck",
        # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
        "_unlanded",
    }

    # 171 R1: the build loop's one reading, and every function only it calls.
    RUN_STATE_NAMES = {
        "loop_state",
        "early_stop",
        "settled",
        "_untouched",
    tests/test_factory_gate.py:491:    """Nit 2026-11-18-72: the scan also refuses each regex in the main checkout's gitignored
    tests/test_factory_park.py:216:    """R3: an UNTIL that won't parse is ignored, and the record says so in a `- NOTE:` line; one
    tests/test_factory_loop.py:92:    out, the good ones kept; a change's own setting is ignored, with a warning."""
    tests/test_factory_seed.py:224:        ("ignored", "", "/sdlc:intent"),
    tests/test_factory_seed.py:239:    if case == "ignored":
    tests/test_factory_seed.py:249:    if case in ("ignored", "batch", "batch-in-group"):
    tests/test_factory_seed.py:1273:    assert code == 1 and any("ignored" in r for r in out["refusals"]), out

### Call 29

Command:
    grep -rn "415" tests/*.py | grep -v "^tests/test_land.py:45" | head -20
Exit: 0
Output:
    tests/test_land.py:4870:    """415: gate output under a path the base branch's committed rules ignore, untracked in a
    tests/test_land.py:6352:    """415: a `land-fix --commit` that amended the fix in but stopped before saying it leaves its
    tests/test_modules.py:181:    # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.

### Call 30

Command:
    sed -n 4860,4920p tests/test_land.py; grep -n "def test.*accept_build\|accept_build(" tests/*.py | head
Exit: 0
Output:
        assert said in batch["batch"][0]["signals"], batch
        _hook(root, None)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        body = _git(tree, "log", "-1", "--format=%B")
        assert "Changed since its last review: README.md\n" in body, body
        assert metrics.parse_trailers(body)["landed"] == {"by": "person", "unreviewed": 1}
        assert factory.landing._unreviewed_at_test(tree, folder, cfg) == [], "landed: nothing read"


    tests/test_factory_loop.py:375:    build = factory.accept_build(root, folder)
    tests/test_factory_loop.py:383:        text.replace("Build: " + build, "Build: " + factory.accept_build(root, folder))
    tests/test_land.py:620:        _forge(folder / record, "ACCEPT", factory.accept_build(tree, folder))
    tests/test_land.py:2243:    build = factory.accept_build(tree, folder)
    tests/test_land.py:2253:    assert factory.accept_build(tree, folder) == build, "the record is outside what it records"
    tests/test_land.py:2300:    at_build = factory.accept_build(tree, folder)
    tests/test_land.py:2305:    assert factory.accept_build(tree, folder) == at_build
    tests/test_land.py:2308:    assert factory.accept_build(tree, folder) == at_build, "stamped, not yet committed"
    tests/test_land.py:2311:    assert factory.accept_build(tree, folder) == factory.landed_build(tree)
    tests/test_land.py:2329:    assert attempts[-1]["build"] == factory.accept_build(tree, folder)

### Call 31

Command:
    grep -n "^def test.*\(edit\|chang\|writes\)" tests/test_factory_gate.py | head; grep -n "^def _\|^def test_a_gate_that" tests/test_factory_gate.py | head -30
Exit: 0
Output:
    127:def test_without_round_check_the_round_gate_is_unchanged(tmp_path, capsys) -> None:
    207:def test_no_other_command_sees_the_changed_paths(tmp_path, capsys, monkeypatch) -> None:
    417:def test_a_reply_citing_its_own_change_by_number_is_filed_by_its_full_name(
    553:def test_a_gate_that_changes_the_tree_or_runs_too_long_fails(tmp_path, capsys, monkeypatch):
    734:def test_fresh_fast_forwards_a_change_behind_the_base(tmp_path, capsys) -> None:
    1119:def test_a_green_check_writes_nothing_and_never_clears_the_gate(tmp_path, capfd) -> None:
    100:def _round_config(root: Path, check: str, fast: str | None, build: str | None = None) -> None:
    107:def _attempt_lines(folder: Path, name: str = "round-1.gate.md") -> list[str]:
    230:def _orphaned(root: Path) -> None:
    348:def _forbidden_shapes() -> re.Pattern:
    553:def test_a_gate_that_changes_the_tree_or_runs_too_long_fails(tmp_path, capsys, monkeypatch):
    712:def _behind(tmp_path: Path, slug: str = "fresh") -> tuple[Path, Path]:
    728:def _no_stash_or_merge(root: Path) -> None:
    838:def _second_change(root: Path, tmp_path: Path) -> Path:
    1189:def _cores(monkeypatch, count: int | None) -> None:

### Call 32

Command:
    sed -n 1,100p tests/test_factory_gate.py | grep -n "import\|^def\|_change\|_repo" | head -30; sed -n 553,600p tests/test_factory_gate.py
Exit: 0
Output:
        _build_report(root, 1)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["next"]) == ("light", "gate")


    def test_a_reviewed_round_is_never_gated_after_the_fact(tmp_path, capsys) -> None:
        """R14: a run from before the gate, its round reviewed with no gate file, reads as it did."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _round(root, 1, code="CHANGES")
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("arbitrate", 1) and out["problems"] == []


    def test_close_counts_the_red_gates_only_for_a_run_that_had_one(tmp_path, capsys) -> None:
        """R10: `gate_fail` from the committed gate files reaches `Sdlc-Rework`; a run with no gate
        file says nothing, never 0, so an old trailer reads as unknown."""
        metrics = sdlc.metrics
        root = _change(tmp_path)
        _gate_config(root, "test -f fixed.txt")

### Call 33

Command:
    grep -n "def _change\|def _gate_config\|def _gate\b\|def _gate(" tests/factory_helpers.py tests/test_factory_gate.py; sed -n "$(grep -n 'def _change' tests/factory_helpers.py | cut -d: -f1),+40p" tests/factory_helpers.py; sed -n "$(grep -n 'def _gate_config' tests/factory_helpers.py | cut -d: -f1),+20p" tests/factory_helpers.py
Exit: 0
Output:
        """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
        whose own checkout then has no config of its own."""
        _git(root, "checkout", "-q", "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", ".sdlc/config.toml")
        _git(root, "commit", "-q", "-m", "gate")
        _git(root, "checkout", "-q", NAME)


    def _gate(root, capsys) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_gate, root, "008")


    def _fixed(root: Path, n: int = 1) -> None:
        """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
        snapshot together, reads the build as a new one."""
        report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
        report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")

### Call 34

Command:
    sed -n 2230,2260p tests/test_land.py; sed -n 19,50p tests/test_factory_gate.py
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 35

Command:
    sed -n 2230,2260p tests/test_land.py; sed -n 19,50p tests/test_factory_gate.py
Exit: 0
Output:
        _escalated,
        _files,
        _fixed,
        _from_main,
        _gate,
        _gate_config,
        _git,
        _load,
        _main_moves,
        _on_main,
        _round,
        _run,
        _verdicts,
        _verified,
        factory,
        needs_uv,
        sdlc,
    )

    # ---------------------------------------------------------------- the gate

### Call 36

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores 2>&1 | tail -15
Exit: 0
Output:
            (tree / "out").mkdir()
            (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
            assert "out/" in _git(tree, "status", "--porcelain"), "untracked in the change's own rules"
    >       assert factory.accept_build(tree, folder) == build, "ignored gate output never counts"
    E       AssertionError: ignored gate output never counts
    E       assert '850d3ec19a40cc32' == 'bb63d2ce9bd9dafc'
    E
    E         - bb63d2ce9bd9dafc
    E         + 850d3ec19a40cc32

    tests/test_land.py:2250: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores
    FAILED tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores
    2 failed in 2.32s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'FAIL', ...}
    E       assert (1, 'FAIL') == (0, 'PASS')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff

### Call 38

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    return found


    @memo_call
    def cmd_snapshot('''
    new='''    return found


    def _landing_hashes(root: Path, base: str) -> dict[str, str]:
        """`_tree_hashes()` less every path that can never land (`landing._unlanded()`, 415), a
        gate's output the base ignores: the one rule a round's snapshot, the gate's before/after
        compare and `accept_build()`'s digest share, so ignored output never moves any of them (422).
        Nothing is deleted: such a path is only not counted."""
        hashes = _tree_hashes(root, base)
        never = landing._unlanded(root, base, list(hashes))
        return {p: digest for p, digest in hashes.items() if p not in never}


    @memo_call
    def cmd_snapshot('''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    hashes = _tree_hashes(root, base)
        never = landing._unlanded(root, base, list(hashes))
        lines = [f"{digest}  {p}\\n" for p, digest in hashes.items() if p not in never]
    '''
    new='''    lines = [f"{digest}  {p}\\n" for p, digest in _landing_hashes(root, base).items()]
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    for a in ('before = _tree_hashes(root, base)','after = _tree_hashes(root, base)'):
        assert s.count(a)==1; s=s.replace(a,a.replace('_tree_hashes','_landing_hashes'))
    old='(_tree_hashes(root, base) if base else {})'
    assert s.count(old)==1; s=s.replace(old,'(_landing_hashes(root, base) if base else {})')
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "_landing_hashes\|_tree_hashes" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4477:def _tree_hashes(root: Path, base: str) -> dict[str, str]:
    4487:def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    4488:    """`_tree_hashes()` less every path that can never land (`landing._unlanded()`, 415), a
    4492:    hashes = _tree_hashes(root, base)
    4511:    lines = [f"{digest}  {p}\n" for p, digest in _landing_hashes(root, base).items()]
    6775:            before = _landing_hashes(root, base)
    6790:            after = _landing_hashes(root, base)
    10240:    for p, h in sorted((_landing_hashes(root, base) if base else {}).items()):

### Call 39

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    """Every path the change touches, as path → its content's sha256, or `deleted`: what a
        snapshot records, and what the gate compares before and after it runs."""'''
    new='''    """Every path the change touches, as path → its content's sha256, or `deleted`. A snapshot,
        the gate's compare and the acceptance digest read it less what can never land
        (`_landing_hashes()`, 422)."""'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    path it touches outside its folder and of its `checks.md`, so the record'''
    new='''    path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
        its `checks.md`, so the record'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 10222,10232p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return False
        rel = (folder / "intent.md").relative_to(root).as_posix()
        return frontmatter(_git(root, "show", f"HEAD:{rel}") or "").get("stage") != "shipped"


    def accept_build(root: Path, folder: Path) -> str:
        """The build an accept attempt ran on: before the landing commits the change (`stage: build`,
        where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every
        path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
        its `checks.md`, so the record, in the folder, never
        changes the identity it records; after, its commit (`landed_build()`). A change ship stamped

### Call 40

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_land.py::test_a_path_the_base_ignores_is_never_unreviewed tests/test_factory_gate.py::test_a_gate_that_changes_the_tree_or_runs_too_long_fails 2>&1 | tail -3
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 2.86s

### Call 41

Command:
    sed -n 10227,10236p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def accept_build(root: Path, folder: Path) -> str:
        """The build an accept attempt ran on: before the landing commits the change (`stage: build`,
        where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every
        path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
        its `checks.md`, so the record, in the folder, never changes the identity it records; after,
        its commit (`landed_build()`). A change ship stamped
        whose commit failed (`_commit_failed()`) keeps the digest: ship writes only in its
        folder, so a rerun matches the `PASS` it shipped on, and an edit since doesn't (308 R12)."""
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        stage = meta.get("stage")

### Call 42

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: arbiter
    E           assert 'nor a `checks.md` check that proves it (only a revert could fail it)' in '--- name: arbiter description: Weighs each CHANGE line one review round of a factory build asked for against the code...eason follows the last ` —
    1 failed in 0.39s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.12s

### Call 44

Command:
    grep -rn "no code or no test\|really has no code" tests/ plugins/ docs/ | head
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 45

Command:
    grep -rn "no code or no test\|really has no code" tests/ plugins/ docs/ | head
Exit: 0
Output:
    plugins/factory/agents/arbiter.md:56:it names really has no code, or neither a test that would fail without it nor a `checks.md` check

### Call 46

Command:
    grep -n "^def _train\b\|^def _train(" tests/test_land.py; sed -n "$(grep -n '^def _train(' tests/test_land.py | cut -d: -f1),+12p" tests/test_land.py; grep -n "^import pytest" tests/test_land.py
Exit: 0
Output:
    3872:def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
        """Begin a train over `trees`' changes, unless one is under way."""
        if factory.read_train(root) is not None:
            return
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[t.name for t in trees], by=by)
        assert code == 0 and out["state"] == "begun", out


    def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
        """The change landed and stacked on the base through a train of one, as the skill does it:
        `land --by` (committed), then the stack the reading names. Returns the stack's output, state
        `stacked` with its round when the base moved, else the reading, `next: close`."""
        num = tree.name.split("-")[0]
    24:import pytest

### Call 47

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    _train(root, capsys, [tree])
        code, out = _run(capsys, L.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        code, out = _run(capsys, L.cmd_train, root, stop=True)'''
    assert s.count(old)==1
    s=s.replace(old, old.replace('[tree])','[tree], by="person")'))
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move 2>&1 | grep -E "^E|passed|failed|Error" | head -12
Exit: 0
Output:
    E       TypeError: 'NoneType' object is not subscriptable
    tests/test_land.py:4603: TypeError
    E       KeyError: 'moved'
    tests/test_land.py:4632: KeyError
    2 failed in 4.78s

### Call 48

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    # 1. begin: build state before moves
    old='''    brought, left = _bring_up_behind(cfg, picked, base)
        if len(left) == len(picked):
            return factory.emit({"refusals": list(left.values())}, 1)
        tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or ""
    '''
    new='''    tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or ""
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    # A far-behind change git couldn't bring up to date is left out from the start, as ejected
        # on a refusal: nothing was stacked or committed, so there is nothing to put back (415).
        for name, reason in left.items():
    '''
    new='''    # Each far-behind change's undo is in the state before its branch moves (422).
        brought, left = _bring_up_behind(main, cfg, state, picked, base)
        if len(left) == len(picked):
            # Nothing moved, and no train began: the provisional state goes, logged as no train.
            if path := train_path(main):
                path.unlink(missing_ok=True)
            return factory.emit({"refusals": list(left.values())}, 1)
        # A far-behind change git couldn't bring up to date is left out from the start, as ejected
        # on a refusal: nothing was stacked or committed, so there is nothing to put back (415).
        for name, reason in left.items():
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    # 2. _bring_up_behind
    old=s[s.index('def _bring_up_behind('):s.index('def _stored_fixes(')]
    new='''def _bring_up_behind(
        main: Path, cfg: dict, state: dict, picked: list[dict], base: str
    ) -> tuple[dict[str, str], dict[str, str]]:
        """Each picked change at or past `[land] behind` commits behind `base` (`_behind_base()`),
        brought up to date in its worktree before the train's first stack, by `fresh`'s own move
        (`factory.fresh_branch()`), so its conflicts are settled once, by git (415). The landing's
        question names it (`BEHIND_SAID`). Before any branch moves, each one's entry in `state`
        records `moved`: the commit it was at (`from`) and the undo, `sdlc.py base`'s own, and the
        state is written, so a begin killed part way leaves the record `--stop` and the person can
        use; each move then records `fresh`'s own state and undo, written again (422). `fresh`'s
        state by change, and why by change for one it refused: a conflict git can't settle, aborted
        and left as it was for the person, never resolved by an agent."""
        bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
        due = [r for r in picked if _behind_base(Path(r["worktree"]), base)[0] >= bound]
        for r in due:
            tree = Path(r["worktree"])
            head = factory._git(tree, "rev-parse", "HEAD") or ""
            state["changes"][r["change"]]["moved"] = {
                "from": head, "undo": f"git -C {tree} reset --keep {head}", "state": None,
            }  # fmt: skip
        if due:
            write_train(main, state)
        brought, left = {}, {}
        for r in due:
            moved = state["changes"][r["change"]]["moved"]
            done, undo, why = factory.fresh_branch(Path(r["worktree"]), r["change"], base)
            if why:
                left[r["change"]] = f"couldn't be brought up to date on {base}: {why}"
                moved.update(state="refused", undo=None)
            else:
                brought[r["change"]] = done
                moved.update(state=done, undo=undo or moved["undo"])
            write_train(main, state)
        return brought, left


    def _back_to(mine: dict) -> str | None:
        """The commit a put-back returns change `mine` to: the one it had before `train --begin`
        moved it (`moved`, 422) when that was its own landing commit (`relanded`), so the move is
        undone with the rest; else its pre-train commit, `pre`. A change committed only after its
        move has no commit before the move to go back to that holds its work."""
        moved = mine.get("moved") or {}
        if moved.get("from") and moved.get("state") != "refused" and mine.get("relanded"):
            return moved["from"]
        return mine.get("pre")


    '''
    s=s.replace(old,new)
    # 3. _put_back
    old='''    head = factory._git(tree, "rev-parse", "HEAD") or ""
        if not mine.get("pre") or head == mine["pre"]:
            return None, None
        _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
        kept = factory._git(tree, "rev-parse", "HEAD") or head
        done = _git_run(tree, ["reset", "-q", "--keep", mine["pre"]])
        if done.returncode:
            return None, f"git reset --keep {mine['pre'][:12]} refused: {done.stderr.strip()[-300:]}"
    '''
    new='''    head = factory._git(tree, "rev-parse", "HEAD") or ""
        back = _back_to(mine)
        if not back or head == back:
            return None, None
        _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
        kept = factory._git(tree, "rev-parse", "HEAD") or head
        done = _git_run(tree, ["reset", "-q", "--keep", back])
        if done.returncode:
            return None, f"git reset --keep {back[:12]} refused: {done.stderr.strip()[-300:]}"
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''        if factory._git(tree, "cat-file", "-e", f"{mine['pre']}:{path}") is not None:
                factory._git(tree, "checkout", "-q", mine["pre"], "--", path)'''
    new='''        if factory._git(tree, "cat-file", "-e", f"{back}:{path}") is not None:
                factory._git(tree, "checkout", "-q", back, "--", path)'''
    assert s.count(old)==1; s=s.replace(old,new)
    # 4. stop names the move's undo
    old='''        put_back.append({"change": name, "undo": undo,
                             "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]})  # fmt: skip'''
    new='''        entry = {"change": name, "undo": undo,
                     "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
            moved = mine.get("moved") or {}
            if moved.get("undo") and moved.get("state") != "refused" and _back_to(mine) != moved["from"]:
                entry["moved_undo"] = moved["undo"]  # its work is only after the move: the person's
            put_back.append(entry)'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "def train_path" plugins/factory/scripts/landing.py; sed -n "$(grep -n 'def _put_back' plugins/factory/scripts/landing.py | cut -d: -f1),+8p" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2945:def train_path(root: Path) -> Path | None:
    def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
        """A change's branch back at its pre-train commit, `git reset --keep`, its records from the
        train's attempt (the gate files, its landing round, its steps) checked out into its folder
        for the caller to record over and amend in: the undo, and why it couldn't. Its own documents
        (`FIX_DOCS`) go back to the pre-train commit's, or away where it has none, so a landing fix's
        edit to them goes with the fix's code (400 R1): between the two commits nothing else writes
        them."""
        if factory._rebasing(tree):
            factory._git(tree, "rebase", "--abort")

### Call 49

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack tests/test_land.py::test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was 2>&1 | grep -E "^E|passed|failed|Error" | head -12
Exit: 0
Output:
            CalledProcessError. The CalledProcessError object will have the return code
                    raise ValueError('stdin and input arguments may not both be used.')
                    raise ValueError('stdout and stderr arguments may not be used '
    >               raise CalledProcessError(retcode, process.args,
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-1600/test_a_begin_killed_after_a_mo0/host/.claude/worktrees/001-stale', 'reset', '--k
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
    1 failed, 3 passed in 8.66s

### Call 50

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    tree = _ready(root, "stale", "stale's one")
        _behind_by(root, 25)
        head = _git(tree, "rev-parse", "HEAD")
        moving = factory.fresh_branch'''
    new='''    tree = _ready(root, "stale", "stale's one")
        _behind_by(root, 25, start=1)  # main touches nothing the work does, so `reset --keep` can
        head = _git(tree, "rev-parse", "HEAD")
        moving = factory.fresh_branch'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo 2>&1 | grep -E "^E|passed|failed|Error" | head -8
Exit: 0
Output:
    1 passed in 3.49s

### Call 51

Command:
    echo $SDLC_CPUS
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 52

Command:
    echo $SDLC_CPUS
Exit: 0
Output:
    1

### Call 53

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_factory_gate.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_factory_gate.py tests/test_skills.py
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/landing.py:3958:101
         |
    3956 |                  "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
    3957 |         moved = mine.get("moved") or {}
    3958 |         if moved.get("undo") and moved.get("state") != "refused" and _back_to(mine) != moved["from"]:
         |                                                                                                     ^
    3959 |             entry["moved_undo"] = moved["undo"]  # its work is only after the move: the person's
    3960 |         put_back.append(entry)
         |

    Found 1 error.

### Call 54

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_factory_gate.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_factory_gate.py tests/test_skills.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

### Call 55

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_git_reads.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 90%]
    ................                                                         [100%]
    160 passed in 59.72s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_land.py -k "behind or stop or eject or put_back or accept or begin or ignore or digest" 2>&1 | tail -3
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed, 236 deselected in 40.88s

### Call 57

Command:
    uv run --group dev pytest -q tests/test_train.py -k "stop or eject or begin or put_back" 2>&1 | tail -3
Exit: 75
Output:
    422-landing-robustness-undo-first-ignored-digest-checks-proof: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 58

Command:
    uv run --group dev pytest -q tests/test_train.py -k "stop or eject or begin or put_back" 2>&1 | tail -3
Exit: 0
Output:
    ........................................................                 [100%]
    56 passed, 219 deselected in 136.76s (0:02:16)

### Call 59

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_path_the_base_ignores_is_never_unreviewed
Exit: 0
Output:
    ........................................................................ [ 69%]
    ...............................                                          [100%]
    103 passed in 37.50s

### Call 60

Command:
    uv run --group dev pytest -q tests/test_land.py -k "behind or stop or eject or put_back or accept or begin or ignore or digest"
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed, 236 deselected in 41.74s

### Call 61

Command:
    uv run --group dev pytest -q tests/test_train.py -k "stop or eject or begin or put_back"
Exit: 0
Output:
    ........................................................                 [100%]
    56 passed, 219 deselected in 134.49s (0:02:14)

### Call 62

Command:
    git status --porcelain && git diff --stat
Exit: 0
Output:
     M plugins/factory/agents/arbiter.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_factory_gate.py
     M tests/test_land.py
     M tests/test_skills.py
    ?? .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/
     plugins/factory/agents/arbiter.md  |  4 +-
     plugins/factory/scripts/factory.py | 34 ++++++++++------
     plugins/factory/scripts/landing.py | 82 +++++++++++++++++++++++++++-----------
     tests/test_factory_gate.py         | 20 ++++++++++
     tests/test_land.py                 | 78 ++++++++++++++++++++++++++++++++++++
     tests/test_skills.py               | 10 +++++
     6 files changed, 192 insertions(+), 36 deletions(-)

