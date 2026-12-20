# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: efcb7dd4-a8de-4367-b4a2-db5fe64f30fd
Task: build

### Call 1

Command:
    ls .sdlc/work/480-patched-change-lands-in-one-step/ && cat .sdlc/work/480-patched-change-lands-in-one-step/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Letting `_run_loop()` allow one repeated `commit`.** That only hides the mismatch, and it weakens the stop that catches a step that really didn't take.
    - **Writing the record after ship and staging it alone.** That also works, but writing it before `_record_land("ship")` follows the same pattern as the `ship` step record, and lets ship's staging carry it. If ship turns out not to stage the

    ## Verification

    Run unattended (the factory's gate):

    - `uv run --group dev pytest tests/test_land.py -k "patch" -q`: R1, R2 and R4's tests pass, with no failures.
    - `uv run --group dev pytest tests/test_train.py -k "patch or put_back" -q`: R3's new test and `test_a_put_back_change_takes_its_patch_into_its_landing_commit` (R5) pass. On today's code, R3's test fails with the reason `train named commit
    - `grep -n "before its first landing" plugins/factory/README.md`: prints one line (R6, the `checks.md` section).
    - `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` all pass.

    The person's, after it lands:

    - The next real train that holds a change whose patch round ended `done` at `stage: test` reaches `stack` for it in one `land` call, without the "twice in a row" stop. Its landed commit has the `Patched (patch-<k>):` paragraph and `build/pa

    ?? .sdlc/work/480-patched-change-lands-in-one-step/
    1f7e2f56 File 2026-12-20-4
    598b4ca9 Close 478-agent-park-loose-ends
    115ec579 An agent park survives its siblings, and a parked step writes no snapshot

### Call 2

Command:
    grep -n "def _land_step\|def _land_commit\|def _amend_patch\|def patch_unamended\|def land_message\|def _patched_line\|def _ship_args\|def patch_asks\|def done_patches\|def patch_snapshot\|def _stage\b\|def _stage(\|def _commit_failed\|def _dispose\|def _set_impact\|def _landing_commit\|patch_unamended()" plugins/factory/scripts/landing.py
Exit: 0
Output:
    925:def patch_snapshot(root: Path, folder: Path, reviewed: bool = False) -> dict[str, str] | None:
    2131:def land_message(
    2193:def _set_impact(intent: Path, impact: str) -> bool:
    2256:def _dispose(root: Path, folder: Path, pre: dict) -> tuple[list[str], str | None]:
    2431:def _land_step(root: Path, ident: str, by: str) -> int:
    2530:def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
    2570:def _stage(root: Path, *paths: str) -> str | None:
    2602:def _land_commit(
    2746:def patch_unamended(root: Path, folder: Path) -> list[int]:
    2756:def _patched_line(folder: Path, k: int, ask: dict) -> str:
    2767:def _amend_patch(root: Path, folder: Path) -> str | None:
    2769:    (`patch_unamended()`) into it (R18): its paths staged with the folder, and a `Patched
    3369:def _landing_commit(tree: Path, name: str) -> str | None:

### Call 3

Command:
    grep -n "^def _patch_diff\|^def patch_asks\|^def done_patches\|^def patch_path\|^def _vouch\|^def vouched\|^def _commit_failed\|^def worktree_tree\|^def read_patch_words\|^def _record_land\|^PATCH_RECORDS" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4207:PATCH_RECORDS = {
    4224:def patch_path(folder: Path, k: int, record: str) -> Path:
    4262:def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    4291:def done_patches(root: Path, folder: Path) -> set[int]:
    4885:def _record_land(
    5457:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    5486:def vouched(root: Path, folder: Path, path: Path) -> bool:
    5497:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    9132:def read_patch_words(folder: Path, ident: str) -> str | None:
    9143:def worktree_tree(root: Path) -> str | None:
    9174:def _patch_diff(root: Path, base_tree: str) -> tuple[str | None, list[str] | None]:
    12882:def _commit_failed(root: Path, folder: Path) -> bool:

### Call 4

Command:
    sed -n 3700,3780p plugins/factory/scripts/landing.py && sed -n 3360,3400p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if f"\n{factory.LANDED}: " not in "\n" + body.strip():
            return None
        return head if factory.frontmatter(intent.strip()).get("stage") == "shipped" else None


    def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
        """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
        it, 422), `git reset --keep`, its records from the
        train's attempt (the gate files, its landing round, its steps) checked out into its folder
        for the caller to record over and amend in: the undo, and why it couldn't."""
        if factory._rebasing(tree):
            factory._git(tree, "rebase", "--abort")
        head = factory._git(tree, "rev-parse", "HEAD") or ""
        back = _back_to(mine)
        if not back or head == back:
            return None, None
        _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
        kept = factory._git(tree, "rev-parse", "HEAD") or head
        done = _git_run(tree, ["reset", "-q", "--keep", back])
        if done.returncode:

### Call 5

Command:
    sed -n 4200,4310p plugins/factory/scripts/factory.py && sed -n 5450,5510p plugins/factory/scripts/factory.py && sed -n 9130,9200p plugins/factory/scripts/factory.py && sed -n 12880,12900p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _commit_failed(root: Path, folder: Path) -> bool:
        """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
        no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
        committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
        if f"\n{LANDED}: " in "\n" + (_git(root, "log", "-1", "--format=%B") or ""):
            return False
        rel = (folder / "intent.md").relative_to(root).as_posix()
        return frontmatter(_git(root, "show", f"HEAD:{rel}") or "").get("stage") != "shipped"


    def accept_build(root: Path, folder: Path) -> str:
        """The build an accept attempt ran on: before the landing commits the change (`stage: build`,
        where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every
        path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
        its `checks.md`, so the record, in the folder, never changes the identity it records; after,
        its commit (`landed_build()`). A change ship stamped whose commit failed (`_commit_failed()`)
        keeps the digest: ship writes only in its folder, so a rerun matches the `PASS` it shipped
        on, and an edit since doesn't (308 R12)."""
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))

### Call 6

Command:
    grep -n "def test_a_put_back_change_takes_its_patch\|def test_a_landing_whose_commit_failed_commits_on_rerun\|def _hook\b\|def _hook(\|patch_round\|def _patched\|def _done_patch\|def _open_patch" tests/test_train.py tests/test_land.py tests/*.py | head -50
Exit: 0
Output:
    tests/test_train.py:4429:def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:
    tests/test_train.py:4499:def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    tests/test_land.py:1725:def _hook(root: Path, says: str | None) -> None:
    tests/test_land.py:1750:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    tests/test_land.py:6042:def test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review(
    tests/test_autopilot.py:760:def test_autopilot_never_runs_a_patch_round(tmp_path, capsys, monkeypatch, as_the_person) -> None:
    tests/test_board.py:1439:def _patched(root: Path, folder: Path, k: int = 1, report: str = BUILT_ALL) -> None:
    tests/test_factory_decisions.py:2474:def test_a_look_answered_fix_is_built_by_a_patch_round(tmp_path, capsys) -> None:
    tests/test_land.py:1725:def _hook(root: Path, says: str | None) -> None:
    tests/test_land.py:1750:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    tests/test_land.py:6042:def test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review(
    tests/test_patch_round.py:79:def test_start_offers_a_patch_round_where_the_build_is_behind_an_answer(
    tests/test_patch_round.py:119:def test_fresh_holds_a_change_a_patch_round_takes(tmp_path, capsys, monkeypatch) -> None:
    tests/test_patch_round.py:464:        "factory_records_patch_round", ROOT / "scripts" / "factory_records.py"
    tests/test_skills.py:2037:def test_land_sends_a_kept_change_back_to_the_patch_round() -> None:
    tests/test_skills.py:2057:def test_the_build_skill_runs_the_patch_round() -> None:
    tests/test_train.py:4429:def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:
    tests/test_train.py:4499:def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    tests/test_update.py:166:def _hook(host: Path, capsys) -> str:

### Call 7

Command:
    sed -n 4400,4600p tests/test_train.py
Exit: 0
Output:
        root = bb.parents[2]
        assert factory.vouched_text(root, _folder(bb), record, text + "\n"), "vouched like any record"
        assert text.startswith("BUILD: PASS\n") and "Reused: land-1 attempt 1, build " in text, text
        assert "build: reused from land-1" in text and "Seconds:" not in text, text


    @needs_uv
    @pytest.mark.parametrize(
        "fixed, sensitive, how",
        [
            ("src/more.py", None, "same"),
            ("docs/bb.md", ["docs/"], "same"),
            ("docs/bb.md", None, "moved"),
            ("docs/bb.md", None, "batch"),
        ],
        ids=["build-when", "sensitive", "moved-base", "changed-batch"],
    )
    def test_a_fix_the_green_build_cant_cover_runs_it_in_full(
        tmp_path, capsys, fixed, sensitive, how
    ) -> None:

### Call 8

Command:
    sed -n 1,140p tests/test_land.py && sed -n 1715,1830p tests/test_land.py
Exit: 0
Output:
        lock, its record says to rerun the landing, and the train is never told to eject it; with the
        lock gone, the rerun commits. The lock file is never removed by the landing."""
        root = _repo(tmp_path)
        tree = _ready(root, "locked", "locked's one")
        before = _git(tree, "rev-parse", "HEAD")
        told: list[str] = []
        monkeypatch.setattr(factory.landing, "_train_fail", lambda r, f, why: told.append(why))
        lock = tree / _git(tree, "rev-parse", "--git-path", "index.lock")
        lock.write_text("", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "index.lock" in out["refusals"][0], out
        assert lock.is_file(), "the landing never removes git's lock"
        assert told == [], "a lock is no fault of the change's: the train never ejects it for one"
        step = factory.read_land_step((_folder(tree) / factory.LAND_STEP).read_text(encoding="utf-8"))
        assert step["step"] == "stop" and factory.landing.LOCK_PLAIN in step["problems"][0], step
        assert _git(tree, "rev-parse", "HEAD") == before
        lock.unlink()
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"

### Call 9

Command:
    sed -n 1,140p tests/test_patch_round.py && grep -n "^def \|^    def " tests/test_patch_round.py | head -60
Exit: 0
Output:
    45:def _start(root: Path, capsys, model: str | None = None) -> tuple[int, dict]:
    49:def _patch(root: Path, capsys, words: str | None = None) -> tuple[int, dict]:
    53:def _verdicts(root: Path, capsys, record: bool = False) -> dict:
    57:def _files(folder: Path) -> dict[str, bytes]:
    62:def _report(root: Path, k: int, *built: str) -> Path:
    71:def no_evidence_check(monkeypatch):
    79:def test_start_offers_a_patch_round_where_the_build_is_behind_an_answer(
    119:def test_fresh_holds_a_change_a_patch_round_takes(tmp_path, capsys, monkeypatch) -> None:
    138:def test_start_keeps_restart_for_an_escalate_with_nothing_to_patch(tmp_path, capsys) -> None:
    159:def test_patch_records_what_the_round_is_sent_and_nothing_else(
    229:def test_patch_tasks_run_only_in_turn_and_never_under_autopilot(
    265:def test_the_patch_gate_runs_round_check_on_its_own_paths(tmp_path, capsys) -> None:
    289:def test_a_review_is_due_on_a_sensitive_path_or_past_the_base_branchs_size(tmp_path) -> None:
    319:def test_patch_verdicts_walks_a_round_to_done_and_to_each_stop(
    401:def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(
    426:def test_every_patch_step_has_a_readme_row() -> None:
    438:def test_a_done_patch_builds_only_what_it_says_it_built(
    460:def _core():
    471:def test_the_decision_stands(tmp_path, capsys, monkeypatch, no_evidence_check) -> None:
    504:def test_a_carried_fix_is_offered_as_a_patch(tmp_path, capsys, no_evidence_check) -> None:

### Call 10

Command:
    grep -n "^def _ready\|^def _build_repo\|^def _begin\|^def _move\|^def _keeping\|^def _folder\|^def _repo\|^def _closes\|^def _run\b\|^def _run(" tests/test_train.py tests/test_land.py
Exit: 0
Output:
    tests/test_train.py:89:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    tests/test_train.py:805:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    tests/test_train.py:823:def _ready(
    tests/test_train.py:870:def _folder(tree: Path) -> Path:
    tests/test_train.py:874:def _move(root: Path, n: int) -> None:
    tests/test_train.py:945:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    tests/test_train.py:953:def _keeping(name: str):
    tests/test_train.py:1265:def _closes(root: Path) -> dict[str, str]:
    tests/test_train.py:4205:def _build_repo(
    tests/test_land.py:64:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    tests/test_land.py:435:def _repo(tmp_path: Path) -> Path:
    tests/test_land.py:446:def _ready(
    tests/test_land.py:729:def _folder(tree: Path) -> Path:
    tests/test_land.py:4662:def _move(root: Path, n: int) -> None:

### Call 11

Command:
    sed -n 800,960p tests/test_train.py && sed -n 4205,4240p tests/test_train.py && sed -n 430,520p tests/test_land.py
Exit: 0
Output:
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
        resolved = "first's one, and second's, quoting " + "<" * 7 + " mid-line\ntwo\nthree\n"
        (second / "README.md").write_text(resolved, encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_resolve, second, "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert _git(second, "rev-parse", "HEAD^") == _git(first, "rev-parse", "HEAD"), "stacked"
        folder = second / ".sdlc" / "work" / second.name

### Call 12

Command:
    grep -n "^def cmd_patch\b\|^def cmd_patch(\|^def patch_offer" plugins/factory/scripts/factory.py; grep -n "def cmd_patch(" -A 60 plugins/factory/scripts/factory.py | head -90
Exit: 0
Output:
    9477-    try:
    9478-        _vouch(root, folder, path, text)
    9479-    except OSError as e:
    9480-        return emit({"refusals": [f"couldn't vouch for the ask record, so wrote nothing: {e}"]}, 1)
    9481-    path.parent.mkdir(parents=True, exist_ok=True)
    9482-    path.write_text(text, encoding="utf-8", newline="\n")
    9483-    out = {"change": folder.name, "round": patch["round"], "to": path.relative_to(root).as_posix()}
    9484-    out.update(answers=[u["id"] for u in patch["answers"]], kept=patch["kept"],
    9485-               directions=list(dict.fromkeys(directions)))  # fmt: skip
    9486-    return emit(out)
    9487-
    9488-
    9489-@command(
    9490-    "patch",
    9491-    "open a patch round on a change at stage test, after the person's yes",
    9492-    arg("id"),
    9493-    arg("--words", help="the person's words in decisions.md (R1), if any"),
    9494-)
    9495-def cli_patch(root: Path, args) -> int:
    9496-    return cmd_patch(root, args.id, args.words)

### Call 13

Command:
    grep -n "^def cmd_ship" scripts/sdlc.py && grep -n "def cmd_ship" -A 120 scripts/sdlc.py | grep -n "add\|stage" | head -30
Exit: 0
Output:
    6116:def cmd_ship(
    11714:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    11793:def cmd_ship_preview(root: Path, ident: str, changed: list[str] | None = None) -> int:
    7:6122-    add: list[str] | tuple[str, ...] = (),
    10:6125-    """Stamp a change shipped and stage what it owns, for /sdlc:ship to commit: every tracked path
    12:6127-    ones included, and each untracked path `add` names, but never one `leave` names. Any other
    13:6128-    untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246).
    76:6191-            "fresh review ran: add `Fresh review: ran`, or `Fresh review: skipped, <why>`, to its "
    92:6207-            f"{'they apply' if len(unsaid) > 1 else 'it applies'}: add {lines}, to its note and "
    106:6221-            "they ran: add `Skill evals: ran, <score>`, or `Skill evals: skipped, <why>`, to its "
    119:6234-            + "   Give each a disposition: tick it with `→ seed: <id>` after adding that seed "
    241:11832-    arg("--nits", action="store_true", help="nits are added or retired"),
    297:11888-            f"⚠  preflight: {', '.join(given)} only word ship's question; add --question.",

### Call 14

Command:
    sed -n 6125,6135p scripts/sdlc.py && sed -n 6240,6300p scripts/sdlc.py | grep -n "git\|add" 
Exit: 0
Output:
        """Stamp a change shipped and stage what it owns, for /sdlc:ship to commit: every tracked path
        its checkout has uncommitted, every path under its folder and each `STATE_FILES` path, untracked
        ones included, and each untracked path `add` names, but never one `leave` names. Any other
        untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246).
        The register is never edited here: close retires the seeds and bugs the change names and files
        what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
        says what close will do. Runs after ship's WAIT; every refusal comes before the first write,
        and a rerun is harmless. Never commits. After a yes to `Fix …, then commit`, `fixed` names the
        findings the yes approved fixing and `through` the highest id the question was asked over: it
        refuses unless each of them reads `fixed` and the rerun review raised nothing new, so a
        surprise asks again. A factory run's ledger lands with no line open: `confirmed` names the
    38:    top = _git(path, "rev-parse", "--show-toplevel")
    40:    staged = (_git(tree, "diff", "--cached", "--name-only", "-z") or "").split("\0")
    46:            "whatever it meant would be staged. Name it as `git status --porcelain` does, from "
    58:            f"then `git restore {edited}` and re-run. Not stamping.",

### Call 15

Command:
    sed -n 1,80p tests/train_driver.py; grep -n "twice in a row" plugins/factory/scripts/landing.py tests/*.py | head; grep -n "run=True" tests/test_train.py | head -5; grep -n "land_message(" plugins/factory/scripts/*.py
Exit: 0
Output:
        resolve=None,
        review=None,
        arbitrate=None,
        mend=None,
        reask=None,
        checks=None,
        strict: bool = False,
        limit: int = 80,
        until=None,
    ) -> list[dict]:
        """Run the train as the land skill did, step by step, in process. With `begin`, first begin
    plugins/factory/scripts/landing.py:3895:                    f"the first change is at fault twice in a row ({last[0]['change']}, then "
    plugins/factory/scripts/landing.py:4689:                "reason": f"train named {nxt} for {name} twice in a row with nothing changed: "
    tests/test_train.py:3349:    """147 R4: the same step named for the same change twice in a row, with the train's state
    2794:    code = factory.landing.cmd_train(root, run=True)
    plugins/factory/scripts/factory.py:12559:# A notes.md item a landing (or ship) gave its disposition, as `land_message()` reads it back.
    plugins/factory/scripts/landing.py:2131:def land_message(
    plugins/factory/scripts/landing.py:2422:    commit with `land_message()`; `filed_nits`, the `[nit]` entries the person's yes filed
    plugins/factory/scripts/landing.py:2611:    """The landing's one commit of what `sdlc.py ship` staged, with `land_message()`: None, or
    plugins/factory/scripts/landing.py:2615:    message = land_message(root, folder, by, refs, nits, unreviewed, persons, proposed)

### Call 16

Command:
    sed -n 2760,2830p tests/test_train.py && sed -n 3340,3400p tests/test_train.py && sed -n 4670,4700p plugins/factory/scripts/landing.py
Exit: 0
Output:
            nxt, name = reading.get("next"), reading.get("change")
            if nxt == "done":
                return end()
            path = train_path(main)
            key = (nxt, name, path.read_bytes() if path and path.is_file() else None)
            if key == last:
                return end({
                    "next": nxt, "change": name, "cause": reading.get("cause"), "record": True,
                    "reason": f"train named {nxt} for {name} twice in a row with nothing changed: "
                              "the step didn't take",
                    "way_on": f"run train to see where it stands, then {RERUN} by hand",
                })  # fmt: skip
            last = key
            if reused := reading.get("reused"):
                print(f"train: build reused from {reused['from']} on {reused['change']}",
                      file=sys.stderr, flush=True)  # fmt: skip
            print(f"train: {nxt} {name or ''}".rstrip(), file=sys.stderr, flush=True)
            groups, stopped = _run_plan(main, reading)
            if stopped is not None:
                return end(stopped)

### Call 17

Command:
    grep -n "def _gate_config" -A 15 tests/factory_helpers.py; grep -n "as_the_person" tests/conftest.py; grep -n "def cmd_patch_verdicts" -A 12 plugins/factory/scripts/factory.py | head -20; grep -n "snapshot" plugins/factory/scripts/factory.py | grep -i patch | head
Exit: 0
Output:
    310-
    311-
    206:def as_the_person(monkeypatch) -> None:
    9616:def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    9617-    """Print the patch round's next step (`patch_verdicts()`); with `record`, write its end on
    9618-    `done` or `stop` (`_record_patch_end()`), never under autopilot (R23)."""
    9619-    folder, refusal = find_change(root, ident)
    9620-    if refusal:
    9621-        return emit({"refusals": [refusal]}, 1)
    9622-    if record and autopilot_running(root):
    9623-        return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
    9624-    cfg, _ = load_config(root)
    9625-    out = patch_verdicts(root, folder, cfg)
    9626-    if record and out["next"] in ("done", "stop") and not out["recorded"] and out["round"]:
    9627-        if why := _record_patch_end(root, folder, out):
    9628-            return emit({**out, "refusals": [why]}, 1)
    4210:    "stop": "build/patch-{k}.stop.md", "snapshot": "build/patch-{k}.snapshot",
    9429:        ".done.md or .stop.md, .snapshot; reviews/patch-<k>/ when reviewed",
    9590:    round's snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()`, a build round's shape) and
    9601:        writes = [(patch_path(folder, k, "snapshot"), snap), (patch_path(folder, k, "done"), done)]

### Call 18

Command:
    sed -n 200,215p tests/conftest.py; grep -n "^def cmd_gate" -A 3 plugins/factory/scripts/factory.py; grep -n "def fake_claude" tests/train_driver.py
Exit: 0
Output:
        needs it sets it itself."""
        monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)


    @pytest.fixture
    def as_the_person(monkeypatch) -> None:
        """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
        `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
        running the suite would see the person's write refused. Named, never autouse: a test of that
        refusal sets the variable itself and still sees it."""
        monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)


    def _factory_scripts() -> list[ModuleType]:
        """Every copy of `factory.py` the test modules loaded by path: those with a
    8318:def cmd_gate(
    8319-    root: Path, ident: str, land: bool = False, build: bool = False, patch: bool = False
    8320-) -> int:
    8321-    """Run the base branch's `[commands] check` in the change's worktree on its newest build, and
    276:def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):

### Call 19

Command:
    grep -n "^def _verdict\|^REGISTER\|^def _landed_impact" tests/test_land.py; grep -n "def patch_verdicts" -A 30 plugins/factory/scripts/factory.py | grep -n "review\|due" | head
Exit: 0
Output:
    1536:def _landed_impact(tree: Path) -> str:
    2006:REGISTER = """# Ideas
    2298:def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    6031:def _verdict_alone(monkeypatch) -> None:
    3:9501-    no report; `mend` once (`patch_mended()`) for a report whose evidence fails, or a reviewer's
    5:9503-    stands; `fix` after a red attempt, at most `PATCH_FIXES` times; `review` while a due review
    6:9504-    (`patch_review_due()`) lacks a reviewer at the run's full depth; `done` once the report reads,
    7:9505-    the gate's newest attempt is a vouched PASS on this build and every due reviewer passed; else
    9:9507-    unvouched record, a reply still unread after its mend, a third red gate, or a review that asked
    13:9511-                 "problems": [], "missing": [], "mend": [], "review": None,

### Call 20

Command:
    uv run --group dev pytest -q tests/test_land.py -k "patch_round_done_before_the_first_landing or patched_landing_whose_commit_failed" 2>&1 | tail -40
Exit: 0
Output:
    self = PosixPath('<tmp>/pytest-of-<user>/pytest-2809/test_a_patched_landing_whose_c0/host/.claude/worktrees/001-patched/.sdlc/work/001-patched/build/patch-1.amended')
    mode = 'r', buffering = -1, encoding = 'utf-8', errors = None, newline = None

        def open(self, mode='r', buffering=-1, encoding=None,
                 errors=None, newline=None):
            """
            Open the file pointed to by this path and return a file object, as
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2809/test_a_patched_landing_whose_c0/host/.claude/worktrees/001-patched/.sdlc/work/001-patc

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_patch_round_done_before_the_first_landing_goes_into_its_commit
    FAILED tests/test_land.py::test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun
    2 failed, 280 deselected in 4.40s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_land.py -k "patch_round_done_before_the_first_landing" 2>&1 | grep -E "^E |assert" | head -10
Exit: 0
Output:
            assert (code, out["state"]) == (0, "committed"), out
            assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
            assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
            assert _git(tree, "show", "HEAD:patched.txt") == "said more", "the round's edit"
    >       assert _git(tree, "show", f"HEAD:{rel}") == "patched.txt", "the record, committed"
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-2810/test_a_patch_round_done_before0/host/.claude/worktrees/001-patched', 'show', 'HE

### Call 22

Command:
    uv run --group dev pytest -q tests/test_land.py -k "patch_round_done_before_the_first_landing or patched_landing_whose_commit_failed" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 75
Output:
    480-patched-change-lands-in-one-step: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 23

Command:
    uv run --group dev pytest -q tests/test_land.py -k "patch_round_done_before_the_first_landing or patched_landing_whose_commit_failed" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    2 passed, 280 deselected in 4.23s

### Call 24

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_train.py tests/test_patch_round.py -k "patch or put_back or fix" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................                                                [100%]
    25 passed in 47.00s

### Call 25

Command:
    sed -n 1265,1280p tests/test_train.py; grep -n "fake_claude" tests/test_train.py | head -2
Exit: 0
Output:
    def _closes(root: Path) -> dict[str, str]:
        """Each landed change's own commit, by name, from its `Close` on the first-parent line."""
        log = _git(root, "log", "--first-parent", "--format=%H %s", "main").splitlines()
        return {
            line.split(" ", 1)[1][len("Close ") :]: _git(root, "rev-parse", f"{line.split()[0]}^")
            for line in log
            if line.split(" ", 1)[1].startswith("Close ")
        }


    @needs_uv
    def test_a_green_train_of_three_gates_once(tmp_path, capsys, monkeypatch) -> None:
        """R5: a train of three with no red gate, no fix and no move runs the base branch's check
        once, at the tip, in change 3's worktree, before any reviewer reads any change.

        R17: each landed change's commit holds `runs/land-train.md` with its place, what it stacked
    33:from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    2823:    fake_claude(tmp_path, monkeypatch)

### Call 26

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    1 passed, 289 deselected in 8.28s

### Call 27

Command:
    mkdir -p /tmp/480-aside && cp plugins/factory/scripts/landing.py /tmp/480-aside/landing.py && git show HEAD:plugins/factory/scripts/landing.py > plugins/factory/scripts/landing.py && git diff --stat plugins/factory/scripts/landing.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 28

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_land.py -k "test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping or patch_round_done_before_the_first_landing or patched_landing_whose_commit_failed" 2>&1 | grep -E "^E  .*(twice|AssertionError|CalledProcess|FileNotFound)|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: {'landed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, 'register_moves': 0, ...}
    E       assert 'twice in a row' not in '{"landed": ...d by hand"}}'
    E         'twice in a row' is contained here:
    E           or 002-bb twice in a row with nothing changed: the step didn't take", "way_on": "run train to see where it stands, then rerun /sdlc-factory:land by hand"}}
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-2819/test_a_patch_round_done_before0/host/.claude/worktrees/001-patched', 'show', 'HE
    ___ test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun ____
        def test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun(
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2819/test_a_patched_landing_whose_c0/host/.claude/worktrees/001-patched/.sdlc/work/001-patc
    FAILED tests/test_land.py::test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun
    3 failed, 569 deselected in 6.30s

### Call 29

Command:
    cp /tmp/480-aside/landing.py plugins/factory/scripts/landing.py && git diff --stat plugins/factory/scripts/landing.py && grep -c "_patch_plan" plugins/factory/scripts/landing.py
Exit: 0
Output:
     plugins/factory/scripts/landing.py | 125 +++++++++++++++++++++++++++++--------
     1 file changed, 98 insertions(+), 27 deletions(-)
    4

### Call 30

Command:
    grep -n "Patched\|amended\|patch round" plugins/factory/README.md | head -20
Exit: 0
Output:
    142:  landing holds for close to file in the register) or `fix it` (your words, which a patch round
    197:  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
    225:  a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
    226:  never clear until a patch round opened since names them (an `unbuilt` signal). The same holds
    228:  (`runs/land-fix-carried`), and a patch round that stopped. A train that ejects or stops a
    230:  folder; a done patch round on it is amended into that commit (`Patched (patch-<k>): …`) when
    233:  its reading stops, naming it, and `train --stop` carries it for a patch round. A
    247:  landing review kept, a carried fix, a stopped patch round), acceptance checks not already
    723:### The patch round
    729:in the loop), a kept landing line no patch round has named since, a carried fix no done patch round
    734:On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    746:steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    1070:                                patch round's direction, and the landing's unbuilt signal
    1071:                                names it until a done patch round does; read only while the
    1073:  build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
    1082:  build/patch-<k>.amended       the paths a landing amended into a put-back change's commit
    1187:[patch]                                    # a patch round's review, read from the base branch
    1373:answer, kept change, carried fix or stopped patch round the build doesn't follow yet), held as
    1374:`an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the
    1375:person's patch round builds it`, since autopilot never runs a patch round; an open finding (`- FINDING:`), which no person has seen, held as `a

### Call 31

Command:
    sed -n 224,236p plugins/factory/README.md && sed -n 723,750p plugins/factory/README.md && sed -n 1078,1086p plugins/factory/README.md
Exit: 0
Output:
    then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    only when it touches a `[review] sensitive` path or passes `[patch] review_lines`, and
    `patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    stop the round, and the next one offers them as kept. No approver runs either: `decision.md`,
    `spec.md`, the stage and every archived decision stay as they were, and autopilot never opens or
    steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    its paths in the landing's `unreviewed` signal. The landing then commits the patch with the rest
    of the change, or, for a change a train put back, amends it into the landing commit.

    <!-- patch steps -->
      build/patch-<k>.gate.md       its gate's attempts, in a build round's shape; .fixes, one line
                                    for each time its red gate went back to the builder
      build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
                                    round's hashes; or build/patch-<k>.stop.md, STOP and WHY:
      build/patch-<k>.amended       the paths a landing amended into a put-back change's commit
      reviews/patch-<k>/<role>.md   each reviewer's reply, when the round's review was due
      runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                    parked or rerun, the NEXT: step in a few words, a longer
                                    sentence saying why, each

### Call 32

Command:
    sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/480-patched-change-lands-in-one-step/checks.md)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 33

Command:
    test "$(grep -c 'before its first landing' plugins/factory/README.md)" -eq 1 && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "done before its first landing goes into that landing's own commit, with its \`Patched (patch-<k>): …\` paragraph"
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "done before its first landing goes into that landing's own commit, with its \`Patched (patch-<k>): …\` paragraph"
Exit: 0
Output:
    (Bash completed with no output)

### Call 35

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 36

Command:
    uv run --group dev pytest tests/test_land.py -k "patch" -q
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 277 deselected in 4.84s

### Call 37

Command:
    uv run --group dev pytest tests/test_train.py -k "patch or put_back" -q
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 286 deselected in 11.56s

### Call 38

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_patch_round.py tests/test_modules.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 15%]
    ........................................................................ [ 30%]
    ........................................................................ [ 45%]
    ........................................................................ [ 60%]
    ........................................................................ [ 75%]
    ........................................................................ [ 90%]
    .............................................                            [100%]
    477 passed in 45.77s

### Call 39

Command:
    echo "SDLC_CPUS=${SDLC_CPUS:-unset}"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 40

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_land.py tests/test_train.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 62%]
    ........................................s............................... [ 75%]
    ........................................................................ [ 88%]
    ....................................................................     [100%]
    571 passed, 1 skipped in 642.38s (0:10:42)

### Call 41

Command:
    rm -r /tmp/480-aside && git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/480-patched-change-lands-in-one-step/
    1f7e2f56 File 2026-12-20-4

