# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cff4227f-57a5-445d-a651-2c6d8c01c94b
Task: build

### Call 1

Command:
    ls .sdlc/work/400-landing-keeps-fix-and-retries-refusal && cat .sdlc/work/400-landing-keeps-fix-and-retries-refusal/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Storing the fix's patch in the train state and applying it at the next landing.** The state is deleted when the train ends, and the patch can fail on a newer base. The builder working from the person's words is what the person approved,
    - **Keeping the fix's documents and replaying only the code.** Between landings, `checks.md` would describe code that isn't there. The `commit` step's `accept`, before any stack, would fail, which is the bug itself.
    - **A new signal kind `carried`.** It would spread into autopilot's risk weights and the every-kind test with no difference in risk from `fixed`.
    - **A re-check written for each kind of refusal.** Many refusals can't be re-checked without running the step: `sdlc.py ship`'s own refusal, a commit hook, a failed rebase, `--continue`'s checks on a resolution. A set of read-only copies wo
    - **Retrying every refusal on every rerun.** The person would lose the one way to leave the change out: a rerun that reads `eject`.
    - **Asking at the rerun ("retry or leave out?").** That adds a question, and the intent asks for none.
    - **Putting the base branch's tip or the git dir's hooks in the print.** That would catch causes outside the worktree, but every move of the base would make every refusal retry. It is left as a question for the person.

    ## Verification

    - `./check.sh`: ruff, format, pytest, `claude plugin validate --strict`, all green.
    - `uv run --group dev pytest tests/test_train.py tests/test_land.py tests/test_autopilot.py -q -n auto --dist worksteal`: every test R1–R12 names passes. `test_train_run_stops_at_a_refusal` is gone, replaced by R8's tests.
    - `grep -n "spec.md" plugins/factory/scripts/landing.py` shows no `FIX_DOCS` entry for it.
    - `checks.md`'s two sections pass through `factory.py accept` (R13, R14).
    - **The person's:** one real landing, with the paid builder, of a change answered `yes, with a change`, then ejected (`leave one out` at a kept review, or a red tip). Then rerun `/sdlc-factory:land <NNN>` and see the `Carried fix:` line and

    ?? .sdlc/work/400-landing-keeps-fix-and-retries-refusal/
    2cf123da File 2026-12-16-12, 2026-12-16-13; Update 2026-12-15-9; Triage #391
    c2c57a6f Close 399-delete-round-check-stub
    e067f447 Delete the round-check.sh stand-in

### Call 2

Command:
    wc -l plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_train.py tests/test_land.py tests/test_autopilot.py && ls .sdlc/work/400-landing-keeps-fix-and-retries-refusal/runs && git status --short --ignored .sdlc/work/400-landing-keeps-fix-and-retries-refusal && echo $SDLC_CPUS && grep -n "FIX_DOCS\|def _put_back\|def _train_eject\|def _train_stop\|def _train_fail\|def _train_cleared\|def _train_reading\|def _stored_fixes\|def _fix_of\|def read_fix_words\|def land_signals\|def land_shown\|def land_question\|def _run_plan\|def _status_entries\|def _amend_record\|def _record_ejection\|replayed\|def cmd_land_fix\|def cmd_land_check\|already_made\|def _git_run" plugins/factory/scripts/landing.py
Exit: 0
Output:
    3589:                failed=None, conflict=None, replayed=None)  # fmt: skip
    3596:def _train_stop(main: Path, state: dict) -> int:
    3798:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    3849:    if nxt == "resolve" and reading.get("replayed"):
    4072:# the change's pre-train commit by a gate's ejection, and replayed on its next stack while each
    4075:# The third line of `runs/land-resolved` when its round's resolution was replayed, for the
    4077:REPLAYED = "replayed"
    4126:    written: True when it was replayed (289 R6)."""
    4178:    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
    4263:            mine["replayed"] = _replay(root, folder, mine)
    4287:    # The replayed commit's own paths and the index as the resolution left it, each read once,
    4289:    replayed, staged = _replayed(root), _staged(root)
    4290:    if replayed is None or staged is None:
    4299:    # or a deletion staged of a file the replayed commit keeps, is the resolution's, so it must be
    4301:    # replayed commit doesn't own is the fence's, below.
    4305:        if xy == "D " and replayed.get(p, "D") != "D"
    4350:    allowed = {*replayed, *files, *moved, *records}
    4396:    replayed = [REPLAYED] if named is not None and named[1].get("replayed") else []
    4398:        "\n".join([f"land-{n}", ", ".join([*resolved, *carried]), *replayed]) + "\n",
    4410:        named[1].pop("replayed", None)

### Call 3

Command:
    sed -n 2170,2360p plugins/factory/scripts/landing.py
Exit: 0
Output:
            ):
                return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
            factory._git(root, "add", "--", rel, *also)
            if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
                return "the landing's record couldn't be added to the commit"
        return None


    def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:
        """A stop at the landing's close: recorded, the plain line (what failed and what to do, for the
        board) over the raw `why`, then amended in with the round it stopped on, as `_amend_record()`
        takes the rest, so the person's `/sdlc:ship` finds the worktree clean and `sdlc.py base` can
        rebase it. Nothing has landed yet, so the commit is still the branch's own; an amend that
        can't be made leaves the record uncommitted, as before."""
        factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
        _amend_record(root, folder)
        return factory.emit({"refusals": [why]}, 1)


    def _train_followed(root: Path, state: dict, tip: str) -> None:

### Call 4

Command:
    sed -n 2560,3240p plugins/factory/scripts/landing.py
Exit: 0
Output:
    FIX_DOCS = ("checks.md", "spec.md", "plan.md", "intent.md")


    def cmd_land_fix(root: Path, ident: str, ask: str | None, commit: bool) -> int:
        """A fix the person asked for at landing, after the change's commit. `ask`: the id (`R3`) of
        the person's ticked `(person, fix)` line in `decisions.md`, never their words; on a shipped
        change whose landing round under way no reviewer has answered, take that round `land-<n>`,
        or, when it passed or none is open, open round `land-<n+1>`, and copy the line's words to
        `build/land-<round>.ask.md`, for the builder (`agent --task
        land-fix`) and then every reviewer at the run's depth. `commit`: amend what the builder
        changed (`fixed`) into the change's commit through `_amend_record()`, so the new `HEAD` is
        gated again before its review: each of the change's own `FIX_DOCS` it changed or added, never
        a run record beside them (350), every tracked path outside the folder, and each untracked one
        `--ask` didn't list in `build/land-<round>.untracked` (`_untracked_outside()`, written once,
        vouched first, read only while the records ledger vouches for it, 298 R3), its message then
        saying the fix (`_say_fixed()`, 311 R8). An untracked path
        it listed, or any with no vouched list, is a stray, not the builder's: refused, named, nothing
        amended (252). With nothing changed, it goes on only when the
    ...
    </persisted-output>

### Call 5

Command:
    grep -n '"fault\|fault_cause\|\["fault"\]\|retried' plugins/factory/scripts/*.py | head -40; sed -n 3530,3640p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the loop: train --run
    #
    # `train --run` takes the steps `train` names, each through the command the land skill ran, until
    # `done` or the first stop that is the person's (147). The loop is this script, never an agent:
    # it commits nothing itself, and each step is a subprocess of this script, so the step is the
    # command the tests pin, several agents run at once without sharing stdout, and the next reading
    # alone decides. It holds `TRAIN_RUN_LOCK` for its whole life, on an open descriptor, so the OS
    # frees it however the loop ends; its children are told by `TRAIN_RUN_ENV`, as `sdlc.py`'s
    # `LOCK_HELD_ENV` tells a handed-off close. `--cancel` writes `TRAIN_CANCEL`, read between steps.


    TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"


    TRAIN_CANCEL = "sdlc-factory-train.cancel"


    TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"

### Call 6

Command:
    grep -n '_train_fail(\|_train_cleared(\|replayed\b' plugins/factory/scripts/landing.py | head -40; sed -n 3798,3870p plugins/factory/scripts/landing.py
Exit: 0
Output:
        verdict = reading.get("verdict") or {}
        roles = verdict.get("missing") if nxt == "review" else verdict.get("mend")
        fill = {"change": name, "by": reading.get("by"), "onto": reading.get("onto"),
                "ask": reading.get("ask")}  # fmt: skip
        groups = []
        for template in templates:
            cwd = main if template[0] == "train" or "--close" in template else Path(reading["worktree"])
            each = roles or [] if "{role}" in template else [None]
            groups.append([
                ([part.format(**fill, role=role) for part in template], cwd) for role in each
            ])  # fmt: skip
        return groups, None


    def _clearance_now(main: Path, reading: dict) -> dict:
        """`checks_clearance()` for the change a reading names, from the train's state and its
        `checks.md` as they are now; not clear when no live train names it."""
        state, name = factory.read_train(main), reading.get("change")
        if state is None or name not in train_live(state) or not reading.get("worktree"):
            return {"clear": False, "why": f"no train under way names {name}"}

### Call 7

Command:
    sed -n 110,160p plugins/factory/scripts/landing.py; sed -n 2120,2145p plugins/factory/scripts/landing.py; sed -n 4240,4270p plugins/factory/scripts/landing.py; sed -n 4385,4430p plugins/factory/scripts/landing.py
Exit: 0
Output:
            named[1].pop("replayed", None)
        if done.returncode:
            factory._git(root, "rebase", "--abort")
            if named is not None:
                named[1]["stacking"] = None
                write_train(root, named[0])
            why = "a second conflict: the rebase was aborted, ship it by hand"
            plain = (
                f"its rebase conflicted a second time and was undone: /sdlc:ship {num} by hand brings "
                f"it up to date with {base}"
            )
            return _land_refused(root, folder, {}, why, plain)
        if named is not None and named[1].get("stacking"):
            _stacked_now(root, folder, named[0], named[1])
        elif named is not None:
            write_train(root, named[0])
        _train_cleared(root, folder)
        head = factory._git(root, "rev-parse", "--short", "HEAD")
        return factory.emit({"change": folder.name, "resolved": resolved, "carried": carried,
                     "state": "resolved", "dropped": dropped, "head": head})  # fmt: skip

### Call 8

Command:
    sed -n 270,310p plugins/factory/scripts/landing.py; sed -n 740,800p plugins/factory/scripts/landing.py
Exit: 0
Output:
                lines.append(f"  Skills' cases ({ceiling}): {scope}")
                lines += _cases_shown(c["cases"])
            if c.get("probe"):
                lines.append(f"  Host's probe: {c['probe']}")
            disposed = [
                f"{u['text']} → {u['shown']}" if "shown" in u
                else f"{u['text']} → seed: {u['seed']}" if "seed" in u
                else f"{u['text']} → dropped: {u['dropped']}"
                for u in c["undone"]
            ]  # fmt: skip
            lines += listed("Undone notes", disposed)
            lines += listed("Assumed decisions to confirm", [_assumed_shown(d) for d in c["assumed"]])
            lines += listed("Settled by the approver",
                            [f"{d['id']}: {d['text']} ({d['reason']})"
                             for d in c.get("settled") or []])  # fmt: skip
            lines += listed("How to recover", c["recover"])
            lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
            if kept := c.get("kept"):
                lines += listed(f"Kept by the landing review (land-{kept['round']})", kept["lines"])
                lines.append(f"  Offered as the fix: {kept['offer']}")

### Call 9

Command:
    sed -n 1040,1460p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """Delete each entry `ids` names, by id alone, from the checkout's register, its heading up to
        the next heading outside a fence, every other line left byte for byte. The ids it deleted, in
        the register's order."""
        register = root / factory.INBOX
        if not register.is_file():
            return []
        kept, gone, dropping, fenced = [], [], False, False
        for line in register.read_text(encoding="utf-8").splitlines(keepends=True):
            if factory.FENCE_RE.match(line):
                fenced = not fenced
            elif not fenced and factory.ENTRY_END_RE.match(line):
                m = factory.ENTRY_RE.match(line)
                dropping = bool(m and m.group(1) in ids)
                if dropping:
                    gone.append(m.group(1))
            if not dropping:
                kept.append(line)
        if gone:
            register.write_text("".join(kept), encoding="utf-8", newline="\n")
        return gone

### Call 10

