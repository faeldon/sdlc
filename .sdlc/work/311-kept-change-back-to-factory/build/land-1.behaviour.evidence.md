# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0f3e0f8a-ff04-4de5-b558-d1c9b61955bf
Task: land-review

### Call 1

Command:
    ls .sdlc/work/311-kept-change-back-to-factory .sdlc/work/311-kept-change-back-to-factory/build .sdlc/work/311-kept-change-back-to-factory/reviews/* && git diff --stat ae1d52d649d9747f7333436728bfb0daa3b7cb76...HEAD && git log --oneline ae1d52d649d9747f7333436728bfb0daa3b7cb76..HEAD && git status --short
Exit: 0
Output:
     .../runs/spec-writer.sessions                      |    1 +
     .../311-kept-change-back-to-factory/runs/step.md   |    6 +
     .sdlc/work/311-kept-change-back-to-factory/spec.md |  158 ++
     plugins/factory/README.md                          |   12 +-
     plugins/factory/scripts/landing.py                 |  177 ++-
     plugins/factory/skills/land/SKILL.md               |   26 +-
     tests/test_autopilot.py                            |    5 +
     tests/test_land.py                                 |  268 ++++
     tests/test_skills.py                               |   22 +
     tests/test_train.py                                |  115 ++
     70 files changed, 5023 insertions(+), 34 deletions(-)
    1b1ac4e2 A change the landing review kept goes back to the factory, not to ship by hand
     M .sdlc/work/311-kept-change-back-to-factory/runs/land-step.md
     M .sdlc/work/311-kept-change-back-to-factory/runs/land-times.jsonl
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-behaviour.sessions
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-code.sessions
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-docs.sessions
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-security.sessions
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-test.sessions
    ?? .sdlc/work/311-kept-change-back-to-factory/build/land-1.gate.md

### Call 2

Command:
    git diff ae1d52d649d9747f7333436728bfb0daa3b7cb76...HEAD -- plugins/ tests/
Exit: 0
Output:
       edits nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate
       and that review all the same. Your words for it go into the change's
    -  `decisions.md` as a ticked `(person, fix)` line, never on a command line. Answer
    +  `decisions.md` as a ticked `(person, fix)` line, never on a command line, and a fix that
    +  changed something is said in its commit, `Fixed while landing (land-<n>): <the words>`. A
    +  change ejected because its landing review kept changes isn't shipped by hand: its next landing
    +  shows the kept lines, offered as the fix, and is never clear; `yes, with a change` sends them,
    +  as written or as you edit them, to its builder. Its commit, made by the landing that ejected
    +  it, is recorded as yours (`Sdlc-Landed: by=person`) when it closes, even if that first landing
    +  passed itself, since your yes passed the fix. A change kept again after that fix is shipped by
    +  hand. Answer
       `yes, with a change` and name a change and one of `major`, `minor`, `patch` or `none`, and it
       ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
       commit saying whose it is (`Sdlc-Landed: by=person impact=<yours> proposed=<theirs>`); an
    @@ -190,7 +197,8 @@ reviewing, and deciding whether to escalate.
       One approval covers the batch, and it **passes itself when no change in it carries a risk
       signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
       decision, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
    ...
    </persisted-output>

### Call 3

Command:
    git diff ae1d52d649d9747f7333436728bfb0daa3b7cb76...HEAD -- plugins/factory/scripts/landing.py plugins/factory/skills
Exit: 0
Output:
    +  changes its landing review kept lands through `/sdlc-factory:land <NNN>`, answered `yes, with a
    +  change`, which offers them as the fix for its builder; otherwise the person lands it later with
    +  `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
    +  says `ship it by hand`.
     - `stop`: every change not landed goes back to its pre-train commit, and the train ends; then
       Step 4, without the loop:

    @@ -358,8 +366,10 @@ Then `train --run` with `run_in_background`, as above.
     Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
     and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
     archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    -`cause` `gate`, with its undo, or the person resumed past it; and what the person does next:
    -`/sdlc-factory:land NNN` once fixed, or `/sdlc:ship NNN` from its worktree), put back by a stop,
    +`cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for
    +changes its landing review kept, `/sdlc-factory:land <NNN>`, answered `yes, with a change`, which
    +offers them as the fix; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
    +from its worktree only where the reason says `ship it by hand`), put back by a stop,
     excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
     cases' score or why they were skipped (run before any stack), each undone item's disposition and
     where it went (the seed's id, in the register once it closed), and each decision confirmed. Say

### Call 4

Command:
    git diff ae1d52d649d9747f7333436728bfb0daa3b7cb76...HEAD -- tests/test_train.py tests/test_skills.py tests/test_autopilot.py; ls .sdlc/work/311-kept-change-back-to-factory/checks.md
Exit: 1
Output:
    +
    +
    +@needs_uv
    +def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:
    +    """311 D2: a file staged outside the change's folder before `land --close` of a relanded
    +    change stays out of its commit: the rewrite of `by=` amends the message alone, and close
    +    refuses the stray."""
    +    root = _repo(tmp_path, check="true")
    +    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    +    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    +    assert (code, out["state"]) == (0, "committed"), out
    +    _begin(root, capsys, "person", "001")
    +    assert factory.read_train(root)["changes"][tree.name]["relanded"] is True
    +    (tree / "stray.txt").write_text("unreviewed\n", encoding="utf-8")
    +    _git(tree, "add", "stray.txt")
    +    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    +    assert code == 1, out
    +    assert "stray.txt" not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    +    assert "stray.txt" not in _git(root, "ls-tree", "-r", "--name-only", "main").splitlines()
    ls: .sdlc/work/311-kept-change-back-to-factory/checks.md: No such file or directory

### Call 5

Command:
    grep -n -E "memo|^def _git\b|^def _git\(" -i plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head -80
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5530:    """Whether `text`, a platform's raw reading, says the machine is short of memory: `system` is
    plugins/factory/scripts/factory.py:5531:    `darwin` (the `sysctl` level), `linux-psi` (`/proc/pressure/memory`), `linux-meminfo`
    plugins/factory/scripts/factory.py:5532:    (`/proc/meminfo`) or `win32` (the memory load, as text). None for anything that won't parse,
    plugins/factory/scripts/factory.py:5538:            return int(text.strip()) >= MEMORY_LOAD
    plugins/factory/scripts/factory.py:5543:                    return float(fields["avg10"]) >= MEMORY_PSI
    plugins/factory/scripts/factory.py:5554:            return free < MEMORY_FREE * total
    plugins/factory/scripts/factory.py:5560:def memory_pressure() -> bool | None:
    plugins/factory/scripts/factory.py:5561:    """This machine's memory pressure (`pressure_of()`), None where it has no reading or reading
    plugins/factory/scripts/factory.py:5563:    while `NO_MEMORY_READING` is `1`, the test suite's switch."""
    plugins/factory/scripts/factory.py:5565:        if os.environ.get(NO_MEMORY_READING) == "1":
    plugins/factory/scripts/factory.py:5575:                text = Path("/proc/pressure/memory").read_text(encoding="utf-8")
    plugins/factory/scripts/factory.py:5584:                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong)] + [
    plugins/factory/scripts/factory.py:5593:            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
    plugins/factory/scripts/factory.py:5595:            return pressure_of("win32", str(status.dwMemoryLoad))
    plugins/factory/scripts/factory.py:5657:# What a memory wait past `SLOT_WAIT` parks on, which a landing's gate names in its `problem`
    plugins/factory/scripts/factory.py:5659:MEMORY_BUSY = {"resource": "memory", "holder": "other processes", "until": None}
    plugins/factory/scripts/factory.py:5799:        busy = dict(MEMORY_BUSY if isinstance(e, MemoryWaitExpired) else SLOT_BUSY)
    plugins/factory/scripts/factory.py:8252:    _git_forget()  # what it runs may move a ref the open memo kept (310)
    plugins/factory/scripts/landing.py:2673:    git's answers for itself alone (`factory.git_memo()`, 310): each fact asked once, nothing kept
    plugins/factory/scripts/landing.py:2677:    with factory.git_memo():

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_land_shown_offers_the_kept_lines tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_land.py::test_a_landing_fix_is_said_in_the_commit tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing tests/test_train.py::test_only_the_persons_train_records_a_relanded_landing_as_theirs tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder tests/test_autopilot.py::test_every_signal_has_a_kind
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ............                                                             [100%]
    12 passed in 67.69s (0:01:07)

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_skills.py::test_the_land_skill_passes_a_fixs_id_never_its_words tests/test_skills.py::test_land_runs_the_train_unattended
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 35.80s

### Call 8

Command:
    sed -n 505,590p plugins/factory/scripts/factory.py; grep -n -E "cmd_land_close|cmd_land_fix|_train_begin\(" plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py; git status --short
Exit: 0
Output:
    def _git(root: Path, *args: str) -> str | None:
        """stdout of a git command run in `root`, or None if git is absent or the command fails."""
    plugins/factory/scripts/factory.py:10499:        return landing.cmd_land_close(root, args.id)
    plugins/factory/scripts/factory.py:10576:    return landing.cmd_land_fix(root, args.id, args.ask, args.commit)
    plugins/factory/scripts/landing.py:4:branches: `land` (`cmd_land()`, `cmd_land_close()`, `cmd_land_fix()`), `land-check`, `train`
    plugins/factory/scripts/landing.py:1974:    names: a fix the builder made at landing (`cmd_land_fix()`), staged with the record."""
    plugins/factory/scripts/landing.py:2027:def cmd_land_close(root: Path, ident: str) -> int:
    plugins/factory/scripts/landing.py:2205:def cmd_land_fix(root: Path, ident: str, ask: str | None, commit: bool) -> int:
    plugins/factory/scripts/landing.py:2704:        return _train_begin(main, cfg, begin, by, fix, impacts)
    plugins/factory/scripts/landing.py:2717:def _train_begin(
     M .sdlc/work/311-kept-change-back-to-factory/runs/costs.jsonl
     M .sdlc/work/311-kept-change-back-to-factory/runs/land-step.md
     M .sdlc/work/311-kept-change-back-to-factory/runs/land-times.jsonl
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-behaviour.sessions
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-code.sessions
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-docs.sessions
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-security.sessions
     M .sdlc/work/311-kept-change-back-to-factory/runs/reviewer-test.sessions
    ?? .sdlc/work/311-kept-change-back-to-factory/build/land-1.gate.md
    ?? .sdlc/work/311-kept-change-back-to-factory/reviews/land-1/