Command:
    grep -n "^def _vouch\|^def vouched\|^def _rebasing\|^RECORD_GLOBS\|^def land_ask\b\|^def land_ask(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    839:def _rebasing(root: Path) -> bool:
    4478:RECORD_GLOBS = (
    4507:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    4536:def vouched(root: Path, folder: Path, path: Path) -> bool:
    4547:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    9815:def land_ask(folder: Path, n: int) -> str | None:

### Call 11

Command:
    sed -n 4470,4560p plugins/factory/scripts/factory.py; sed -n 835,850p plugins/factory/scripts/factory.py
Exit: 0
Output:
        except (OSError, UnicodeDecodeError, ValueError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                return path.read_text(encoding="utf-8").strip().removeprefix("refs/heads/")
        return ""


    def _rebasing(root: Path) -> bool:
        """Whether a rebase is under way in `root`, stopped at a conflict: git keeps its state in
        `rebase-merge/` (or `rebase-apply/`) until it ends. Never `REBASE_HEAD`, which outlives it."""
        for name in ("rebase-merge", "rebase-apply"):
            where = _git(root, "rev-parse", "--git-path", name)
            path = Path(where) if where else None
            if path is not None and not path.is_absolute():
                path = root / path
            if path is not None and path.is_dir():
                return True
        return False

### Call 12

Command:
    grep -n "def land_batch" -A90 plugins/factory/scripts/autopilot.py | grep -n "" | sed -n 1,130p
Exit: 0
Output:
    72:1341-    base = factory._base(main)
    73:1342-    if not base:
    74:1343-        return False
    75:1344-    upstream = factory._git(main, "for-each-ref", "--format=%(upstream)", f"refs/heads/{base}")
    76:1345-    rec = factory.closes(main, base)[0].get(name)
    77:1346-    if not upstream or not rec:
    78:1347-        return False
    79:1348-    close = factory._git(main, "log", "--first-parent", "--format=%H %s", base) or ""
    80:1349-    sha = next((ln.split()[0] for ln in close.splitlines()
    81:1350-                if ln.split(" ", 1)[-1] == f"{factory.CLOSE_PREFIX}{name}"), None)  # fmt: skip
    82:1351-    if not sha:
    83:1352-        return False
    84:1353-    # Its exit alone answers, read through the factory's one git runner (385 R2).
    85:1354-    code, _ = factory._git_call(main, ["merge-base", "--is-ancestor", sha, upstream], "text")
    86:1355-    return code == 0
    87:1356-
    88:1357-
    89:1358-# ---------------------------------------------------------------- the loop (R13–R17, R27)
    90:1359-
    91:1360-

### Call 13

Command:
    grep -n "^def \|^    def \|^@pytest" tests/test_train.py | head -150
Exit: 0
Output:
    2030:def test_a_register_only_move_is_told_from_any_other(tmp_path, monkeypatch) -> None:
    2057:def test_a_register_only_move_lands_with_no_new_gate(tmp_path, capsys) -> None:
    2104:def test_a_change_carrying_the_register_re_stacks_on_a_register_move(tmp_path, capsys) -> None:
    2126:def _ran(capsys, fn, *args) -> str:
    2135:def _waits(tree: Path) -> tuple[str, str | None]:
    2141:def test_a_waiting_change_records_what_it_waits_on(tmp_path, capsys) -> None:
    2170:def test_a_resolution_leaves_the_worktree_clean(tmp_path, capsys) -> None:
    2191:def test_a_failed_resolution_leaves_no_marker(tmp_path, capsys) -> None:
    2215:@pytest.mark.portable
    2216:def test_the_train_driver_takes_every_step_a_reading_names() -> None:
    2250:def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    2258:def _committed_step(root: Path, name: str) -> dict:
    2267:@pytest.mark.parametrize(
    2270:def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None:
    2308:@pytest.mark.real_processes
    2309:def test_train_run_records_each_step(tmp_path, capsys, monkeypatch) -> None:
    2343:@pytest.mark.portable
    2344:def test_the_loop_runs_only_its_named_commands() -> None:
    2372:def _stubbed_loop(
    2384:    def group(main: Path, members: list) -> list[dict]:

### Call 14

Command:
    grep -n "^def \|^    def \|^@pytest" tests/test_train.py | sed -n 150,400p; grep -n "def test_train_run_stops_at_a_refusal" -B3 -A40 tests/test_train.py
Exit: 0
Output:
    2638-def test_a_train_names_a_readiness_refusal_as_its_cause(tmp_path, capsys) -> None:
    2639-    """212: a change the landing can no longer take when the train reads it (its decision gone,
    2640-    so `_land_readiness()` refuses it) is named for ejection with cause `refusal`, which the loop
    2641-    leaves to the person, never `review` or `gate`, which it doesn't."""
    2642-    root = _repo(tmp_path, "true")
    2643-    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    2644-    _begin(root, capsys, "person")
    2645-    (_folder(tree) / "decision.md").unlink()
    2646-    code, reading = _run(capsys, factory.landing.cmd_train, root)
    2647-    assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
    2648-    assert reading["cause"] == "refusal" and "isn't ready" in reading["reason"], reading
    2649-    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B"), "nothing committed"
    2650-
    2651-
    2652-@needs_uv
    2653-def test_train_run_stops_at_a_refused_push(tmp_path, capsys, monkeypatch) -> None:
    2654-    """147 R4: a close whose push is refused has landed the change, and stops the loop with
    2655-    close's own words."""
    2656-    root = _repo(tmp_path)
    2657-    (root / ".sdlc" / "config.toml").write_text('[git]\npush = ["close"]\n', encoding="utf-8")

### Call 15

Command:
    sed -n 340,530p tests/test_train.py
Exit: 0
Output:
        root = _repo(tmp_path, check)
        slugs = ("aa", "bb", "cc")[:n]
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
        return root, trees


    def _first_parent(root: Path) -> list[str]:
        return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()


    def _state_file(root: Path) -> Path:
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) / factory.landing.TRAIN_STATE


    # ---------------------------------------------------------- stacking and closing (R1, R9, R11, R19)


    @needs_uv
    def test_a_train_stacks_each_change_on_the_one_before(tmp_path, capsys) -> None:

### Call 16

Command:
    sed -n 2840,3075p tests/test_train.py; sed -n 4688,4760p tests/test_train.py
Exit: 0
Output:
        """A repo whose `HEAD` is a landing commit ending in `line`, and change `001-alone`'s folder."""
        tmp_path.mkdir(parents=True)
        root = _plain_repo(tmp_path)
        folder = root / ".sdlc" / "work" / "001-alone"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text("---\nid: 001\nstage: shipped\n---\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"Alone\n\nIt does.\n\nRefs #1\n{line}")
        return root, folder


    def _train_of(root: Path, folder: Path, by: str, relanded: bool) -> None:
        state = {"by": by, "order": [folder.name], "base": "main",
                 "changes": {folder.name: {"worktree": str(root), "relanded": relanded}}}  # fmt: skip
        factory.landing.write_train(root, state)


    def test_only_the_persons_train_records_a_relanded_landing_as_theirs(tmp_path) -> None:
        """311 D2: `_relanded_by_person()` rewrites `by=` alone, and only for a change already
        committed when a train the person began took it: never under an `auto` or `autopilot` train,

### Call 17

Command:
    sed -n 1,36p tests/test_train.py; grep -rn "def drive_train" tests/ 
Exit: 0
Output:
    import re
    import shutil
    import signal
    import subprocess
    import sys
    import threading
    import time
    from datetime import UTC, datetime
    from pathlib import Path

    import in_process
    import pytest
    from factory_helpers import _recorded, git_calls, said_calls
    from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    from uv_run import uv_script

    ROOT = Path(__file__).resolve().parents[1]


    tests/train_driver.py:64:def drive_train(

### Call 18

Command:
    sed -n 1,260p tests/train_driver.py
Exit: 0
Output:
                cmd = None

    argv = sys.argv[1:]
    agent = argv[argv.index("--agent") + 1].split(":")[-1]
    cwd = Path.cwd()
    plan = json.loads(Path(os.environ["TRAIN_AGENTS"]).read_text(encoding="utf-8"))
    start = time.time()
    entry = plan.get(f"{cwd.name}:{agent}") or plan.get(agent) or {}
    markers = [n for n in ("SDLC_FACTORY_AUTOPILOT_RUN", "SDLC_FACTORY_TRAIN_RUN") if n in os.environ]
    log = Path(os.environ["TRAIN_AGENTS_LOG"])
    lines = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
    calls = [json.loads(x) for x in lines]
    again = entry.get("once") and any(c["agent"] == agent and c["change"] == cwd.name for c in calls)
    if again:
        entry = {"reply": entry.get("then_reply")}
    for path, text in (entry.get("write") or {}).items():
        (cwd / path).parent.mkdir(parents=True, exist_ok=True)
        (cwd / path).write_text(text, encoding="utf-8")
    if entry.get("block"):
        flag = Path(entry["block"])

### Call 19

Command:
    tail -30 tests/test_train.py; grep -n "def test_a_fix_to_the_changes_own_documents_is_a_fix" -A60 tests/test_land.py
Exit: 0
Output:
    6120-    monkeypatch.setenv("PATH", os.pathsep.join([own, str(Path("/usr/bin"))]))
    6121-    monkeypatch.setenv("VIRTUAL_ENV", env_dir)
    6122-    seen: list[tuple[list[str], object]] = []
    6123-
    6124-    def run(argv, **kwargs):
    6125-        seen.append((argv, kwargs.get("env")))
    6126-        return subprocess.CompletedProcess(argv, 0, b"" if "encoding" not in kwargs else "x\n", "")
    6127-
    6128-    monkeypatch.setattr(factory.subprocess, "run", run)
    6129-    plain = factory.git_env()
    6130-    assert own not in plain["PATH"].split(os.pathsep) and "VIRTUAL_ENV" not in plain
    6131-    factory._git(tmp_path, "status")
    6132-    with factory.git_memo():
    6133-        factory._git(tmp_path, "rev-parse", "HEAD")
    6134-        factory._git(tmp_path, "rev-parse", "HEAD")
    6135-    assert [argv[3:] for argv, _ in seen] == [["status"], ["rev-parse", "HEAD"]], "kept once"
    6136-    assert all(env == plain for _, env in seen), seen
    6137-    seen.clear()
    6138-    editor = {"GIT_EDITOR": "true"}
    6139-    factory.landing._git_run(tmp_path, ["rebase", "--continue"], env=editor)

### Call 20

Command:
    sed -n 6060,6079p tests/test_land.py; grep -n "^def _ready\|^def _asked\|^FIX_WORDS\|^def _repo" -A25 tests/test_land.py | head -100
Exit: 0
Output:
    4729-    if line not in head:
    4730-        path.write_text(head + line, encoding="utf-8", newline="\n")
    4731-    return ident
    4732-
    4733-
    4734-def _builder_edits(tree: Path, captured: dict):
    4735-    """A stand-in for `claude -p`: the builder's session edits README.md and replies."""
    4736-
    4737-    def fake(argv: list[str], cwd: Path):
    4738-        captured["argv"] = argv
    4739-        (tree / "README.md").write_text("fixed's one\nTWO\nthree\n", encoding="utf-8")
    4740-        reply = "Kept TWO.\n\n## Evidence\n$ true\nexit: 0\n"
    4741-        return 0, [reply], None, None, said_calls(reply)
    4742-
    4743-    return fake
    4744-
    4745-
    4746-@needs_uv
    4747-def test_an_agent_refused_on_its_closes_leaves_nothing_recorded(
    4748-    tmp_path, capsys, monkeypatch

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''@pytest.mark.parametrize("doc, new", [("intent.md", False), ("plan.md", True)])
    def test_a_fix_to_the_changes_own_documents_is_a_fix(tmp_path, capsys, doc, new) -> None:
        """350: a fix whose whole edit is one of the change's own documents (its `intent.md`, tracked,
        or a `plan.md` it adds) is amended into the change's commit and said there; one that changed
        only the landing's run records (`runs/`, `build/`, `decisions.md`) still changed nothing."""'''
    new='''@pytest.mark.parametrize(
        "doc, new", [("intent.md", False), ("plan.md", True), ("spec.md", True)]
    )
    def test_a_fix_to_the_changes_own_documents_is_a_fix(tmp_path, capsys, doc, new) -> None:
        """350: a fix whose whole edit is one of the change's own documents (its `intent.md`, tracked,
        or a `plan.md` it adds) is amended into the change's commit and said there; one that changed
        only the landing's run records (`runs/`, `build/`, `decisions.md`) still changed nothing.
        400 R12: nor does an edit to `spec.md` alone, which no builder may make (`session_edits()`)."""'''
    assert old in s
    s=s.replace(old,new)
    old2='''    path.write_text((path.read_text(encoding="utf-8") if not new else "# plan\\n") + "\\nFixed.\\n",
                        encoding="utf-8", newline="\\n")  # fmt: skip
        code, out = _run(capsys, L.cmd_land_fix, tree, "001", None, True)
    '''
    new2=old2+'''    if doc == "spec.md":
            assert code == 1 and "changed nothing but" in out["refusals"][0], out
            assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
            return
    '''
    assert old2 in s
    s=s.replace(old2,new2)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    cat >> tests/test_train.py <<'EOF'


    # ------------------------------------------------- a fix kept through a put-back (400 R1–R5)

    # The section a landing fix adds to the change's `checks.md`, proving the code file it adds.
    FIX_CHECK = "# Checks\n\n## The fix's file is there\n\nWhy.\n\n```sh\ntest -f fixed.txt\n```\n"


    def _fixing(tree: Path) -> None:
        """The builder's edit for the stored fix: a code file and a `checks.md` section for it."""
        (tree / "fixed.txt").write_text("fixed\n", encoding="utf-8", newline="\n")
        (_folder(tree) / "checks.md").write_text(FIX_CHECK, encoding="utf-8", newline="\n")


    def _fix_made_then_ejected(tmp_path: Path, capsys) -> tuple[Path, Path]:
        """One change, aa, landed by the person with a stored fix `R1` that `_fixing()` makes, whose
        landing review then keeps a change, so the train ejects it. Returns the host and its tree."""
        root = _repo(tmp_path, check="true")
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        (_folder(tree) / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, fix): add the fixed file\n", encoding="utf-8"
        )
        (_folder(tree) / "runs").mkdir()
        (_folder(tree) / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1"], by="person",
                         fix=["1=R1"])  # fmt: skip
        assert code == 0, out
        review, arbitrate = _keeping(tree.name)
        readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate, fix=_fixing)
        assert [e["change"] for e in readings[-1]["ejected"]] == [tree.name], readings[-1]
        assert ("fix", tree.name) in [(r.get("next"), r.get("change")) for r in readings]
        return root, tree


    @needs_uv
    def test_a_put_back_takes_a_landing_fixs_documents_with_its_code(tmp_path, capsys) -> None:
        """400 R1: after a `land-fix --commit` that added a code file and a `checks.md` section, the
        ejection takes both: `checks.md` is as the pre-train commit had it (none), the code file is
        gone, the landing's run records still came back, and the worktree is clean."""
        root, tree = _fix_made_then_ejected(tmp_path, capsys)
        folder = _folder(tree)
        assert not (tree / "fixed.txt").exists(), "the fix's code went with the reset"
        assert not (folder / "checks.md").exists(), "and its checks.md section with it"
        assert (folder / "build" / "land-1.ask.md").is_file(), "the run records came back"
        assert _git(tree, "status", "--porcelain") == ""
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_takes_a_landing_fixs_documents_with_its_code "tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix" 2>&1 | tail -30
Exit: 0
Output:
            _asked(folder, "a later word", "R2", "direction")
            code, out = _run(capsys, L.cmd_land_fix, tree, "001", None, True)
            assert code == 1 and "changed nothing but" in out["refusals"][0], out
            assert all(len(line) < 160 for line in out["refusals"]), out["refusals"]
            assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
            path = folder / doc
            assert path.is_file() != new
            path.write_text((path.read_text(encoding="utf-8") if not new else "# plan\n") + "\nFixed.\n",
                            encoding="utf-8", newline="\n")  # fmt: skip
            code, out = _run(capsys, L.cmd_land_fix, tree, "001", None, True)
            if doc == "spec.md":
    >           assert code == 1 and "changed nothing but" in out["refusals"][0], out
    E           AssertionError: {'change': '001-docs', 'round': 1, 'fixed': ['.sdlc/work/001-docs/spec.md'], 'already_made': False, ...}
    E           assert (0 == 1)

    tests/test_land.py:6107: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_put_back_takes_a_landing_fixs_documents_with_its_code
    FAILED tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix[spec.md-True]
    2 failed, 2 passed in 7.29s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_takes_a_landing_fixs_documents_with_its_code 2>&1 | grep -E "Error|assert" | head -20
Exit: 0
Output:
            assert not (tree / "fixed.txt").exists(), "the fix's code went with the reset"
    >       assert not (folder / "checks.md").exists(), "and its checks.md section with it"
    E       AssertionError: and its checks.md section with it
    E       assert not True
    tests/test_train.py:4839: AssertionError

### Call 24

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''# The change's own documents a fix at landing may edit, in its folder: an edit to one is the fix,
    # as any edit outside the folder is; the landing's run records beside them never are (350).
    FIX_DOCS = ("checks.md", "spec.md", "plan.md", "intent.md")'''
    new='''# The change's own documents a fix at landing may edit, in its folder: an edit to one is the fix,
    # as any edit outside the folder is; the landing's run records beside them never are (350). Never
    # `spec.md`, which no builder edits (`session_edits()`, 400 R12).
    FIX_DOCS = ("checks.md", "plan.md", "intent.md")'''
    assert old in s; s=s.replace(old,new)
    old='''def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
        """A change's branch back at its pre-train commit, `git reset --keep`, its records from the
        train's attempt (the gate files, its landing round, its steps) checked out into its folder
        for the caller to record over and amend in: the undo, and why it couldn't."""'''
    new='''def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
        """A change's branch back at its pre-train commit, `git reset --keep`, its records from the
        train's attempt (the gate files, its landing round, its steps) checked out into its folder
        for the caller to record over and amend in: the undo, and why it couldn't. Its own documents
        (`FIX_DOCS`) go back to the pre-train commit's, or away where it has none, so a landing fix's
        edit to them goes with the fix's code (400 R1): between the two commits nothing else writes
        them."""'''
    assert old in s; s=s.replace(old,new)
    old='''    factory._git(tree, "checkout", "-q", kept, "--", folder.relative_to(tree).as_posix())
        marker = folder / "runs" / "land-resolved"'''
    new='''    rel = folder.relative_to(tree).as_posix()
        factory._git(tree, "checkout", "-q", kept, "--", rel)
        for doc in FIX_DOCS:
            path = f"{rel}/{doc}"
            if factory._git(tree, "cat-file", "-e", f"{mine['pre']}:{path}") is not None:
                factory._git(tree, "checkout", "-q", mine["pre"], "--", path)
            elif (folder / doc).exists():
                factory._git(tree, "rm", "-q", "-f", "--", path)
        marker = folder / "runs" / "land-resolved"'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_takes_a_landing_fixs_documents_with_its_code "tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix" 2>&1 | tail -3
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 37.43s

### Call 25

Command:
    cat >> tests/test_train.py <<'EOF'


    def _fix_begun(tmp_path: Path, capsys) -> tuple[Path, Path]:
        """One change, aa, its person's ticked fix `R1` and its builder's session, in a train the
        person began with that fix stored. Returns the host and its tree."""
        root = _repo(tmp_path, check="true")
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        (_folder(tree) / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, fix): add the fixed file\n", encoding="utf-8"
        )
        (_folder(tree) / "runs").mkdir()
        (_folder(tree) / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1"], by="person",
                         fix=["1=R1"])  # fmt: skip
        assert code == 0, out
        return root, tree


    @needs_uv
    @pytest.mark.parametrize("made", [True, False], ids=["made", "unreached"])
    @pytest.mark.parametrize("how", ["eject", "stop"])
    def test_a_put_back_carries_its_fix(tmp_path, capsys, how, made) -> None:
        """400 R2: a put-back of a change whose train stores a fix, made or not yet reached, writes
        `runs/land-fix-carried` naming the fix's id, vouched by the ledger, amended into the change's
        commit with the rest of its records."""
        root, tree = _fix_begun(tmp_path, capsys)
        folder = _folder(tree)
        stop_at = "gate" if made else "stack"
        drive_train(factory, root, capsys, fix=_fixing, until=lambda r: r.get("next") == stop_at)
        if how == "eject":
            factory.landing._train_fail(tree, folder, "a refusal for the test")
            code, out = _run(capsys, factory.landing.cmd_train, root, eject="001")
        else:
            code, out = _run(capsys, factory.landing.cmd_train, root, stop=True)
        assert code == 0, out
        carried = folder / factory.landing.LAND_FIX_CARRIED
        assert carried.read_text(encoding="utf-8") == "R1\n"
        assert factory.vouched(tree, folder, carried), "the ledger vouches for it"
        rel = carried.relative_to(tree).as_posix()
        assert _git(tree, "show", f"HEAD:{rel}") == "R1", "amended in with the records"
        assert _git(tree, "status", "--porcelain") == ""
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_carries_its_fix 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[eject-made] - Att...
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[eject-unreached]
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[stop-made] - Attr...
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[stop-unreached]
    4 failed in 10.05s

### Call 26

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''def _record_ejection(folder: Path, cause: str, train: str | None) -> str | None:'''
    new='''# The fix a put-back took off the change's branch, by the id of the person's ticked `(person,
    # fix)` line (`R<n>`), in its folder: the next landing shows it and makes it again (400 R2–R5).
    LAND_FIX_CARRIED = "runs/land-fix-carried"


    def _carry_fix(tree: Path, folder: Path, fix: dict | None) -> str | None:
        """`LAND_FIX_CARRIED` written in change `folder` for the train's stored `fix`, as a put-back
        takes it off the branch (400 R2), its ledger line first (`factory._vouch()`): the caller
        amends it in with the rest of the records. A file it can't vouch for is never written, and
        comes back as a problem for the caller's output, never a refusal; None once written, or with
        no fix."""
        if not fix or not fix.get("ask"):
            return None
        path = folder / LAND_FIX_CARRIED
        text = f"{fix['ask']}\\n"
        try:
            factory._vouch(tree, folder, path, text)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\\n")
        except OSError as e:
            return f"couldn't carry the fix {fix['ask']} in {LAND_FIX_CARRIED}: {e.strerror or e}"
        return None


    def carried_fix(root: Path, folder: Path) -> dict | None:
        """The fix change `folder` carries from an earlier landing (400 R3): `{"ask": "R<n>", "words":
        …}`, its words from the person's ticked line in `decisions.md` (`read_fix_words()`), never from
        the file. None with no file, one the records ledger doesn't vouch for, or one naming no ticked
        `(person, fix)` line."""
        path = folder / LAND_FIX_CARRIED
        if not path.is_file() or not factory.vouched(root, folder, path):
            return None
        ask = path.read_text(encoding="utf-8").strip()
        words = read_fix_words(folder, ask) if ask else None
        return {"ask": ask, "words": words} if words is not None else None


    def _record_ejection(folder: Path, cause: str, train: str | None) -> str | None:'''
    assert old in s; s=s.replace(old,new,1)
    old='''    undo, why = _put_back(tree, folder, mine)
        if why:
            return factory.emit(
                {**out, "state": "refused", "refusals": [f"couldn't put {name} back: {why}"]}, 1
            )
        if mine.get("pre"):'''
    new='''    undo, why = _put_back(tree, folder, mine)
        if why:
            return factory.emit(
                {**out, "state": "refused", "refusals": [f"couldn't put {name} back: {why}"]}, 1
            )
        if problem := _carry_fix(tree, folder, _fix_of(state, name)):
            out["problems"].append(problem)
        if mine.get("pre"):'''
    assert old in s; s=s.replace(old,new,1)
    old='''        undo, why = _put_back(tree, folder, mine)
            if why:
                problems.append(f"couldn't put {name} back: {why}")
                continue
            if mine.get("pre"):'''
    new='''        undo, why = _put_back(tree, folder, mine)
            if why:
                problems.append(f"couldn't put {name} back: {why}")
                continue
            if problem := _carry_fix(tree, folder, _fix_of(state, name)):
                problems.append(f"{name}: {problem}")
            if mine.get("pre"):'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_carries_its_fix 2>&1 | tail -15
Exit: 0
Output:
            drive_train(factory, root, capsys, fix=_fixing, until=lambda r: r.get("next") == stop_at)
            if how == "eject":
                factory.landing._train_fail(tree, folder, "a refusal for the test")
                code, out = _run(capsys, factory.landing.cmd_train, root, eject="001")
            else:
                code, out = _run(capsys, factory.landing.cmd_train, root, stop=True)
    >       assert code == 0, out
    E       AssertionError: {'refusals': ['no train is under way: run train --begin first']}
    E       assert 1 == 0

    tests/test_train.py:4876: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[eject-unreached]
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[stop-unreached]
    2 failed, 2 passed in 9.42s

### Call 27

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('''    stop_at = "gate" if made else "stack"
    ''','''    stop_at = "gate" if made else "fix"
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_carries_its_fix 2>&1 | tail -3
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 6.15s

### Call 28

Command:
    grep -n 'clear"\] is True\|\["clear"\]$\|out\["clear"\]' tests/test_land.py | head; grep -n "def test_land_check_is_clear\|def test_.*clear" tests/test_land.py | head
Exit: 0
Output:
    499:    assert batch["clear"] is True, batch
    2472:        assert "acceptance checks to run" not in said and batch["clear"] is True, batch
    2579:    assert "acceptance checks to run: 1" in " | ".join(entry["signals"]) and not batch["clear"]
    3613:    assert _run(capsys, factory.landing.cmd_land_check, root, [])[1]["clear"] is True
    5630:    assert batch["clear"] is True, "the same batch, its base not red"
    5952:    assert code == 0 and out["clear"] is True, "nothing else signals"
    5959:    assert out["clear"] is False and not out["excluded"], out
    6494:    assert out["clear"] is False
    6553:    assert out["clear"] is False and f"Host's probe: {said}" in out["shown"]
    1134:def test_a_person_step_keeps_the_batch_from_clearing(tmp_path, capsys) -> None:
    1421:def test_a_changed_impact_never_clears_a_batch(tmp_path, capsys) -> None:
    5483:def test_land_check_shows_how_each_reason_was_cleared(tmp_path, capsys) -> None:

### Call 29

Command:
    sed -n 485,505p tests/test_land.py; sed -n 5935,5965p tests/test_land.py
Exit: 0
Output:
    def test_land_check_signals_or_excludes_a_kept_change(tmp_path, capsys, monkeypatch) -> None:
        """311 R3: a change whose landing review kept changes, no fix tried, is a `kept` signal, so
        the batch is never clear; one kept again after a fix is excluded, for a ship by hand."""
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert code == 0 and out["clear"] is True, "nothing else signals"
        _land_round(folder, 1, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",))
        code, out = _run(capsys, L.cmd_land_check, root, [])
        entry = out["batch"][0]
        said = ("the landing review kept 1 change(s) in land-1: answer yes, with a change to send "
                "them to its builder")  # fmt: skip
        assert entry["signals"] == [said] and entry["signal_kinds"] == ["kept"], entry
        assert out["clear"] is False and not out["excluded"], out
        _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"] == [], out
        assert out["excluded"][0]["excluded"] == [
            "the landing review kept 1 change(s) in land-2 after a fix asked for those of land-1: "
            "ship it by hand"

### Call 30

Command:
    sed -n 5905,5935p tests/test_land.py
Exit: 0
Output:
        assert out["next"] == "stop" and out["problems"] == [
            "the landing review kept 1 change(s) again after a fix: ship it by hand with /sdlc:ship 007"
        ], out


    def _checked_alone(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
        """A ready change `001-kept` in a bare folder, which `land-check` reads with nothing else to
        signal: its preflight empty, its parts none, its conflicts none, its impact minor."""
        L, root = factory.landing, tmp_path / "host"
        folder = root / ".sdlc" / "work" / "001-kept"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            "---\nid: 001\nstage: test\n---\n\n# 001 — Kept\n\n## Problem\n\nIt.\n\n## Outcome\n\n"
            "- Done.\n",
            encoding="utf-8",
        )
        (folder / "decision.md").write_text(
            "DECISION: READY\n\nIt does.\n\n- IMPACT: minor — a test\n", encoding="utf-8"
        )
        ready = [{"change": folder.name, "worktree": str(root), "decision": "READY", "overlaps": []}]

### Call 31

Command:
    sed -n 5965,5990p tests/test_land.py && python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    anchor='def test_land_check_signals_or_excludes_a_kept_change('
    add='''# The words of the person's fix a change carries from an earlier landing (400 R3).
    CARRIED_WORDS = "add the fixed file"


    def _carrying(folder: Path, monkeypatch, vouch: bool = True, ticked: bool = True) -> None:
        """Change `folder` carries fix `R1` (`runs/land-fix-carried`), the ledger vouching for it
        as `vouch` says, its ticked `(person, fix)` line in `decisions.md`, or unticked."""
        L = factory.landing
        path = folder / L.LAND_FIX_CARRIED
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("R1\\n", encoding="utf-8", newline="\\n")
        box = "x" if ticked else " "
        (folder / "decisions.md").write_text(
            f"# Decisions\\n\\n- [{box}] R1 (person, fix): {CARRIED_WORDS}\\n", encoding="utf-8"
        )
        real = factory.vouched
        monkeypatch.setattr(
            factory, "vouched", lambda root, f, p: vouch if p == path else real(root, f, p)
        )


    def test_land_check_shows_a_carried_fix_and_is_never_clear(tmp_path, capsys, monkeypatch) -> None:
        """400 R3: a change carrying a fix from an earlier landing gets `carried` on its entry, a
        `fixed` signal naming the id, a `Carried fix:` line in `shown` and the question's clause, so
        the batch is never clear."""
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        _carrying(folder, monkeypatch)
        code, out = _run(capsys, L.cmd_land_check, root, [])
        entry = out["batch"][0]
        assert entry["carried"] == {"ask": "R1", "words": CARRIED_WORDS}, entry
        said = "a fix asked at an earlier landing is carried, to be made again: R1"
        assert said in entry["signals"], entry
        assert entry["signal_kinds"][entry["signals"].index(said)] == "fixed", entry
        assert f"  Carried fix: R1: {CARRIED_WORDS}" in out["shown"].splitlines(), out["shown"]
        assert "its carried fixes made again as shown" in out["question"], out["question"]
        assert out["clear"] is False


    @pytest.mark.parametrize("vouch, ticked", [(False, True), (True, False)],
                             ids=["unvouched", "unticked"])  # fmt: skip
    def test_a_carried_fix_it_cant_vouch_for_is_none(tmp_path, capsys, monkeypatch, vouch, ticked):
        """400 R3: a carried file the ledger doesn't vouch for, or one naming no ticked `(person,
        fix)` line, is no carry: no `carried`, no signal, and the batch clear."""
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        _carrying(folder, monkeypatch, vouch=vouch, ticked=ticked)
        if not ticked:
            # An unticked line is an open decision, a signal of its own: read the carry alone.
            assert L.carried_fix(root, folder) is None
            return
        code, out = _run(capsys, L.cmd_land_check, root, [])
        entry = out["batch"][0]
        assert entry["carried"] is None and entry["signals"] == [], entry
        assert "Carried fix" not in out["shown"] and out["clear"] is True, out


    @pytest.mark.portable
    def test_the_question_names_a_carried_fix_only_with_one() -> None:
        """400 R3: the question's clause for a carried fix is there only when some change in the
        batch carries one."""
        base = {"checks": [], "cases": {}, "undone": [], "assumed": [], "recover": []}
        plain = [{**base, "change": "001-a"}, {**base, "change": "002-b", "carried": None}]
        carrying = [plain[0], {**plain[1], "carried": {"ask": "R1", "words": "w"}}]
        clause = "its carried fixes made again as shown"
        assert clause not in factory.landing.land_question(plain, "main")
        assert clause in factory.landing.land_question(carrying, "main")


    '''
    assert anchor in s
    s=s.replace(anchor, add+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "carried" 2>&1 | tail -8
Exit: 0
Output:
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"][0]["kept"] == L.kept_at_landing(folder), out["batch"][0]
        assert (
            "  Kept by the landing review (land-1):\n"
            f"  - behaviour: {KEPT_ONE}\n"
            f"  - behaviour: {KEPT_TWO}\n"
            f"  Offered as the fix: behaviour: {KEPT_ONE}; behaviour: {KEPT_TWO}"
        ) in out["shown"], out["shown"]
        plain = L.land_shown([{**out["batch"][0], "change": "002-plain", "kept": None}])
        assert "Kept by" not in plain and "Offered as the fix" not in plain, plain


    E        +      where <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/400-landing-keeps-fix-and-retries-refusal/plugins/factory/scripts/landing.py'> = factory.landing

    tests/test_land.py:6012: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_land_check_shows_a_carried_fix_and_is_never_clear
    FAILED tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none[unvouched]
    FAILED tests/test_land.py::test_the_question_names_a_carried_fix_only_with_one
    3 failed, 14 passed, 249 deselected in 4.75s

### Call 32

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    if list(folder.glob("build/land-*.ask.md")):
            add("fixed", LANDING_FIXED)
    ''','''    if list(folder.glob("build/land-*.ask.md")):
            add("fixed", LANDING_FIXED)
        # A fix an earlier landing's put-back took off the branch, made again by this train (400 R3).
        if carried := carried_fix(worktree, folder):
            add("fixed", f"{CARRIED_SAID}: {carried['ask']}")
    ''')
    rep('''# The person's words for a fix asked at landing:''','''# The signal for a fix a change carries from an earlier landing, its id after it (400 R3).
    CARRIED_SAID = "a fix asked at an earlier landing is carried, to be made again"


    # The person's words for a fix asked at landing:''')
    rep('''        if kept := c.get("kept"):
                lines += listed(f"Kept by the landing review''','''        if carried := c.get("carried"):
                lines.append(f"  Carried fix: {carried['ask']}: {carried['words']}")
            if kept := c.get("kept"):
                lines += listed(f"Kept by the landing review''')
    rep('''    if any(c.get("nits") for c in batch):
            parts.append("its agents' nits filed as shown")
    ''','''    if any(c.get("nits") for c in batch):
            parts.append("its agents' nits filed as shown")
        if any(c.get("carried") for c in batch):
            parts.append("its carried fixes made again as shown")
    ''')
    rep('''            "kept": kept_at_landing(folder),
                "build": bool(base) and build_due(worktree, base),''','''            "kept": kept_at_landing(folder), "carried": carried_fix(worktree, folder),
                "build": bool(base) and build_due(worktree, base),''')
    # docstrings
    rep('''    review kept, with the offer of them as the fix (`kept_at_landing()`, 311 R4), and for an
        escalation how each of its reasons was cleared."""''','''    review kept, with the offer of them as the fix (`kept_at_landing()`, 311 R4), the fix it
        carries from an earlier landing (`Carried fix:`, 400 R3), and for an escalation how each of its
        reasons was cleared."""''')
    rep('''    dispositions and confirmations, for the agents' nits to file, and for `How to recover:`, each
        only when some change in the batch has one,''','''    dispositions and confirmations, for the agents' nits to file, for a fix carried from an
        earlier landing (400 R3), and for `How to recover:`, each only when some change in the batch
        has one,''')
    rep('''    what its last landing review kept and the offer of it as the fix (`kept`, 311 R4), whether''','''    what its last landing review kept and the offer of it as the fix (`kept`, 311 R4), the fix it
        carries from an earlier landing (`carried`, `carried_fix()`, 400 R3), whether''')
    rep('''    (`kept_at_landing()`, 311 R3). The exclusions''','''    (`kept_at_landing()`, 311 R3), and a fix it carries from an earlier landing (`carried_fix()`,
        400 R3). The exclusions''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "carried or kept or shown or question" 2>&1 | tail -4
Exit: 0
Output:
    ...................................                                      [100%]
    35 passed, 231 deselected in 6.78s

### Call 33

Command:
    sed -n 612,660p tests/test_train.py
Exit: 0
Output:
        )
        assert code == 1 and "--by person" in out["refusals"][0], out
        assert not _state_file(root).exists()


    @needs_uv
    @pytest.mark.parametrize(
        "impacts, said",
        [
            (["003=minor"], "isn't in the batch"),
            (["001=huge"], "isn't one of major, minor, patch, none"),
            (["001"], "isn't one of major, minor, patch, none"),
            (["001=major", "1=patch"], "two impacts"),
        ],
    )
    def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
        tmp_path, capsys, impacts, said
    ) -> None:
        """275 R3: a change not in the batch, a value not among the four, or one change named with two
        values: refused before any state is written."""

### Call 34

Command:
    cat >> tests/test_train.py <<'EOF'


    def _carries(tree: Path, ask: str = "R1") -> None:
        """Change `tree`'s folder carries fix `ask` from an earlier landing, vouched, as a put-back
        writes it, beside the person's ticked lines `R1` and `R2`."""
        folder = _folder(tree)
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, fix): add the fixed file\n"
            "- [x] R2 (person, fix): add it louder\n",
            encoding="utf-8",
        )
        factory.landing._carry_fix(tree, folder, {"ask": ask})


    @needs_uv
    def test_train_begin_stores_a_carried_fix_and_a_given_fix_replaces_it(tmp_path, capsys) -> None:
        """400 R4: `--begin --by person` stores a picked change's carried fix as its fix, not yet
        asked; a `--fix` naming that change replaces it with the person's new line."""
        root, trees = _three(tmp_path, n=2)
        one = trees[0].name
        _carries(trees[0])
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person")
        assert code == 0 and out["fixes"] == [{"change": one, "ask": "R1"}], out
        changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
        assert changes[one]["fix"] == {"ask": "R1", "round": None, "done": False}
        assert "fix" not in changes[trees[1].name]
        assert _run(capsys, factory.landing.cmd_train, root, stop=True)[0] == 0
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person",
                         fix=["1=R2"])  # fmt: skip
        assert code == 0 and out["fixes"] == [{"change": one, "ask": "R2"}], out
        changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
        assert changes[one]["fix"]["ask"] == "R2", "the person's newest words take its place"


    @needs_uv
    @pytest.mark.parametrize("by", ["auto", "autopilot"])
    def test_train_begin_refuses_a_carried_fix_not_by_person(tmp_path, capsys, monkeypatch, by):
        """400 R4: a carried fix is made only after the person's yes: `--begin --by auto` or
        `autopilot` over a change carrying one is refused, naming the change and the id, and no
        state is written."""
        root, trees = _three(tmp_path, n=2)
        _carries(trees[0])
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1", "2"], by=by)
        assert code == 1 and len(out["refusals"]) == 1, out
        assert trees[0].name in out["refusals"][0] and "R1" in out["refusals"][0], out
        assert not _state_file(root).exists()


    @needs_uv
    def test_an_ejected_fix_is_made_again_at_the_next_landing(tmp_path, capsys, monkeypatch) -> None:
        """400 R5: a fix made at landing, then lost to the train ejecting its change, is made again
        at the next landing the person begins with no `--fix`: the builder is asked it again, and the
        change closes with the fix's code and its `checks.md` section together, the carried file
        gone from its commit."""
        root, tree = _fix_made_then_ejected(tmp_path, capsys)
        folder = _folder(tree)
        assert (folder / factory.landing.LAND_FIX_CARRIED).is_file()
        rel = folder.relative_to(tree).as_posix()
        calls = fake_claude(
            tmp_path,
            monkeypatch,
            {f"{tree.name}:builder": {"write": {"fixed.txt": "fixed\n", f"{rel}/checks.md": FIX_CHECK}}},
        )
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1"], by="person")
        assert code == 0 and out["fixes"] == [{"change": tree.name, "ask": "R1"}], out
        code, out, err = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), (out, err)
        assert out["landed"] == [tree.name] and not out["ejected"], out
        assert [c["change"] for c in calls() if c["agent"] == "builder"] == [tree.name], "asked again"
        close = _closes(root)[tree.name]
        assert _git(root, "show", f"{close}^:fixed.txt") == "fixed"
        assert "test -f fixed.txt" in _git(root, "show", f"{close}^:{rel}/checks.md")
        landed = _git(root, "ls-tree", "-r", "--name-only", f"{close}^").splitlines()
        assert f"{rel}/{factory.landing.LAND_FIX_CARRIED}" not in landed, "the carry is done with"
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "carried_fix or ejected_fix_is_made" 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_train_begin_stores_a_carried_fix_and_a_given_fix_replaces_it
    FAILED tests/test_train.py::test_train_begin_refuses_a_carried_fix_not_by_person[auto]
    FAILED tests/test_train.py::test_train_begin_refuses_a_carried_fix_not_by_person[autopilot]
    FAILED tests/test_train.py::test_an_ejected_fix_is_made_again_at_the_next_landing
    4 failed, 275 deselected in 4.96s
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 35

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    if fixes and by != "person":
            return {}, ("train --begin --fix needs --by person: a fix is asked for in the person's "
                        "yes")  # fmt: skip
        stored: dict[str, dict] = {}''','''    if fixes and by != "person":
            return {}, ("train --begin --fix needs --by person: a fix is asked for in the person's "
                        "yes")  # fmt: skip
        # A fix an earlier landing's put-back carried (400 R4): made only after the person's yes.
        carried = {}
        for r in picked:
            tree = Path(r["worktree"])
            if got := carried_fix(tree, tree / factory.work_rel(tree) / r["change"]):
                carried[r["change"]] = got["ask"]
        if carried and by != "person":
            name, ask = next(iter(carried.items()))
            return {}, (f"{name} carries the fix {ask} from an earlier landing: only the person's yes "
                        "makes it, so land it --by person")  # fmt: skip
        stored: dict[str, dict] = {}''')
    rep('''        stored[at["change"]] = {"ask": ask, "round": None, "done": False}
        return stored, None''','''        stored[at["change"]] = {"ask": ask, "round": None, "done": False}
        for name, ask in carried.items():
            # The person's new line for the change takes the carried one's place.
            stored.setdefault(name, {"ask": ask, "round": None, "done": False})
        return stored, None''')
    rep('''    in that change's `decisions.md`. Each is made once, as soon as its change is stacked, before
        the gate, by `train`'s `fix` step. Or why not."""''','''    in that change's `decisions.md`. And each picked change's carried fix (`carried_fix()`, 400
        R4), unless a `--fix` names that change, refused off `--by person`. Each is made once, as
        soon as its change is stacked, before the gate, by `train`'s `fix` step. Or why not."""''')
    rep('''        if not fixed:
                if refusals := _not_already_made(root, folder, n):
                    return factory.emit({**out, "refusals": refusals}, 1)
            elif why := _amend_record(root, folder, also=fixed) or _say_fixed(
                root, folder, n, factory.land_ask(folder, n) or ""
            ):
                return factory.emit({**out, "refusals": [why]}, 1)''','''        # A carried fix is done with once made, its removal in the fix's own amend, or, already
            # made, in the landing's next record amend (400 R5).
            carried = folder / LAND_FIX_CARRIED
            if not fixed:
                if refusals := _not_already_made(root, folder, n):
                    return factory.emit({**out, "refusals": refusals}, 1)
                carried.unlink(missing_ok=True)
            else:
                carried.unlink(missing_ok=True)
                if why := _amend_record(root, folder, also=fixed) or _say_fixed(
                    root, folder, n, factory.land_ask(folder, n) or ""
                ):
                    return factory.emit({**out, "refusals": [why]}, 1)''')
    rep('''    amends nothing (`already_made`): the ask file stays, so the fix is still a signal (181)."""''','''    amends nothing (`already_made`): the ask file stays, so the fix is still a signal (181).
        Either way it removes `LAND_FIX_CARRIED`, a carried fix being made (400 R5)."""''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "carried_fix or ejected_fix_is_made" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: ({'landed': [], 'live': ['001-aa'], 'moves': 0, 'register_moves': 0, ...}, "train: fix 001-aa
    E         train: gate 001-aa
    E         tra...ads (first, or the only answer it gives): 001-aa's acceptance checks run again on it as stacked, behind your prompt
    E         ")
    E       assert (1, None) == (0, True)
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    1 failed, 3 passed, 275 deselected in 6.79s
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 36

Command:
    grep -n "CHECKS: HARMLESS\|:approver\"" tests/test_train.py | head; sed -n 3756,3792p tests/test_train.py
Exit: 0
Output:
        judged = _sha(path)[:16]
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        [asked_] = [c for c in calls() if c["agent"] == "approver"]
        assert asked_["change"] == trees[1].name, asked_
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
    def test_a_train_fix_that_removes_a_check_reaches_the_gate(tmp_path, capsys, monkeypatch) -> None:
        """350: the person's stored fix removes a section from change one's own `checks.md`, and the
        builder edits nothing else: `land-fix --commit` amends it in, said in the commit, and the

### Call 37

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''        {f"{tree.name}:builder": {"write": {"fixed.txt": "fixed\\n", f"{rel}/checks.md": FIX_CHECK}}},
        )'''
    new='''        {
                f"{tree.name}:builder": {"write": {"fixed.txt": "fixed\\n", f"{rel}/checks.md": FIX_CHECK}},
                "approver": {"reply": "CHECKS: HARMLESS\\n\\nThe fix's check only tests a file.\\n"},
            },
        )'''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "ejected_fix_is_made" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-1301/test_an_ejected_fix_is_made_ag0/host', 'show', '02328083f1e35408b5f9346c181da248
    1 failed, 278 deselected in 7.54s

### Call 38

Command:
    grep -n "^def _closes" -A10 tests/test_train.py
Exit: 0
Output:
    778:def _closes(root: Path) -> dict[str, str]:
    779-    """Each landed change's own commit, by name, from its `Close` on the first-parent line."""
    780-    log = _git(root, "log", "--first-parent", "--format=%H %s", "main").splitlines()
    781-    return {
    782-        line.split(" ", 1)[1][len("Close ") :]: _git(root, "rev-parse", f"{line.split()[0]}^")
    783-        for line in log
    784-        if line.split(" ", 1)[1].startswith("Close ")
    785-    }
    786-
    787-
    788-@needs_uv

### Call 39

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    close = _closes(root)[tree.name]
        assert _git(root, "show", f"{close}^:fixed.txt") == "fixed"
        assert "test -f fixed.txt" in _git(root, "show", f"{close}^:{rel}/checks.md")
        landed = _git(root, "ls-tree", "-r", "--name-only", f"{close}^").splitlines()'''
    new='''    own = _closes(root)[tree.name]
        assert _git(root, "show", f"{own}:fixed.txt") == "fixed"
        assert "test -f fixed.txt" in _git(root, "show", f"{own}:{rel}/checks.md")
        landed = _git(root, "ls-tree", "-r", "--name-only", own).splitlines()'''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "ejected_fix_is_made" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    1 passed, 278 deselected in 7.68s

### Call 40

Command:
    grep -n "land_batch" tests/test_autopilot.py | head; grep -n "def test_autopilot_holds_a_probe\|probe flagged" -B5 -A30 tests/test_autopilot.py | head -70
Exit: 0
Output:
    396-    state = {"changes": {n: {"worktree": str(tmp_path)} for n in (passed, plain)}}
    397-    check = [{"name": "It runs", "command": "true"}]
    398-    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: (check, None))
    399-    monkeypatch.setattr(
    400-        factory.landing,
    401-        "_accept_state",
    402-        lambda root, folder, settled=False: "PASS" if folder.name == passed else None,
    403-    )
    404-    batch = [{"change": n, "signal_kinds": [], "signals": []} for n in (passed, plain)]
    405-    outs = {"land-check": {"batch": batch}, "train": {"landed": [passed, plain]},
    406-            "accept": {"verdict": "PASS"}}  # fmt: skip
    407-    calls: list[list[str]] = []
    408-
    409-    def step(main, argv, cwd):
    410-        calls.append(list(argv))
    411-        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}
    412-
    413-    monkeypatch.setattr(ap, "run_step", step)
    414-    got = ap.land_batch(tmp_path, state, [passed, plain])
    415-    assert [c for c in calls if c[0] == "accept"] == [["accept", "009"]], calls

### Call 41

Command:
    sed -n 362,380p tests/test_autopilot.py
Exit: 0
Output:
        assert got["landed"] == [plain]


    def test_autopilot_holds_a_change_the_probe_flags(tmp_path, monkeypatch) -> None:
        """365 R10: a change whose `land-check` signals include the host's probe is held for the
        person, never begun or landed, and `probe` is a known risk weight; the rest lands."""
        probed, plain = "008-probed", "009-plain"
        state = {"changes": {n: {"worktree": str(tmp_path)} for n in (probed, plain)}}
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        said = 'the host\'s probe refuses it: "table empty"'
        batch = [
            {"change": probed, "signal_kinds": ["probe"], "signals": [said]},
            {"change": plain, "signal_kinds": [], "signals": []},
        ]
        outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
        calls: list[list[str]] = []

        def step(main, argv, cwd):
            calls.append(list(argv))

### Call 42

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    anchor='def test_land_batch_skips_a_current_pass('
    add='''def test_autopilot_holds_a_change_carrying_a_fix(tmp_path, monkeypatch) -> None:
        """400 R6: a change whose `land-check` entry carries a fix from an earlier landing is held
        before any `train --begin`, since only the person's yes makes it; the rest lands."""
        carrying, plain = "008-carrying", "009-plain"
        state = {"changes": {n: {"worktree": str(tmp_path)} for n in (carrying, plain)}}
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        said = "a fix asked at an earlier landing is carried, to be made again: R1"
        batch = [
            {"change": carrying, "signal_kinds": ["fixed"], "signals": [said],
             "carried": {"ask": "R1", "words": "add the fixed file"}},
            {"change": plain, "signal_kinds": [], "signals": [], "carried": None},
        ]  # fmt: skip
        outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
        calls: list[list[str]] = []

        def step(main, argv, cwd):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, [carrying, plain])
        why = "a fix asked at an earlier landing is carried: only the person's yes makes it"
        assert got["held"] == {carrying: why}, got["held"]
        begun = next(c for c in calls if c[:2] == ["train", "--begin"])
        assert "008" not in begun and "009" in begun, begun
        assert got["landed"] == [plain]


    '''
    assert anchor in s; s=s.replace(anchor, add+anchor,1); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_holds_a_change_carrying_a_fix 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_autopilot.py::test_autopilot_holds_a_change_carrying_a_fix
    1 failed in 0.36s

### Call 43

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''        if any(k == "cases" for k, _ in pairs):'''
    new='''        if entry.get("carried"):
                # Autopilot passes no `--fix`: landing it unattended would ship it without the fix the
                # person asked for at an earlier landing (400 R6).
                held[entry["change"]] = ("a fix asked at an earlier landing is carried: only the "
                                         "person's yes makes it")  # fmt: skip
            elif any(k == "cases" for k, _ in pairs):'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    `land-check` (a change it excludes, or one with skills' cases in scope, a person's step or
        a signal from the host's probe, 365 R10, held),'''
    new='''    `land-check` (a change it excludes, or one with skills' cases in scope, a person's step,
        a signal from the host's probe, 365 R10, or a fix carried from an earlier landing, 400 R6,
        held),'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "land_batch or holds" 2>&1 | tail -2
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 108 deselected in 4.31s

### Call 44

Command:
    sed -n 833,900p tests/test_train.py; sed -n 2250,2266p tests/test_train.py; sed -n 1584,1618p tests/test_train.py
Exit: 0
Output:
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
        assert (code, out["state"]) == (0, "committed"), out
        assert _failed(root, tree.name) is None
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert reading["next"] != "eject" and not reading["ejected"], reading

### Call 45

Command:
    sed -n 1236,1255p tests/test_train.py; sed -n 1392,1432p tests/test_train.py; sed -n 1527,1584p tests/test_train.py; grep -n "^import hashlib\|^import" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
        assert before["failed"], "the refusal is kept"
        backup.unlink()
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert _train_entry(root, tree.name) == before
        live = factory.landing.train_live(json.loads(path.read_text(encoding="utf-8")))
        assert tree.name not in live, live


    def _refusing_commits(root: Path, refuse: bool) -> None:
    42:import hashlib
    43:import json
    44:import os
    45:import re
    46:import shlex
    47:import shutil
    48:import subprocess
    49:import sys
    50:import tempfile
    51:import time

### Call 46

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    start=s.index('@needs_uv\ndef test_train_run_stops_at_a_refusal(')
    end=s.index('@needs_uv\ndef test_a_train_names_a_readiness_refusal_as_its_cause(')
    new='''@needs_uv
    def test_a_refusal_whose_cause_is_removed_resumes_at_its_step(tmp_path, capsys, monkeypatch):
        """147 R4, 400 R8: a step command that refuses stops the loop with its words; with its cause
        removed by hand, the rerun's reading names the step it refused again (`stack`), not an
        ejection, and the train lands all three with no new question."""
        root, trees = _three(tmp_path, check="true")
        fake_claude(tmp_path, monkeypatch)
        _begin(root, capsys)
        out = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")[-1]
        tree = Path(out["worktree"])
        (tree / "stray.txt").write_text("not the change's\\n", encoding="utf-8")
        code, out, _ = _loop(root, capsys)
        assert code == 1 and out["stopped"]["next"] == "stack", out
        assert out["stopped"]["reason"].startswith("uncommitted outside"), out
        (tree / "stray.txt").unlink()
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("stack", tree.name), reading
        code, out, err = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), (out, err)
        assert out["landed"] == [t.name for t in trees] and not out["ejected"], out


    @needs_uv
    def test_a_refused_commit_whose_stray_is_removed_commits(tmp_path, capsys) -> None:
        """400 R8 (#394): a `commit` refused on an untracked file outside the change's folder
        (`_ship_args()`) reads `eject` while the file is there; removed, the reading names `commit`
        again, and the landing commits."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\\n"})
        _begin(root, capsys, "person")
        (tree / "stray.txt").write_text("not the change's\\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "stray.txt" in out["refusals"][0], out
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        (tree / "stray.txt").unlink()
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert reading["next"] != "eject" and not reading["ejected"], reading


    @needs_uv
    def test_a_refusal_with_nothing_changed_stays_an_eject_naming_it(tmp_path, capsys) -> None:
        """400 R8: a rerun after a refusal with nothing in the worktree changed reads `eject`, cause
        `refusal`, its reason the refusal's words and that nothing changed since."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\\n"})
        _begin(root, capsys, "person")
        (tree / "stray.txt").write_text("not the change's\\n", encoding="utf-8")
        assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 1
        failed = _failed(root, tree.name)
        for _ in range(2):
            code, reading = _run(capsys, factory.landing.cmd_train, root)
            assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
            said = f"{failed}: nothing in its worktree changed since it refused"
            assert reading["reason"] == said, reading


    @needs_uv
    def test_a_refusal_records_its_worktree_print(tmp_path, capsys) -> None:
        """400 R7: a refusal stores its worktree's print beside `failed`, whether a rebase was under
        way, and no retry: the same worktree refused twice prints the same, a rewrite of
        `runs/land-step.md` included, and a stray changes it."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\\n"})
        folder = _folder(tree)
        _begin(root, capsys, "person")
        factory.landing._train_fail(tree, folder, "the first refusal")
        first = _train_entry(root, tree.name)
        assert first["failed_print"] and first["failed_in_rebase"] is False, first
        assert first["retried"] is None, first
        factory._record_land(tree, folder, "stop", ["another line"])
        factory.landing._train_fail(tree, folder, "the second refusal")
        assert _train_entry(root, tree.name)["failed_print"] == first["failed_print"]
        (tree / "stray.txt").write_text("not the change's\\n", encoding="utf-8")
        factory.landing._train_fail(tree, folder, "the third refusal")
        assert _train_entry(root, tree.name)["failed_print"] != first["failed_print"]


    @needs_uv
    @pytest.mark.parametrize("how", ["no-print", "unreadable"])
    def test_a_refusal_with_no_print_stays_an_eject(tmp_path, capsys, monkeypatch, how) -> None:
        """400 R11: a refusal with no `failed_print` (a state written before it was kept), or a print
        git can't read now, reads `eject` as before, its reason the refusal's words alone."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\\n"})
        _begin(root, capsys, "person")
        factory.landing._train_fail(tree, _folder(tree), "an old refusal")
        if how == "no-print":
            path = _state_file(root)
            state = json.loads(path.read_text(encoding="utf-8"))
            state["changes"][tree.name].pop("failed_print")
            path.write_text(json.dumps(state), encoding="utf-8", newline="\\n")
        else:
            monkeypatch.setattr(factory.landing, "_worktree_print", lambda tree, folder: None)
        (tree / "other.txt").write_text("changed since\\n", encoding="utf-8")
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        assert reading["reason"] == "an old refusal", reading


    @needs_uv
    @pytest.mark.parametrize("cause", ["gate", "review"])
    def test_a_gate_or_review_fault_is_never_retried(tmp_path, capsys, cause) -> None:
        """400 R9: only a refusal is retried: a change at fault in a red tip, or one its landing
        review stops, reads the same `eject` after its worktree is edited."""
        if cause == "gate":
            root, trees = _three(tmp_path, check="test ! -f bb.txt")
            _begin(root, capsys)
            review = arbitrate = None
        else:
            root, trees = _three(tmp_path, check="true")
            _begin(root, capsys)
            review, arbitrate = _keeping(trees[1].name)
        readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                               until=lambda r: r.get("next") == "eject")  # fmt: skip
        first = readings[-1]
        assert (first["next"], first["change"], first["cause"]) == ("eject", trees[1].name, cause)
        (trees[1] / "note.txt").write_text("edited by hand\\n", encoding="utf-8")
        code, again = _run(capsys, factory.landing.cmd_train, root)
        keys = ("next", "change", "cause", "reason")
        assert {k: again[k] for k in keys} == {k: first[k] for k in keys}, again


    @needs_uv
    def test_a_retried_resolution_runs_only_resolve_continue(tmp_path, capsys) -> None:
        """400 R10: a fresh stack's conflict goes to the resolver; a refused `resolve --continue`
        whose cause is removed while that rebase is still under way reads `resolve` with `retried`,
        for which the loop runs `resolve --continue` alone, and it goes on."""
        root, trees = _conflicting(tmp_path)
        _begin(root, capsys)
        fresh = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")[-1]
        assert not fresh.get("retried"), fresh
        groups, _ = factory.landing._run_plan(root, fresh)
        assert [g[0][0][0] for g in groups] == ["agent", "resolve"], "a fresh stack resolves afresh"
        tree = trees[1]
        _resolving(tree, ["README.md"])
        backup = tree / "README.md.bak"
        backup.write_text("second's one\\ntwo\\nthree\\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", out
        assert _train_entry(root, tree.name)["failed_in_rebase"] is True
        backup.unlink()
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"], reading["retried"]) == ("resolve", tree.name, True)
        groups, stop = factory.landing._run_plan(root, reading)
        assert stop is None and [[argv for argv, _ in g] for g in groups] == [
            [["resolve", tree.name, "--continue"]]
        ], groups
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert not _train_entry(root, tree.name).get("retried"), "cleared once it finished"


    '''
    s=s[:start]+new+s[end:]
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "refusal or retried" 2>&1 | tail -15
Exit: 0
Output:
            code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
            assert code == 1 and out["state"] == "refused", out
    >       assert _train_entry(root, tree.name)["failed_in_rebase"] is True
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'failed_in_rebase'

    tests/test_train.py:2760: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_refusal_whose_cause_is_removed_resumes_at_its_step
    FAILED tests/test_train.py::test_a_refusal_with_nothing_changed_stays_an_eject_naming_it
    FAILED tests/test_train.py::test_a_refusal_records_its_worktree_print - KeyEr...
    FAILED tests/test_train.py::test_a_refusal_with_no_print_stays_an_eject[no-print]
    FAILED tests/test_train.py::test_a_refusal_with_no_print_stays_an_eject[unreadable]
    FAILED tests/test_train.py::test_a_retried_resolution_runs_only_resolve_continue
    6 failed, 6 passed, 275 deselected in 24.72s

### Call 47

Command:
    sed -n 2075,2128p plugins/factory/scripts/landing.py; grep -n "def _ship_args" -A40 plugins/factory/scripts/landing.py | head -60
Exit: 0
Output:
    2182-        )
    2183-        return [], why, UNSNAPPED
    2184-    if strays := [p for p in found if p not in snap]:
    2185-        why = "untracked outside the change's folder, not in the build's snapshot: " + ", ".join(
    2186-            strays
    2187-        )
    2188-        return [], why, UNSNAPPED
    2189-    # Each path joined to its flag, so a name that starts with `-` is never read as an option.
    2190-    return [f"--add={p}" for p in found], None, None
    2191-
    2192-
    2193-def _git_run(
    2194-    root: Path,
    2195-    args: list[str],
    2196-    *,
    2197-    input: str | None = None,
    2198-    env: dict | None = None,
    2199-    binary: bool = False,
    2200-) -> subprocess.CompletedProcess:
    2201-    """The one way `landing.py` starts git (326): `git -C <root> <args>`, its output captured,

### Call 48

Command:
    cat > /tmp/dbg400.py <<'EOF'
    EOF
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('''    code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        (tree / "stray.txt").unlink()
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("commit", tree.name), reading''','''    assert _failed(root, tree.name), "the train is told"
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        (tree / "stray.txt").unlink()
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("commit", tree.name), reading''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "test_a_refused_commit_whose_stray_is_removed_commits" 2>&1 | grep -E "^E|passed|failed"
Exit: 0
Output:
            assert _failed(root, tree.name), "the train is told"
    E       AssertionError: {'under_way': True, 'next': 'eject', 'change': '001-lone', 'worktree': '<tmp>/pytest-of-<user>/pytest-1306/test_a_refused_commit_whose_st0/host/.claude/worktrees/
    E       assert ('eject', '001-lone') == ('commit', '001-lone')
    E
    E         At index 0 diff: 'eject' != 'commit'
    E         Use -v to get more diff
    1 failed, 286 deselected in 1.30s

### Call 49

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''def _train_fail(root: Path, folder: Path, why: str) -> None:
        """A landing command's refusal, told to the train that names the change: its next reading
        ejects the change, and the rest of the train goes on (R8)."""
        named = train_names(root, folder)
        if named is None:
            return
        state, mine = named
        mine["failed"] = why
        write_train(root, state)''','''def _worktree_print(tree: Path, folder: Path) -> str | None:
        """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
        its `HEAD`, its `_status_entries()` and `git diff --binary HEAD`, the change's `runs/` left out
        of both, since every refusal rewrites `runs/land-step.md` and a reading writes into other
        changes' copies. None when git can't read one of them."""
        runs = folder.relative_to(tree).as_posix() + "/runs"
        head = factory._git(tree, "rev-parse", "HEAD")
        entries = _status_entries(tree)
        if not head or entries is None:
            return None
        try:
            diff = _git_run(tree, ["diff", "--binary", "HEAD", "--", ".", f":(exclude){runs}"],
                            binary=True)  # fmt: skip
        except OSError:
            return None
        if diff.returncode:
            return None
        digest = hashlib.sha256(f"{head}\\0".encode())
        for xy, path in sorted(entries):
            if not path.startswith(runs + "/"):
                digest.update(f"{xy} {path}\\0".encode())
        digest.update(b"\\0" + diff.stdout)
        return digest.hexdigest()


    def _train_fail(root: Path, folder: Path, why: str) -> None:
        """A landing command's refusal, told to the train that names the change, with its worktree's
        print (`failed_print`, `_worktree_print()`) and whether a rebase was under way
        (`failed_in_rebase`), any earlier retry forgotten (400 R7): its next reading ejects the change
        unless that print has changed since, and the rest of the train goes on (R8)."""
        named = train_names(root, folder)
        if named is None:
            return
        state, mine = named
        mine.update(failed=why, failed_print=_worktree_print(root, folder),
                    failed_in_rebase=factory._rebasing(root), retried=None)  # fmt: skip
        write_train(root, state)''')
    rep('''    state, mine = named
        if not mine.get("failed") and mine.get("fault_cause") != "refusal":
            return
        mine["failed"] = None
        if mine.get("fault_cause") == "refusal":''','''    state, mine = named
        if not mine.get("failed") and mine.get("fault_cause") != "refusal" and not mine.get("retried"):
            return
        mine.update(failed=None, failed_print=None, failed_in_rebase=None, retried=None)
        if mine.get("fault_cause") == "refusal":''')
    rep('''        if mine.get("failed"):
                return ejecting(name, mine["failed"], "refusal")
            head = _landing_commit(tree, name)''','''        if mine.get("failed"):
                # A refusal whose worktree changed since is retried at its step (400 R8): the step's
                # own checks re-check its cause. With nothing changed, or no print to compare (R11),
                # it is the person's to leave out.
                now = _worktree_print(tree, folder) if mine.get("failed_print") else None
                if now is None or now == mine["failed_print"]:
                    said = ": nothing in its worktree changed since it refused" if now else ""
                    return ejecting(name, mine["failed"] + said, "refusal")
                mine.update(failed=None, failed_print=None, retried=bool(mine.get("failed_in_rebase")),
                            failed_in_rebase=None)  # fmt: skip
                if mine.get("fault_cause") == "refusal":
                    mine.update(fault=None, fault_cause=None)
            head = _landing_commit(tree, name)''')
    rep('''            return done("resolve", name, files=factory._conflicted(tree), round=n,
                            replayed=bool(mine.get("replayed")))  # fmt: skip''','''            # `retried`: a refused `--continue` whose cause was removed in this same rebase, whose
                # resolution is already written (400 R10).
                return done("resolve", name, files=factory._conflicted(tree), round=n,
                            replayed=bool(mine.get("replayed")),
                            retried=bool(mine.get("retried")))  # fmt: skip''')
    rep('''    if nxt == "resolve" and reading.get("replayed"):
            templates = templates[1:]  # the kept resolution is written: no resolver (289 R6)''','''    if nxt == "resolve" and (reading.get("replayed") or reading.get("retried")):
            # The kept resolution is written (289 R6), or the refused one, its cause removed by hand
            # in the same rebase (400 R10): no resolver.
            templates = templates[1:]''')
    rep('''        mine["stacking"] = onto
            write_train(root, state)
            done, files = _rebase_settling(root, onto, mine["on"], env)''','''        mine["stacking"], mine["retried"] = onto, None  # a fresh rebase resolves afresh (400 R10)
            write_train(root, state)
            done, files = _rebase_settling(root, onto, mine["on"], env)''')
    rep('''    mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
                    failed=None, conflict=None, replayed=None)  # fmt: skip''','''    mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
                    failed=None, failed_print=None, failed_in_rebase=None, retried=None,
                    conflict=None, replayed=None)  # fmt: skip''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "refusal or retried" 2>&1 | tail -15
Exit: 0
Output:
    ............                                                             [100%]
    12 passed, 275 deselected in 29.64s

### Call 50

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    train-resolve`, then `resolve --continue`, the agent skipped when `replayed`), `gate` (`gate
        <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`, with its
        `reason` and `cause`: `gate`, `review` or `refusal`), `accept`,''','''    train-resolve`, then `resolve --continue`, the agent skipped when `replayed` or `retried`),
        `gate` (`gate <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`,
        with its `reason` and `cause`: `gate`, `review` or `refusal`, a refusal read again at its step
        once its worktree's print has changed, 400 R8), `accept`,''')
    rep('''    `--eject` puts the change at fault back at its pre-train commit, its records and the reason
        amended in (its kept resolution with them on a gate's fault, removed on any other), and the
        rest re-stack; `--stop` puts every change not landed back and ends the
        train (R11).''','''    `--eject` puts the change at fault back at its pre-train commit, its records and the reason
        amended in (its kept resolution with them on a gate's fault, removed on any other, and a fix
        the train stored carried, `runs/land-fix-carried`, 400 R2), and the rest re-stack; `--stop`
        puts every change not landed back, each fix carried the same way, and ends the train (R11).''')
    rep('''    commit made on a rerun): the train that names the change forgets the refusal, and the fault
        its reading made of it, so its next reading goes on (279).''','''    commit made on a rerun): the train that names the change forgets the refusal, its print and
        any retry (400 R7, R10), and the fault its reading made of it, so its next reading goes on
        (279).''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_train.py tests/test_land.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_train.py tests/test_land.py tests/test_autopilot.py
Exit: 1
Output:
    3098 | … on any other, and a fix
    3099 | …rest re-stack; `--stop`
    3100 | …d ends the train (R11). `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding
         |                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3101 | …in flight. While a loop
    3102 | …n reading says `running`,
         |

    E501 Line too long (103 > 100)
        --> tests/test_train.py:5083:101
         |
    5081 |         monkeypatch,
    5082 |         {
    5083 |             f"{tree.name}:builder": {"write": {"fixed.txt": "fixed\n", f"{rel}/checks.md": FIX_CHECK}},
         |                                                                                                     ^^^
    5084 |             "approver": {"reply": "CHECKS: HARMLESS\n\nThe fix's check only tests a file.\n"},
    5085 |         },
         |

    Found 2 errors.

### Call 51

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    puts every change not landed back, each fix carried the same way, and ends the train (R11). `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding
        the run lock;'''
    assert old in s
    s=s.replace(old,'''    puts every change not landed back, each fix carried the same way, and ends the train (R11).
        `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding the run lock;''')
    open(p,'w').write(s)
    p='tests/test_train.py'
    s=open(p).read()
    old='''            f"{tree.name}:builder": {"write": {"fixed.txt": "fixed\\n", f"{rel}/checks.md": FIX_CHECK}},'''
    assert old in s
    s=s.replace(old,'''            f"{tree.name}:builder": {
                    "write": {"fixed.txt": "fixed\\n", f"{rel}/checks.md": FIX_CHECK}
                },''')
    open(p,'w').write(s)
    EOF
    sed -n 3094,3106p plugins/factory/scripts/landing.py; uv run --group dev ruff check plugins/factory/scripts/ tests/ && uv run --group dev ruff format --check plugins/factory/scripts/ tests/
Exit: 1
Output:
        the train stored carried, `runs/land-fix-carried`, 400 R2), and the rest re-stack; `--stop`
        puts every change not landed back, each fix carried the same way, and ends the train (R11).
        `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding the run lock; `--cancel` asks a running loop to stop after the step in flight. While a loop
        runs, `--run`, `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`,
        writing nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's
        answers for itself alone (`factory.memo_call`, 310, 388 R1): each fact asked once, nothing
        kept past its return, and `--run`'s loop none at all (`factory.git_memo_off()`)."""
        return _train_command(root, begin, by, eject, stop, run, cancel, fix, impacts)
    E501 Line too long (174 > 100)
        --> plugins/factory/scripts/landing.py:3101:101
         |
    3099 | …rest re-stack; `--stop`
    3100 | …d ends the train (R11).
    3101 | …), holding the run lock; `--cancel` asks a running loop to stop after the step in flight. While a loop
         |                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3102 | …n reading says `running`,
    3103 | …ach call keeps git's
         |

    Found 1 error.

### Call 52

Command:
    uv run --group dev ruff check plugins/factory/scripts/ tests/ && uv run --group dev ruff format --check plugins/factory/scripts/ tests/
Exit: 1
Output:
    E501 Line too long (175 > 100)
        --> plugins/factory/scripts/landing.py:3102:101
         |
    3100 | …d ends the train (R11).
    3101 | …), holding the run lock;
    3102 | …le a loop runs, `--run`, `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`,
         |                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3103 | …ach call keeps git's
    3104 | …ct asked once, nothing
         |

    Found 1 error.

### Call 53

Command:
    uv run --group dev ruff check plugins/factory/scripts/ tests/ && uv run --group dev ruff format --check plugins/factory/scripts/ tests/
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_land.py:6147:26
         |
    6146 |
         - @pytest.mark.parametrize(
         -     "doc, new", [("intent.md", False), ("plan.md", True), ("spec.md", True)]
         - )
    6147 + @pytest.mark.parametrize("doc, new", [("intent.md", False), ("plan.md", True), ("spec.md", True)])
    6148 | def test_a_fix_to_the_changes_own_documents_is_a_fix(tmp_path, capsys, doc, new) -> None:
         |

    1 file would be reformatted, 160 files already formatted

### Call 54

Command:
    uv run --group dev ruff format tests/test_land.py && uv run --group dev ruff check plugins/factory/scripts/ tests/ && uv run --group dev ruff format --check plugins/factory/scripts/ tests/
Exit: 0
Output:
    1 file reformatted
    All checks passed!
    161 files already formatted
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 55

Command:
    grep -n -i "eject\|put back\|refus\|carried\|fullest\|yes, with a change\|kept" plugins/factory/skills/land/SKILL.md | head -60; ls plugins/factory/skills/land/
Exit: 0
Output:
    276:  verdict: `land` refuses the change and the train stops, naming the file. Remove it and run its
    279:- **`eject`** with `cause` `gate`: the change at fault leaves the train, as the yes approved
    280:  (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`; the
    281:  `undo` is kept in the loop's output), with the reason and the gate file amended into its
    290:  that fails is the landing round's to read, an ejection with `cause` `review`.
    313:**It stops at the first of these**, exits, and changes nothing more: an ejection with any other
    314:`cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
    315:mend, acceptance checks failing as stacked; `refusal`: a landing command's own), a train `stop`
    319:`commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    320:command that refuses or an agent session that fails, a cancel, or the same step named twice with
    325:otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
    337:- `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:
    340:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
    343:  Its branch goes back to its pre-train commit with the reason amended in. A change ejected for
    344:  changes its landing review kept lands through `/sdlc-factory:land <NNN>`, answered `yes, with a
    363:  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
    378:archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    380:changes its landing review kept, `/sdlc-factory:land <NNN>`, answered `yes, with a change`, which
    382:from its worktree only where the reason says `ship it by hand`), put back by a stop,
    SKILL.md

### Call 56

Command:
    sed -n 125,215p plugins/factory/skills/land/SKILL.md; sed -n 276,385p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    - `accept` (checks not cleared: show the person the stop's reason, which names each command), or
      a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
      <NNN>`) as above, behind the harness's prompt; the cases never run again once run, since each
      run is paid.
    - anything else: the loop takes it.

    Then `train --run` with `run_in_background`, as above.

    ## Step 4 — Report and stop

    Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
    and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    `cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for
    changes its landing review kept, `/sdlc-factory:land <NNN>`, answered `yes, with a change`, which
    offers them as the fix; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
    from its worktree only where the reason says `ship it by hand`), put back by a stop,
    excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say

### Call 57

Command:
    grep -n -i "refusal\|put back\|puts .* back\|pre-train\|land-resolution\|land-resolved\|Per-command slots\|2.1.346\|newly allowed\|land-fix\|runs/" plugins/factory/README.md | head -60
Exit: 0
Output:
    830:  runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
    831:  runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
    832:  runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
    835:  runs/ejections.jsonl          each time a landing train put the change back: when (at), its
    836:                                landing round (land), why (cause: gate, review, refusal or
    840:                                is a problem in the eject's or stop's output, never a refusal
    841:  runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
    847:  runs/step.md                  the step the supervisor's last reading named, for the board's
    862:  runs/spec-draft.md            the spec-writer's draft; moved into the change's runs/ with the
    864:  runs/spec-questions.md        its questions; runs/spec-writer.sessions and runs/costs.jsonl,
    872:`factory.py agent` keeps those figures in `runs/costs.jsonl`: numbers and names only, never a
    1048:ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's
    1073:lines than the room, and asks once more with the refusal. A seed left is the person's: the run
    1125:`runs/costs.jsonl` for the models, its `reviews/` for what each round and each landing round kept):
    1171:session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    1178:under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`,
    1179:`land-verdicts`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    1202:redaction, a reply's citations, the refusals' words and `evidence_problems()`, the one judge)
    1206:The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    1211:overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live

### Call 58

Command:
    sed -n 140,200p plugins/factory/README.md; sed -n 360,395p plugins/factory/README.md; sed -n 830,846p plugins/factory/README.md
Exit: 0
Output:
      that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
      `claude` version, and `agent` says so in a `note`. A newer `claude` tries
      again; deleting the file does too. With no pool, neither way holds anything.
      runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
      runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
      runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its task, its round (or landing round, land), and its
                                    purpose: spec, build, rework, gate-fix, mend, rerun or land
      runs/ejections.jsonl          each time a landing train put the change back: when (at), its
                                    landing round (land), why (cause: gate, review, refusal or
                                    stop) and which train (train, when it began), so the
                                    retrospective counts that landing's runs as waste, and its
                                    ejections and stops as overrides; a row that can't be written
                                    is a problem in the eject's or stop's output, never a refusal
      runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                    parked or rerun, the NEXT: step in a few words, a longer
                                    sentence saying why, each
                                    - PROBLEM: as verdicts worded it, and, for a run that had
                                    stopped early, its - STUCK: and - UNTESTABLE: lines; removed by
                                    the first reading that finds the cause gone

### Call 59

Command:
    sed -n 200,215p plugins/factory/README.md; sed -n 780,790p plugins/factory/README.md
Exit: 0
Output:
      the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
      decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, a fix made while landing, changes the last landing review
      kept, acceptance checks not already
      passed on the build as it stands, skills' cases in
      scope (and any that failed, hit the sandbox, were inconclusive or skipped, or a host scope
      that didn't read), your `[land] probe` refusing it or not reading, undone notes, nits to file, a
      build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
                                    answers wrote; read only while the records ledger vouches for it
      build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
                                    (D<k>) sent to the builder in round N; read only while the
                                    records ledger vouches for it
      build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;
                                    read only while the records ledger vouches for it, as every
                                    landing gate, build and accept record is
      runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
                                    deadline and the attempts: a busy host's park, vouched as a gate
                                    record is, removed by the next attempt that isn't busy

### Call 60

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''  passed itself, since your yes passed the fix. A change kept again after that fix is shipped by
      hand. Answer''','''  passed itself, since your yes passed the fix. A change kept again after that fix is shipped by
      hand. A train that ejects or stops a change puts it back at its commit as it was before the
      train: its landing records come back into its folder, but not a fix's edit to its own
      documents (`checks.md`, `plan.md`, `intent.md`), which goes with the fix's code, so the two
      never disagree. The fix is carried instead (`runs/land-fix-carried`): its next landing shows it
      under the change (`Carried fix:`), is never clear, and a plain yes makes it again with no
      words retyped; `yes, with a change` naming that change replaces it with your new words, the
      carried ones offered to edit, then any kept lines. Only your yes makes a carried fix:
      `train --begin` refuses any other `--by` over it, and autopilot holds the change for you. A
      landing command's refusal (a stray file, a refused commit) stops the train at that change; a
      rerun after you fix the cause in its worktree goes on at the step that refused, with no
      ejection and no new question, and a rerun with nothing in its worktree changed reads it as an
      ejection, saying so, and leaves the change out. Answer''')
    rep('''  `allow` rules leave holds per command, and nothing is newly allowed or refused. A host's `deny`''','''  `allow` rules leave holds per command, and nothing is newly allowed or refused in what that
      capture shows. A newer `claude` holds per command on the same reading, and the session audit
      (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
      otherwise. A host's `deny`''')
    rep('''  runs/stopped.md               while the run is stopped:''','''  runs/land-fix-carried         R<n>: the person's landing fix a train's eject or stop took off
                                    the branch, its words read from decisions.md, written vouched;
                                    the next landing shows it and makes it again, and land-fix
                                    --commit removes it; read only while the ledger vouches for it
      runs/stopped.md               while the run is stopped:''')
    open(p,'w').write(s)

    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    rep('''made while landing, changes its last landing review kept (`kept`),''','''made while landing, a fix carried from an earlier landing (`carried`, shown as `Carried fix:`,
    which autopilot never lands), changes its last landing review kept (`kept`),''')
    rep('''its agents' nits filed as shown, with how to recover shown, committed, stacked''','''its agents' nits filed as shown, its carried fixes made again as shown, with how to recover shown, committed, stacked''')
    rep('''fix's words. For an impact, take each''','''fix's words. A change with `carried` (a fix the person asked for at an earlier landing, which a
    put-back took off its branch) is made again on a plain yes, as `Carried fix:` shows; when the
    person names it in `yes, with a change`, their words replace the carried fix: show the carried
    `words` as plain text first, for them to accept as written or edit, then its `kept` offer if it
    has one, and take what they settle on as the fix's words. For an impact, take each''')
    rep('''there, and pass one `--fix <NNN>=R<n>` to `--begin` for each change. The words never go on the
    command line, only their id.''','''there, and pass one `--fix <NNN>=R<n>` to `--begin` for each change. The words never go on the
    command line, only their id. A carried fix needs no `--fix`: `--begin --by person` stores it
    itself, a `--fix` for that change replaces it, and any other `--by` over it is refused.''')
    rep('''  `undo` is kept in the loop's output), with the reason and the gate file amended into its
      commit; the rest re-stack and the new tip is gated again.''','''  `undo` is kept in the loop's output), with the reason and the gate file amended into its
      commit; the rest re-stack and the new tip is gated again. A put-back keeps the landing's
      records, but not a fix's edit to the change's own documents, which goes with the fix's code; the
      fix is carried (`runs/land-fix-carried`) for its next landing to show and make again.''')
    rep('''  Its branch goes back to its pre-train commit with the reason amended in. A change ejected for''','''  Its branch goes back to its pre-train commit with the reason amended in, and a fix the train
      stored is carried, as for a gate's ejection. A `cause` `refusal` reads `eject` only while nothing
      in the change's worktree changed since it refused, its reason saying so: once the person fixed
      the cause there, the rerun's reading goes on at the step that refused, with no ejection and no
      new question, and the loop takes it. A change ejected for''')
    open(p,'w').write(s)
    EOF
    grep -n "Its branch goes back\|Each fix the person" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    206:**Each fix the person asked for** (`yes, with a change`), one for each change they named: write
    351:  Its branch goes back to its pre-train commit with the reason amended in, and a fix the train
    [This command modified 2 files you've previously read: plugins/factory/README.md, plugins/factory/skills/land/SKILL.md. Call Read before editing.]

### Call 61

Command:
    python3 -c "
    import re,subprocess,sys
    t=open('.sdlc/work/400-landing-keeps-fix-and-retries-refusal/checks.md').read()
    bad=0
    for name,block in re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', t, re.S|re.M):
        r=subprocess.run(['sh','-c',block]); print(name, r.returncode); bad|=r.returncode
    sys.exit(bad)
    "
Exit: 0
Output:
    The per-command claim names its capture 0
    The landing docs say what a put-back keeps and what a rerun retries 0

### Call 62

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 400
Exit: 1
Output:
            _begin(root, capsys)
            drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
            tree = trees[1]
            _resolving(tree, ["README.md"])
            backup = tree / "README.md.bak"
            backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
            calls.clear()
            code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
            assert code == 1 and "sed backup" in out["refusals"][0], out
    >       assert len(calls) == 1, calls
    E       AssertionError: [PosixPath('<tmp>/pytest-of-<user>/pytest-1308/popen-gw6/test_re...0000gn/T/pytest-of-<user>/pytest-1308/popen-gw6/test_resolve_continue_reads_st0/host/.claude
    E       assert 2 == 1
    E        +  where 2 = len([PosixPath('<tmp>/pytest-of-<user>/pytest-1308/popen-gw6/test_re...0000gn/T/pytest-of-<user>/pytest-1308/popen-gw6/test_resolve_continue_reads_st0/host/.clau

    tests/test_train.py:1503: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    FAILED tests/test_train.py::test_resolve_continue_reads_status_once - Asserti...
    3 failed, 6314 passed, 62 skipped in 496.75s (0:08:16)

### Call 63

Command:
    sed -n 1482,1512p tests/test_train.py; env | grep -E "^BASH_(DEFAULT|MAX)_TIMEOUT_MS"
Exit: 0
Output:
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        tree = trees[1]
        _resolving(tree, ["README.md"])
        backup = tree / "README.md.bak"
        backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
        calls.clear()
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert code == 1 and "sed backup" in out["refusals"][0], out
        assert len(calls) == 1, calls
        backup.unlink()
        calls.clear()
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert len(calls) == 1, calls


    @needs_uv
    def test_resolve_continue_refuses_when_status_cant_be_read(tmp_path, capsys, monkeypatch) -> None:
    BASH_DEFAULT_TIMEOUT_MS=420000
    BASH_MAX_TIMEOUT_MS=900000

### Call 64

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    staged, on a refusal that reaches the sed backup check and on a resolution that goes on."""
        calls: list[Path] = []
        real = factory.landing._status_entries

        def counted(root: Path):
            calls.append(root)
            return real(root)

        monkeypatch.setattr(factory.landing, "_status_entries", counted)
    '''
    new='''    staged, on a refusal that reaches the sed backup check and on a resolution that goes on. The
        print a refusal leaves the train, after `--continue`'s own checks (400 R7), reads its own and
        is stood in for here."""
        calls: list[Path] = []
        real = factory.landing._status_entries

        def counted(root: Path):
            calls.append(root)
            return real(root)

        monkeypatch.setattr(factory.landing, "_status_entries", counted)
        monkeypatch.setattr(factory.landing, "_worktree_print", lambda tree, folder: "a print")
    '''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_resolve_continue_reads_status_once 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 3.48s

### Call 65

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.69s

### Call 66

Command:
    python3 - <<'EOF'
    p='.sdlc/work/400-landing-keeps-fix-and-retries-refusal/plan.md'
    s=open(p).read()
    old='''- R15: the `check` command.
    '''
    new='''- R15: the `check` command.

    As built, beside the plan: `test_resolve_continue_reads_status_once` stands in for the refusal's
    print, which reads `git status` itself after `--continue`'s own checks; the unticked case of
    `test_a_carried_fix_it_cant_vouch_for_is_none` reads `carried_fix()` alone, since an unticked line
    is an open-decision signal of its own; R5's end-to-end test gives the fake approver a
    `CHECKS: HARMLESS` reply, since the replayed fix changes `checks.md` after the yes.
    '''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    cat > .sdlc/work/400-landing-keeps-fix-and-retries-refusal/notes.md <<'EOF'
    # Notes

    - [ ] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the
      runner's own `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: run from a Claude Code session
      that sets them, its `{}` and `x` cases fail. It should `monkeypatch.delenv` both before setting
      the host's. Not this change's.
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 67

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_land.py tests/test_autopilot.py -k "put_back or carried_fix or carries_its_fix or ejected_fix_is_made or refusal or retried or resolve_continue_reads_status_once or own_documents_is_a_fix or carrying_a_fix or names_a_carried_fix or kept or land_batch"
Exit: 0
Output:
    .....................................................                    [100%]
    53 passed, 618 deselected in 118.40s (0:01:58)

### Call 68

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    402 files already formatted

### Call 69

Command:
    python3 -c "
    import re,subprocess,sys
    t=open('.sdlc/work/400-landing-keeps-fix-and-retries-refusal/checks.md').read()
    bad=0
    for name,block in re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', t, re.S|re.M):
        r=subprocess.run(['sh','-c',block]); print(name, r.returncode); bad|=r.returncode
    sys.exit(bad)
    "
Exit: 0
Output:
    The per-command claim names its capture 0
    The landing docs say what a put-back keeps and what a rerun retries 0

### Call 70

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.51s

### Call 71

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/400-landing-keeps-fix-and-retries-refusal/
    2cf123da File 2026-12-16-12, 2026-12-16-13; Update 2026-12-15-9; Triage #391

## Run 2

Session: cff4227f-57a5-445d-a651-2c6d8c01c94b
Task: mend
Replaced: f59e42969add2cfd

### Call 1

Command:
    uv run --group dev pytest -q tests/test_train.py::test_resolve_continue_reads_status_once
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.98s

