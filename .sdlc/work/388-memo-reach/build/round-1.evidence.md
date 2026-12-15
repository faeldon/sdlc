# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4898eeed-ea68-48fe-a230-a6d79e33e821
Task: build

### Call 1

Command:
    ls .sdlc/work/388-memo-reach && cat .sdlc/work/388-memo-reach/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Verification

    - `uv run --group dev pytest -q tests/test_git_reads.py -n auto --dist worksteal` passes, R1–R5 and R7's new tests included.
    - `uv run --group dev pytest -q tests/test_train.py -k "memo or git" -n auto --dist worksteal` passes, with the lowered `TRAIN_GIT_BOUND` and `STEP_GIT_BOUND`. The train-of-two count it would print on failure is the figure in `notes.md`.
    - `uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named` passes with the new cache in `RESET`.
    - `uv run --group dev pytest -q -m portable` passes (what CI's Windows job runs).
    - `./check.sh` exits 0: ruff, the format check, the full suite and `claude plugin validate --strict`.
    - The `checks.md` section `## Measurements recorded` exits 0.
    - **The person's:** the suite-wide re-profile, counted the way the 2026-12-15 profile counted (10 cores, `-n auto`, `--dist load`), compared with 231,968 total git processes, 14,498 `rev-parse --verify` for `_base()` and 8,898 `show …:.sdlc
      - The total is markedly lower.
      - The `show` count is a small fraction of 8,898 (about one per test repo's base tip).
      - The `rev-parse --verify` count is well under half of 14,498. If it isn't, the remainder comes from helpers that tests call outside any command, which no stale-free design here reaches. The person decides whether that meets the outcome.

      The figures go into `notes.md`'s `## Measurements`. No committed tool takes this profile, so no requirement can name it as its check.

    ?? .sdlc/work/388-memo-reach/
    9a230afa File 2026-12-15-16
    5fc26d25 Close 387-xdist-worksteal
    e8d82c6b Run the suite with xdist's worksteal so no worker sits idle at the end

### Call 2

Command:
    F=plugins/factory/scripts/factory.py && wc -l $F && grep -n "_GIT_MEMO\|def git_memo\|def _git_call\|def _git_forget\|def _base\b\|def _base(\|def _base_factory\|def load_config\|def _slot_dir\|^def command\|def _bind\|factory = \|_load_module\|def git_memo_off" $F | head -80
Exit: 0
Output:
    634:    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    636:    if cls == "keep" and _GIT_MEMO is not None and key in _GIT_MEMO:
    637:        return _GIT_MEMO[key]
    648:    if cls == "keep" and _GIT_MEMO is not None:
    649:        _GIT_MEMO[key] = answer
    821:def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    915:def _base_factory(root: Path) -> dict:
    1313:def _base(root: Path) -> str | None:
    5023:def _slot_dir(root: Path) -> Path | None:
    7941:def command_slots(root: Path, change: str, level: str, record: Path | None) -> dict | None:
    7976:def command_prefix(plan: dict, log: Path) -> str:
    7990:def command_timeout_hook(cap: int) -> str:
    8095:def command_audit(plan: dict, log: Path, done: object) -> str | None:
    8169:def command_hold(
    11546:def _binds(host: str, port: int) -> bool:
    11919:    mod.factory = _Names(globals())
    11935:    mod.factory = _Names(globals())
    11952:    mod.factory = _Names(globals())
    11969:    mod.factory = _Names(globals())
    11985:    mod.factory = _Names(globals())

### Call 3

Command:
    F=plugins/factory/scripts/factory.py && sed -n 130,240p $F && echo ---- && sed -n 520,660p $F && echo ---- && sed -n 815,960p $F && echo ---- && sed -n 1300,1340p $F && echo ---- && sed -n 5015,5045p $F && echo ---- && sed -n 11900,12135p $F
Exit: 0
Output:
        mod.factory = _Names(globals())
        return mod


    evidence = _load_evidence()


    # The registry: each command declares its own parser and its adapter, beside its handler, with
    # `@command`, and `main` builds the parsers from it (`_parser()`) and runs the adapter it names, so
    # adding or changing a command never edits `main`. `HELP_ORDER` pins the order `--help` lists them
    # in; a command it doesn't name follows, in the order it registered. A copy of these is in each of
    # `sdlc.py` and `factory.py`, which never imports the other, pinned by a test.
    class UsageError(Exception):
        """A command line the parser took but an adapter refuses: `main` prints it as the parser's own
        usage error, and exits 2."""


    class Command:
    ...
    </persisted-output>

### Call 4

Command:
    S=plugins/factory/scripts && for f in $S/*.py; do echo "$f $(grep -c '^def cmd_' $f)"; done; grep -n "^def cmd_" $S/factory.py | wc -l; grep -n "git_memo" $S/*.py tests/*.py | grep -v "^$S/factory.py:5[4-9][0-9]"; wc -l tests/test_git_reads.py tests/in_process.py
Exit: 0
Output:
    tests/test_git_reads.py:417:    with factory.git_memo():
    tests/test_land.py:6123:    with factory.git_memo():
    tests/test_train.py:2740:    with factory.git_memo():
    tests/test_train.py:2764:    with factory.git_memo():
    tests/test_train.py:4202:    real, memo = factory.landing.cmd_train, factory.git_memo
    tests/test_train.py:4211:        monkeypatch.setattr(factory, "git_memo", contextlib.nullcontext)
    tests/test_train.py:4220:        monkeypatch.setattr(factory, "git_memo", memo)
    tests/test_train.py:4282:    with factory.git_memo():
    tests/test_train.py:4305:    with factory.git_memo():
    tests/test_train.py:4327:    with factory.git_memo():
    tests/test_train.py:4342:    with factory.git_memo():
    tests/test_train.py:4370:    with factory.git_memo():
    tests/test_train.py:4517:    with factory.git_memo():
    tests/test_train.py:4563:    `git_memo` stood out and once as shipped, in two scratch repos, prints the same readings and
    tests/test_train.py:4566:    real_emit, memo = factory.emit, factory.git_memo
    tests/test_train.py:4581:        monkeypatch.setattr(factory, "git_memo", opened)
    tests/test_train.py:4594:# 395 with `git_memo` stood out.
         464 tests/test_git_reads.py
         252 tests/in_process.py
         716 total

### Call 5

Command:
    cat tests/test_git_reads.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_factory_command_asks_each_read_once(tmp_path, capsys, monkeypatch) -> None:
        """385 R1: `factory.main()`, run in process from the main checkout on a read-only command
        about a change in its worktree (`verdicts 001`, which finds the change's checkout, reads the
        config and its base more than once), asks git each `keep`-class question once for a root;
        and leaves no memo once it returns."""
        root = _repo(tmp_path)
        tree = _change(root, "001-aa")
        (tree / ".sdlc" / "work" / "001-aa" / "intent.md").write_text(INTENT, "utf-8", newline="\n")
        _git(tree, "commit", "-q", "-am", "intent")
        calls = git_calls(monkeypatch, children=True)
        monkeypatch.setattr("sys.argv", ["factory.py", "verdicts", "001"])
        monkeypatch.chdir(root)
        assert factory.main() == 0, capsys.readouterr()
        assert '"next"' in capsys.readouterr().out
        kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
        twice = sorted({c for c in kept if kept.count(c) > 1})
        assert kept and twice == [], f"asked again: {twice}"
        assert factory._GIT_MEMO is None, "the memo outlived its command"

### Call 6

Command:
    grep -n "def git_calls" -A40 tests/factory_helpers.py; grep -n "RESET" -B3 -A25 tests/in_process.py | head -80; grep -n "def test_every_module_cache_is_reset_or_named" -A50 tests/test_land.py
Exit: 0
Output:
    266-    marker = factory.landing.TRAIN_RUN_ENV
    267-    want_env = {k: v for k, v in factory.landing._run_env(root).items() if k != marker}
    268-    seen: list[dict] = []
    269-
    270-    def main() -> int:
    271-        factory.take_markers()
    272-        seen.append({"argv": list(sys.argv), "cwd": Path(os.getcwd()).resolve(),
    273-                     "env": dict(os.environ), "stdin": sys.stdin.read()})  # fmt: skip
    274-        print(json.dumps({"n": len(seen)}))
    275-        if len(seen) % 2 == 0:
    276-            print("said on stderr", file=sys.stderr)
    277-        return 0
    278-
    279-    with monkeypatch.context() as m:
    280-        m.setattr(factory, "main", main)
    281-        code, found, said = factory.landing._run_one(root, ["train"], trees[0])
    282-        assert (code, found, said) == (0, {"n": 1}, '{"n": 1}\n'), "stdout when no stderr"
    283-        group = [(["gate", "001", "--land"], trees[0]), (["land", "002"], trees[1])]
    284-        results = factory.landing._run_group(root, group)
    285-        assert results == [

### Call 7

Command:
    grep -n "TRAIN_GIT_BOUND\|STEP_GIT_BOUND" tests/test_train.py | head; sed -n 4190,4240p tests/test_train.py; sed -n 4540,4640p tests/test_train.py
Exit: 0
Output:
        wrap(factory, "cmd_gate")
        readings = drive_train(factory, root, capsys, strict=True)
        assert readings[-1]["next"] == "done", readings[-1]
        assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"


    # Every git process a driven train of two starts, `train --begin` and every in-process step's and
    # `sdlc.py` call's included (385 R11): 593 on the base branch before 385, 535 with it, the bound
    # that plus 10%. Not half the base's, as R11 asked: the driver calls each step's `cmd_*` by
    # itself, never through `main()`, and every step is a process of its own asking its own
    # questions (notes.md, `## Measurements`); the person accepted this bound as built (decisions.md,
    # D1).
    TRAIN_GIT_BOUND = 588


    @needs_uv
    def test_a_driven_train_of_two_starts_few_git_processes(tmp_path, capsys, monkeypatch) -> None:
        """385 R11: `test_the_step_memos_change_no_step`'s memo-on train of two (a red tip, `aa`
        alone green, `bb` ejected), begun and driven to `done`, starts at most `TRAIN_GIT_BOUND` git
        processes, every in-process step's and `sdlc.py` call's counted."""

### Call 8

Command:
    grep -rn "def drive_train" -A60 tests/*.py | head -90; grep -n "def test_each_landing_step_opens_one_memo_for_its_call" -A50 tests/test_train.py
Exit: 0
Output:
    4517-    with factory.git_memo():
    4518-        old = _read_through_memo(root, "HEAD")
    4519-        _git(root, "commit", "--allow-empty", "-q", "-m", "moved")
    4520-        assert factory._git(root, "rev-parse", "HEAD") == old, "the memo's, as yet"
    4521-        assert factory._run_check(root, "true", True, 1).returncode == 0
    4522-        new = factory._git(root, "rev-parse", "HEAD")
    4523-    assert new == _git(root, "rev-parse", "HEAD") != old
    4524-
    4525-
    4526-@needs_uv
    4527-def test_a_landing_gate_keeps_nothing_across_its_slot_wait(tmp_path, capsys, monkeypatch) -> None:
    4528-    """326 R4: a landing's gate asks git anew once its slot is taken: no answer its memo held as it
    4529-    entered `machine_slots()` is still there when the host's check starts."""
    4530-    root, _ = _three(tmp_path, check="true")
    4531-    _begin(root, capsys)
    4532-    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "gate")
    4533-    tree, num = Path(readings[-1]["worktree"]), readings[-1]["change"].split("-")[0]
    4534-    real_slot, real_check = factory.machine_slots, factory._run_check
    4535-    entered: list[dict] = []
    4536-

### Call 9

Command:
    grep -n "Thread\|threading" plugins/factory/scripts/*.py tests/in_process.py | head -30; sed -n 6570,6600p plugins/factory/scripts/factory.py
Exit: 0
Output:
        it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
        once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
        first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
        `check`'s place when the base branch names both (`_round_command()`, 321), its attempt marked
        `Scope: round`, and the output names the `scope` (and `why`, when the round fell back to
        `check`). PASS only on exit 0, within `GATE_TIMEOUT`, with
        the tree as it found it. Writes only that file, its copy of the output holding no path of
        this machine's (`_placeholders()`): the record is committed with the change. With `land`,
        git's answers are kept for this call alone (`git_memo()`, 326)."""
        with git_memo() if land else nullcontext():
            return _gate_step(root, ident, land, build)


    @command(
        "gate",
        "run the base branch's gate on the newest build",
        arg("id"),
        arg("--land", action="store_true", help="on the change as a landing rebased it"),
        arg("--build", action="store_true", help="with --land: [commands] build, at a train's tip"),
    )

### Call 10

Command:
    sed -n 660,730p plugins/factory/scripts/autopilot.py; sed -n 1555,1600p plugins/factory/scripts/autopilot.py; sed -n 1,42p tests/in_process.py; sed -n 150,232p tests/in_process.py
Exit: 0
Output:
        _sdlc.__wrapped__ = real
        return _sdlc


    def _step(factory, sdlc, main: Path, argv: list[str], cwd: Path) -> tuple[int, str, str]:
        env = factory.landing._run_env(main)
        script = str(factory.FACTORY_SCRIPT)
        with _as_a_child(factory, sdlc, [script, *argv], cwd, env, step=True) as (out, err):
            code = _exit(factory.main)
        return code, out.getvalue(), err.getvalue()


    def step_stand_ins(factory, sdlc):
        """`landing._run_one()` and `landing._run_group()` run in-process, through `factory.main()`
        under `landing._run_env(main)`, in the loop's own shapes (R3). A group's members run one
        after another: the working directory and the streams are the process's own."""

        def _run_one(main: Path, argv: list[str], cwd: Path):
            code, out, err = _step(factory, sdlc, main, argv, cwd)

### Call 11

Command:
    grep -n "run_step\|_GIT_MEMO" tests/test_autopilot.py | head -20; sed -n 985,1010p tests/test_autopilot.py
Exit: 0
Output:
        _begin(root, capsys)
        real, seen = ap.write_state, []

        def write_state(main: Path, state: dict) -> None:
            seen.append(factory._GIT_MEMO is None)
            real(main, state)

        monkeypatch.setattr(ap, "write_state", write_state)
        with factory.git_memo():
            outer = factory._GIT_MEMO
            assert factory._git(root, "rev-parse", "HEAD")
            code, out = _loop(root, capsys)
            assert factory._GIT_MEMO is outer and outer == {}, "the outer memo, back and emptied"
        assert code == 0, out
        assert seen and all(seen), f"the loop wrote its state with a memo open: {seen}"


    def test_a_change_waits_for_what_it_depends_on(tmp_path, capsys, monkeypatch) -> None:
        """R13: a change waits at `stage: plan` while what it depends on has no `Close` commit, and
        the summary says on what: here its dependency is held, so it never builds."""

### Call 12

Command:
    grep -n "^def cmd_\|^def git_memo\|^def memo" plugins/factory/scripts/factory.py | head -3; grep -rn "\"_base\"\|'_base'\|\"_slot_dir\"\|\"_base_factory\"\|factory, \"_git\"\|__code__\|__defaults__\|signature(" tests/*.py | head -40
Exit: 0
Output:
    553:def git_memo():
    574:def git_memo_off():
    1810:def cmd_config(root: Path) -> int:
    tests/test_autopilot.py:2486:        assert "goal" not in inspect.signature(fn).parameters, fn.__name__
    tests/test_bugs.py:111:    assert len(inspect.signature(sdlc._inbox_commit).parameters) <= 4
    tests/test_land.py:4083:        factory, "_git", lambda r, *a: None if a[:1] == ("merge-base",) else real(r, *a)
    tests/test_machine.py:1906:    monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
    tests/test_machine.py:2036:        monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
    tests/test_prompts.py:97:        mp.setattr(factory, "_base", lambda root: "main")
    tests/test_prompts.py:101:        mp.setattr(factory, "_git", self._git)
    tests/test_retro.py:6193:    params = inspect.signature(sdlc.retro.render_report).parameters

### Call 13

Command:
    sed -n 70,140p tests/test_prompts.py; sed -n 2475,2490p tests/test_autopilot.py
Exit: 0
Output:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

        def task(self, state: dict, task: str, role: str, decided: str | None = None, **kw) -> str:
            goal, why = ap.resolve_goal(arg, GOAL_DIRECTION, GOAL_ITEMS)
            assert why is None, (arg, why)
            assert goal["scope"] == scope, (arg, goal["scope"])
            got = [i["id"] for i in ap.candidates(GOAL_ITEMS, bounds, None, goal)]
            assert set(got) <= set(every) and got == [i for i in every if i in got], arg
            if scope is not None:
                assert set(got) == set(scope) & set(every), arg
        themed = ap.bounds_of(None, ["drafts"], 5, 1, None)
        goal = ap.resolve_goal("theme:logs", GOAL_DIRECTION, GOAL_ITEMS)[0]
        assert ap.candidates(GOAL_ITEMS, themed, None, goal) == [], "the bounds still apply"
        for fn in (ap.autopilot_config, ap.hold_causes, ap._default_guards):
            assert "goal" not in inspect.signature(fn).parameters, fn.__name__


    def test_the_preview_proposes_a_goal_when_none_is_stated() -> None:
        """R4: the first open milestone, in the doc's order, with a candidate within the bounds; else

### Call 14

Command:
    F=plugins/factory/scripts/factory.py && grep -n "^def cmd_verdicts" -A25 $F; grep -n "^def change_root" -A12 $F; grep -n "^def cmd_" plugins/factory/scripts/*.py | awk -F: '{print $1":"$2":"$3}' | sed 's/plugins\/factory\/scripts\///' | tr '\n' ' '
Exit: 0
Output:
    3956-      stops nothing: it waits for the landing.
    3957-    - `approve`: carry what's unresolved to notes.md and run the approver; `exhausted` when the
    3958-      rounds ran out with changes kept or the run stopped early, and the approver must escalate.
    3959-    - `decide`: a blocking decision in `decisions.md` is waiting for the person (`pending`).
    3960-    - `move`: the person answered `moving`, a blocking decision, `move R<n> to Verification`, on
    3961-      a Tier 2 change: run `move`.
    774:def change_root(root: Path, ident: str) -> Path:
    775-    """The checkout a command about change `ident` works in: this one when it is on the change's
    776-    branch, else the change's own worktree, so the supervisor, a session in the main checkout,
    777-    runs every step there. Unchanged when the change has no worktree: `find_change` refuses it."""
    778-    if names_change(current_branch(root), ident):
    779-        return root
    780-    trees = [p for p in _all_checkouts(root) if names_change(current_branch(p), ident)]
    781-    return trees[0] if trees else root
    782-
    783-
    784-def current_branch(root: Path) -> str:
    785-    """The branch `root` has out, or, mid-rebase, the one being rebased, which git keeps in
    786-    `rebase-merge/head-name` while HEAD is detached: a landing's conflict is still its change's."""
    autopilot.py:1918:def cmd_autopilot( factory.py:1810:def cmd_config(root factory.py:2158:def cmd_start(root factory.py:3278:def cmd_decisions(root factory.py:3520:def cmd_ask(root factory.py:3643:def cmd_answer(root factory.py:3936:def cmd_

### Call 15

Command:
    L=plugins/factory/scripts/landing.py && sed -n 2040,2053p $L; echo ---; sed -n 2384,2403p $L; echo ---; sed -n 3011,3060p $L; echo ---; sed -n 4437,4460p $L
Exit: 0
Output:
        `factory.py accept`, after the gate; a train's reading adds whether they're cleared to run
        unattended, `checks_clearance()`),
        `review` for the `missing` reviewers (behaviour alone after a clean rebase, every reviewer at
        the run's depth after a resolved conflict or a fix the person asked for, `fixed`), `arbitrate`
        when one asks for changes, `pass` when none is kept, `mend` when every problem is one the
        agent that wrote it can answer again (a behaviour check's evidence the script can't accept,
        a reply with no verdict read, its lines disagreeing or none at all (301), the arbiter's
        unread answers), with the roles in `mend`, each once a landing round (`land_mended()`),
        `reask` once a role's mend is used, with the roles to ask afresh in `reask`, each once a
        landing round (`land_reasked()`, 264), or `stop`, with why: a red gate or check, a kept
        change, a mendable problem beside one of those, or one still there after its mend and its
        reask, which names `/sdlc:ship`.
        It writes nothing but with `record`, which the land skill passes: then a `stop` is written to
        `runs/land-step.md` with its problems, for the board. git's answers are kept for this call
        alone (`factory.git_memo()`, 326)."""
        with factory.git_memo():
            return _land_verdicts_step(root, ident, record)


    def _land_verdicts_step(root: Path, ident: str, record: bool) -> int:

### Call 16

Command:
    cp tests/test_train.py /tmp/388-test_train.bak && python3 - <<'EOF'
    import re,pathlib
    p=pathlib.Path("tests/test_train.py"); t=p.read_text()
    t=t.replace("STEP_GIT_BOUND = 175","STEP_GIT_BOUND = 0").replace("TRAIN_GIT_BOUND = 588","TRAIN_GIT_BOUND = 0")
    p.write_text(t)
    EOF
    echo "SDLC_CPUS=$SDLC_CPUS"; uv run --group dev pytest -q tests/test_train.py -k "test_a_driven_train_of_two_starts_few_git_processes or test_a_driven_trains_steps_read_git_within_their_bound" -n 2 2>&1 | grep -E "git (calls|processes)|passed|failed"; cp /tmp/388-test_train.bak tests/test_train.py && git diff --stat tests/test_train.py
Exit: 0
Output:
    SDLC_CPUS=1
    >       assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    E       AssertionError: 527 git processes
            """326 R6: the git calls `land`, `gate --land` and `land --close` start in process over a
    >       assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    E       AssertionError: 146 git calls in 7 steps
    2 failed in 41.70s

### Call 17

Command:
    F=plugins/factory/scripts/factory.py && grep -n "^def _gate_step" $F && sed -n "$(grep -n '^def _gate_step' $F | cut -d: -f1),+90p" $F
Exit: 0
Output:
                except OSError as e:
                    code, output, exit_text = None, f"didn't run: {e}", "didn't run"
                seconds = round(time.monotonic() - start, 1)
                after = _tree_hashes(root, base)
        except SlotWaitExpired as e:
            # The check never ran, so it changed nothing.
            before = after = {}
            busy = dict(MEMORY_BUSY if isinstance(e, MemoryWaitExpired) else SLOT_BUSY)
        else:
            busy = parking.busy_of(code, output, cfg, root)
        changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
        # Busy only with the tree as the check found it: a check that edited the change and answered
        # busy is a failed attempt, or the next attempt's snapshot would take the edit in unseen.
        if busy and not changed:
            return parking._gate_busy(root, folder, n, busy, cfg, land)
        verdict = "PASS" if code == 0 and not changed else "FAIL"
        # Checked again after the slot wait and the run, before the earlier record is read: one
        # rewritten by hand meanwhile would be vouched along with this attempt.
        if why := _unvouched_refusal(root, folder, path):
            why = why.replace("nothing was run", "this attempt was not recorded")

### Call 18

Command:
    sed -n 4526,4560p tests/test_train.py && grep -n "^def _three" -A30 tests/test_train.py | head -45 && grep -n "^def _run\b\|^def _run(" -A12 tests/train_driver.py tests/test_train.py | head -20
Exit: 0
Output:
    tests/train_driver.py:28:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    tests/train_driver.py-29-    capsys.readouterr()
    tests/train_driver.py-30-    code = fn(*args, **kwargs)
    tests/train_driver.py-31-    return code, json.loads(capsys.readouterr().out)
    tests/train_driver.py-32-
    tests/train_driver.py-33-
    tests/train_driver.py-34-def folder_of(tree: Path) -> Path:
    tests/train_driver.py-35-    return tree / ".sdlc" / "work" / tree.name
    tests/train_driver.py-36-
    tests/train_driver.py-37-
    tests/train_driver.py-38-def verdict(factory, role: str, says: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    tests/train_driver.py-39-    """A reviewer's reply: its verdict, its changes, and `## Evidence` for a role that runs the
    tests/train_driver.py-40-    change."""
    tests/test_train.py:87:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    tests/test_train.py-88-    capsys.readouterr()
    tests/test_train.py-89-    code = fn(*args, **kwargs)
    tests/test_train.py-90-    return code, json.loads(capsys.readouterr().out)
    tests/test_train.py-91-
    tests/test_train.py-92-
    tests/test_train.py-93-# ---------------------------------------------------------------- close's lock (R12–R15)

### Call 19

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    # ---------------------------------------------------------------- a direct call's memo (388)


    def _command_functions() -> dict[str, object]:
        """Every `cmd_*` reachable as `factory.cmd_*` or `factory.<module>.cmd_*`, a module being one
        the factory loads by path and binds (`factory` set to its `_Names`), by that dotted name."""
        found = {f"factory.{n}": f for n, f in vars(factory).items() if n.startswith("cmd_")}
        for owner, mod in vars(factory).items():
            if isinstance(mod, types.ModuleType) and isinstance(
                getattr(mod, "factory", None), factory._Names
            ):
                found |= {f"factory.{owner}.{n}": f for n, f in vars(mod).items() if n.startswith("cmd_")}
        return {name: fn for name, fn in found.items() if callable(fn)}


    @pytest.mark.portable
    def test_every_command_function_opens_the_memo() -> None:
        """388 R1: every command function, `factory.py`'s and each loaded module's, carries the mark
        `memo_call` sets, so a `cmd_*` added later without it fails here."""
        found = _command_functions()
        for module in ("landing", "autopilot", "holding", "parking"):
            assert any(n.startswith(f"factory.{module}.cmd_") for n in found), module
        assert len(found) >= 48, sorted(found)
        bare = sorted(n for n, fn in found.items() if not getattr(fn, "_memo_call", False))
        assert bare == [], f"a command function that opens no memo: {bare}"


    @pytest.mark.portable
    def test_a_command_called_directly_asks_each_read_once(tmp_path, capsys, monkeypatch) -> None:
        """388 R2: `cmd_verdicts()` called directly, with no `main()`, from the main checkout on a
        change in its worktree, asks git each `keep`-class question once for a root; and leaves no
        memo once it returns."""
        root = _repo(tmp_path)
        tree = _change(root, "001-aa")
        (tree / ".sdlc" / "work" / "001-aa" / "intent.md").write_text(INTENT, "utf-8", newline="\n")
        _git(tree, "commit", "-q", "-am", "intent")
        monkeypatch.chdir(root)
        calls = git_calls(monkeypatch, children=True)
        assert factory.cmd_verdicts(root, "001", None) == 0, capsys.readouterr()
        assert '"next"' in capsys.readouterr().out
        kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
        twice = sorted({c for c in kept if kept.count(c) > 1})
        assert kept and twice == [], f"asked again: {twice}"
        assert factory._GIT_MEMO is None, "the memo outlived its command"


    @pytest.mark.portable
    def test_a_command_memo_nests_and_ends_with_its_call(tmp_path) -> None:
        """388 R3: a command called inside an open memo shares it and leaves it open; one that raises
        leaves no memo it opened; one called inside `git_memo_off()` opens its own, which ends with
        the call, so the loops keep nothing across steps."""
        root = _repo(tmp_path)
        seen: list[object] = []

        @factory.memo_call
        def command(fail: bool = False) -> int:
            seen.append(factory._GIT_MEMO)
            factory._git(root, "rev-parse", "HEAD")
            if fail:
                raise RuntimeError("the command failed")
            return 0

        with factory.git_memo():
            outer = factory._GIT_MEMO
            assert command() == 0
            assert seen[-1] is outer and factory._GIT_MEMO is outer and outer, "the outer, shared"
        assert factory._GIT_MEMO is None
        with pytest.raises(RuntimeError, match="the command failed"):
            command(fail=True)
        assert seen[-1] is not None and factory._GIT_MEMO is None, "a raising call's memo outlived it"
        with factory.git_memo():
            outer = factory._GIT_MEMO
            with factory.git_memo_off():
                assert command() == 0
                assert seen[-1] is not None and seen[-1] is not outer, "its own, inside the loop"
                assert factory._GIT_MEMO is None, "the step's memo outlived it in the loop"
            assert factory._GIT_MEMO is outer


    @pytest.mark.portable
    def test_a_write_inside_a_command_memo_is_seen(tmp_path) -> None:
        """388 R4: a function wrapped as the commands are reads a branch tip, commits through
        `factory._git`, and reads again: the second read is git's new tip, never the memo's."""
        root = _repo(tmp_path)

        @factory.memo_call
        def command() -> tuple[str, str]:
            old = factory._git(root, "rev-parse", "main")
            assert factory._GIT_MEMO, "the read is kept"
            factory._git(root, "commit", "-q", "--allow-empty", "-m", "a write inside")
            return old, factory._git(root, "rev-parse", "main")

        old, new = command()
        assert new == _git(root, "rev-parse", "main") != old


    def _toml(root: Path, text: str) -> None:
        (root / ".sdlc" / "factory.toml").write_text(text, encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "factory.toml")


    @pytest.mark.portable
    def test_the_base_factory_is_read_once_a_commit(tmp_path, monkeypatch) -> None:
        """388 R5: with no memo open, `_base_factory()` called three times starts one `show` for the
        base's tip; each call gets a dict of its own; and after a commit to the base branch that
        changes `factory.toml`, the next call returns the new table. A base with no file is kept as
        none."""
        root = _repo(tmp_path)
        calls = git_calls(monkeypatch)
        assert [factory._base_factory(root) for _ in range(3)] == [{}, {}, {}]
        assert len(_counted(calls, "show")) == 1, calls
        _toml(root, 'mode = "auto"\n')
        del calls[:]
        first = factory._base_factory(root)
        assert first == {"mode": "auto"}
        first["mode"] = "changed by a caller"
        assert factory._base_factory(root) == factory._base_factory(root) == {"mode": "auto"}
        assert len(_counted(calls, "show")) == 1, calls
        _toml(root, 'mode = "default"\n')
        assert factory._base_factory(root) == {"mode": "default"}, "the old table, after a move"


    @pytest.mark.portable
    def test_a_worker_thread_never_opens_or_reads_the_memo(tmp_path) -> None:
        """388 R7: on a thread other than the main one, `load_config()` and a function wrapped as the
        commands are open no memo, leave the main thread's in place, never get its kept answer and
        add nothing to it."""
        root = _repo(tmp_path)
        key = (str(root), "text", ("rev-parse", "main"))
        seen: dict[str, object] = {}

        @factory.memo_call
        def command() -> str | None:
            seen["inside"] = factory._GIT_MEMO
            return factory._git(root, "rev-parse", "main")

        def work() -> None:
            seen["config"] = factory.load_config(root)
            seen["tip"] = command()

        with factory.git_memo():
            memo = factory._GIT_MEMO
            memo[key] = (0, "the main thread's kept answer\n")
            before = dict(memo)
            worker = threading.Thread(target=work)
            worker.start()
            worker.join()
            assert factory._GIT_MEMO is memo and seen["inside"] is memo, "the memo was replaced"
            assert memo == before, f"the worker added to the memo: {set(memo) - set(before)}"
        assert seen["tip"] == _git(root, "rev-parse", "main"), "the main thread's answer"
        assert "config" in seen
    EOF
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_git_reads.py"); t=p.read_text()
    t=t.replace("import os\nimport subprocess\n","import os\nimport subprocess\nimport threading\nimport types\n",1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_git_reads.py -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
            seen: dict[str, object] = {}

    >       @factory.memo_call
             ^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_git_reads' has no attribute 'memo_call'

    tests/test_git_reads.py:601: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_every_command_function_opens_the_memo - ...
    FAILED tests/test_git_reads.py::test_a_command_called_directly_asks_each_read_once
    FAILED tests/test_git_reads.py::test_a_command_memo_nests_and_ends_with_its_call
    FAILED tests/test_git_reads.py::test_a_write_inside_a_command_memo_is_seen - ...
    FAILED tests/test_git_reads.py::test_the_base_factory_is_read_once_a_commit
    FAILED tests/test_git_reads.py::test_a_worker_thread_never_opens_or_reads_the_memo
    6 failed, 9 passed in 4.62s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_git_reads.py -k "directly or base_factory" 2>&1 | grep -E "^E " | head -12
Exit: 0
Output:
    E       AssertionError: CaptureResult(out='{
    E           "refusals": [
    E             "run it from change 001\'s own worktree, or from the main checkout once /sd...ent has made one: this checkout is on \'main\', and no worktree has that change\'s NNN-slug branch"
    E           ]
    E         }
    E         ', err='')
    E       assert 1 == 0
    E        +  where 1 = <function cmd_verdicts at 0x1091f6fc0>(PosixPath('<tmp>/pytest-of-<user>/pytest-1136/test_a_command_called_directly0/repo'), '001', None)
    E        +    where <function cmd_verdicts at 0x1091f6fc0> = factory.cmd_verdicts
    E       AssertionError: [('-C', '<tmp>/pytest-of-<user>/pytest-1136/test_the_base_factor...n/T/pytest-of-<user>/pytest-1136/test_the_base_factory_is_read_0/repo', 'rev-parse', '--veri
    E       assert 3 == 1
    E        +  where 3 = len([('-C', '<tmp>/pytest-of-<user>/pytest-1136/test_the_base_factor...2pjm0000gn/T/pytest-of-<user>/pytest-1136/test_the_base_factory_is_read_0/repo', 'show', '

### Call 21

Command:
    uv run --group dev pytest -q tests/test_git_reads.py -k "directly" 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E       AssertionError: asked again: [('-C', '<tmp>/pytest-of-<user>/pytest-1137/test_a_command_called_directly0/repo/.claude/worktrees/001-aa', 'rev-parse', '--verify', '-q', 'main'), (
    E       assert ([('-C', '<tmp>/pytest-of-<user>/pytest-1137/test_a_command_calle...don/pytest-1137/test_a_command_called_directly0/repo/.claude/worktrees/001-aa', 'show', 'main:.sdlc/con
    E
    E         Left contains 2 more items, first extra item: ('-C', '<tmp>/pytest-of-<user>/pytest-1137/test_a_command_called_directly0/repo/.claude/worktrees/001-aa', 'rev-parse', '--verify'
    E         Use -v to get more diff)

### Call 22

Command:
    sed -n 1,130p plugins/factory/scripts/factory.py | grep -n "^import\|^from"
Exit: 0
Output:
    111:import importlib.util
    112:import json
    113:import ntpath
    114:import os
    115:import posixpath
    116:import re
    117:import shlex
    118:import shutil
    119:import socket
    120:import stat
    121:import subprocess
    122:import sys
    123:import tempfile
    124:import time
    125:import tomllib
    126:import uuid
    127:from collections.abc import Iterator
    128:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    129:from datetime import UTC, date, datetime
    130:from pathlib import Path, PurePosixPath, PureWindowsPath

### Call 23

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:60]
        t=t.replace(old,new)
    rep("import fnmatch\nimport getpass\n","import fnmatch\nimport functools\nimport getpass\n")
    rep("import tempfile\nimport time\n","import tempfile\nimport threading\nimport time\n")
    rep('''@contextmanager
    def git_memo():
        """A memo of git's answers for one question's span (310): opened by `main()` for a whole
        command (385 R1), and, for a call made without `main()` (a test's), by `landing.cmd_train()`'s
        plain reading, by one `load_config()` call, and by each landing step for its own call (326):
        `landing.cmd_land()`, `cmd_gate()` with `land`, `landing.cmd_land_verdicts()` and
        `landing.cmd_land_close()`. Emptied on its way out, an exception included, so nothing
        outlives the call that opened it, and at every boundary it can't see across
        (`_git_forget()`). Opened again inside one already open, it is the same memo; closed for a
        span by `git_memo_off()`."""
        global _GIT_MEMO
        if _GIT_MEMO is not None:
            yield
            return
    ''','''def _main_thread() -> bool:
        """Whether this is the process's main thread, the only one the memo serves (388 R7)."""
        return threading.current_thread() is threading.main_thread()


    @contextmanager
    def git_memo():
        """A memo of git's answers for one question's span (310): opened by `main()` for a whole
        command (385 R1), and, for a call made without `main()` (a test's, the train driver's, a
        host's in-process caller), by every command function for its own call (`memo_call`, 388 R1)
        and by one `load_config()` call. Emptied on its way out, an exception included, so nothing
        outlives the call that opened it, and at every boundary it can't see across
        (`_git_forget()`). Opened again inside one already open, it is the same memo; closed for a
        span by `git_memo_off()`. On any thread but the main one it opens nothing and leaves the
        memo as it is (388 R7): autopilot's workers would otherwise share one dict."""
        global _GIT_MEMO
        if _GIT_MEMO is not None or not _main_thread():
            yield
            return
    ''')
    rep('''def git_memo_off():''','''def memo_call(fn):
        """`fn` run under `git_memo()` for each call (388 R1): every command function carries it,
        `factory.py`'s as a decorator and each loaded module's by `_memo_commands()` as it is bound,
        so a call made without `main()` asks each read once, and inside `main()`'s memo it is the
        same one. `git_memo` is this module's global, read as the call starts, so a test's stand-in
        reaches it. The wrapper is marked `_memo_call`, which `tests/test_git_reads.py` checks every
        command function for."""

        @functools.wraps(fn)
        def call(*args, **kwargs):
            with globals()["git_memo"]():
                return fn(*args, **kwargs)

        call._memo_call = True
        return call


    def _memo_commands(mod) -> None:
        """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
        it can't name `factory` while it is defined. Its own calls by bare name reach the wrapped one,
        and nest into the same memo."""
        for name, fn in list(vars(mod).items()):
            if name.startswith("cmd_") and callable(fn) and not getattr(fn, "_memo_call", False):
                setattr(mod, name, memo_call(fn))


    _memo_commands(evidence)  # loaded before `memo_call` was defined


    @contextmanager
    def git_memo_off():''')
    rep('''    the memo before it runs. With no memo open, git runs every time."""
        args = tuple(args)
        cls = _git_class(args) if _GIT_MEMO is not None else "pass"
        key = (str(root), kind, args)
        if cls == "keep" and _GIT_MEMO is not None and key in _GIT_MEMO:
            return _GIT_MEMO[key]''','''    the memo before it runs. With no memo open, git runs every time; and on any thread but the
        main one a read is neither served from the memo nor kept in it, though a write still empties
        it (388 R7)."""
        args = tuple(args)
        memo = _GIT_MEMO if _main_thread() else None
        cls = _git_class(args) if _GIT_MEMO is not None else "pass"
        key = (str(root), kind, args)
        if cls == "keep" and memo is not None and key in memo:
            return memo[key]''')
    rep('''    if cls == "keep" and _GIT_MEMO is not None:
            _GIT_MEMO[key] = answer
        return answer''','''    if cls == "keep" and memo is not None:
            memo[key] = answer
        return answer''')
    # binders
    import re
    n_before=t.count("    mod.factory = _Names(globals())\n    return mod\n")
    t=t.replace("    mod.factory = _Names(globals())\n    return mod\n","    mod.factory = _Names(globals())\n    _memo_commands(mod)\n    return mod\n")
    # evidence binder is before memo_call: undo for it
    rep('''    spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        _memo_commands(mod)
        return mod


    evidence = _load_evidence()''','''    spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        return mod


    evidence = _load_evidence()''')
    print(n_before)
    # decorate factory's own cmd_*
    t, k = re.subn(r"^def cmd_", "@memo_call\ndef cmd_", t, flags=re.M)
    print(k)
    p.write_text(t)
    EOF
    grep -n "^@memo_call" -B2 plugins/factory/scripts/factory.py | grep -v "memo_call\|^--$\|^[0-9]*-$" | head
Exit: 0
Output:
    6
    36

### Call 24

Command:
    python3 - <<'EOF'
    import pathlib
    def edit(path, pairs):
        p=pathlib.Path(path); t=p.read_text()
        for old,new in pairs:
            assert t.count(old)==1, (path, old[:70])
            t=t.replace(old,new)
        p.write_text(t)
    edit("plugins/factory/scripts/factory.py", [
    ('''    this machine's (`_placeholders()`): the record is committed with the change. With `land`,
        git's answers are kept for this call alone (`git_memo()`, 326)."""
        with git_memo() if land else nullcontext():
            return _gate_step(root, ident, land, build)''','''    this machine's (`_placeholders()`): the record is committed with the change. git's answers
        are kept for this call alone (`memo_call`, 326, 388 R8), emptied once its slot is taken."""
        return _gate_step(root, ident, land, build)'''),
    ('''    """`cmd_gate()`'s body, under the memo it opens for a landing's gate."""''',
     '''    """`cmd_gate()`'s body, under its command's memo (`memo_call`)."""'''),
    ])
    edit("plugins/factory/scripts/landing.py", [
    ('''    written. Or `refused`, with why. git's answers are kept for this call alone
        (`factory.git_memo()`, 326)."""
        with factory.git_memo():
            return _land_step(root, ident, by)''','''    written. Or `refused`, with why. git's answers are kept for this call alone
        (`factory.memo_call`, bound to every command here, 326, 388 R1)."""
        return _land_step(root, ident, by)'''),
    ('''    the person began, is recorded as theirs first (`_relanded_by_person()`, 311 D2). git's
        answers are kept for this call alone (`factory.git_memo()`, 326)."""
        with factory.git_memo():
            return _land_close_step(root, ident)''','''    the person began, is recorded as theirs first (`_relanded_by_person()`, 311 D2). git's
        answers are kept for this call alone (`factory.memo_call`, 326, 388 R1)."""
        return _land_close_step(root, ident)'''),
    ('''    writing nothing, but in the loop's own children (`TRAIN_RUN_ENV`). A plain reading keeps
        git's answers for itself alone (`factory.git_memo()`, 310): each fact asked once, nothing kept
        past its return."""
        if begin or eject or stop or run or cancel:
            return _train_command(root, begin, by, eject, stop, run, cancel, fix, impacts)
        with factory.git_memo():
            return _train_command(root)''','''    writing nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's
        answers for itself alone (`factory.memo_call`, 310, 388 R1): each fact asked once, nothing
        kept past its return, and `--run`'s loop none at all (`factory.git_memo_off()`)."""
        return _train_command(root, begin, by, eject, stop, run, cancel, fix, impacts)'''),
    ('''    `runs/land-step.md` with its problems, for the board. git's answers are kept for this call
        alone (`factory.git_memo()`, 326)."""
        with factory.git_memo():
            return _land_verdicts_step(root, ident, record)''','''    `runs/land-step.md` with its problems, for the board. git's answers are kept for this call
        alone (`factory.memo_call`, 326, 388 R1)."""
        return _land_verdicts_step(root, ident, record)'''),
    ])
    EOF
    grep -n "nullcontext" plugins/factory/scripts/factory.py | head; grep -n "for this call alone\|plain reading\b" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    130:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    9273:                    else nullcontext()
    plugins/factory/scripts/factory.py:6640:    are kept for this call alone (`memo_call`, 326, 388 R8), emptied once its slot is taken."""
    plugins/factory/scripts/landing.py:2048:    written. Or `refused`, with why. git's answers are kept for this call alone
    plugins/factory/scripts/landing.py:2398:    answers are kept for this call alone (`factory.memo_call`, 326, 388 R1)."""
    plugins/factory/scripts/landing.py:3039:    runs, `--run`, `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`,

### Call 25

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:60]
        t=t.replace(old,new)
    rep('''def _base_factory(root: Path) -> dict:
        """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is
        set where the change can't edit it. Empty when there is none, or it won't parse."""
        base = _base(root)
        if not base:
            return {}
        try:
            return tomllib.loads(_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") or "")
        except tomllib.TOMLDecodeError:
            return {}
    ''','''# The base branch's `factory.toml` as text, or None where its commit has none, by `(common dir,
    # commit id, path)` (388 R5): a commit id names fixed content, so this is never stale, and the
    # common dir keeps one repo's entry from answering another's read.
    _BASE_FILES: dict[tuple[Path, str, str], str | None] = {}


    def _base_factory(root: Path) -> dict:
        """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is
        set where the change can't edit it. Empty when there is none, or it won't parse. Read at the
        base's tip commit (`_base_tip()`), once a commit a process (`_BASE_FILES`), and parsed on
        every call, so no caller shares a dict; a moved base is a new commit id, read anew."""
        base, tip = _base_tip(root)
        if not base:
            return {}
        common = _slot_dir(root)
        key = (common, tip, CONFIG_FILE.as_posix()) if common and tip else None
        if key is not None and key in _BASE_FILES:
            text = _BASE_FILES[key]
        else:
            text = _git(root, "show", f"{tip or base}:{CONFIG_FILE.as_posix()}")
            if key is not None:
                _BASE_FILES[key] = text
        try:
            return tomllib.loads(text or "")
        except tomllib.TOMLDecodeError:
            return {}
    ''')
    rep('''def _base(root: Path) -> str | None:
        """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`
        (`main_checkout()`), never a change's worktree's, which would let a change pick whose policy
        governs it (367); else `main` when it exists. None when neither is a branch here."""
        try:''','''def _base(root: Path) -> str | None:
        """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`
        (`main_checkout()`), never a change's worktree's, which would let a change pick whose policy
        governs it (367); else `main` when it exists. None when neither is a branch here."""
        return _base_tip(root)[0]


    def _base_tip(root: Path) -> tuple[str | None, str | None]:
        """`_base()`'s branch and its tip's commit id, which the same `rev-parse --verify` prints
        (388 R5); `(None, None)` when there is no base branch."""
        try:''')
    rep('''    for ref in (named, "main"):
            if isinstance(ref, str) and ref and _git(root, "rev-parse", "--verify", "-q", ref):
                return ref
        return None
    ''','''    for ref in (named, "main"):
            if isinstance(ref, str) and ref and (tip := _git(root, "rev-parse", "--verify", "-q", ref)):
                return ref, tip
        return None, None
    ''')
    p.write_text(t)
    p=pathlib.Path("tests/in_process.py"); t=p.read_text()
    rep('''    ("factory", "_MAIN_CHECKOUTS"),\n''','''    ("factory", "_MAIN_CHECKOUTS"),\n    ("factory", "_BASE_FILES"),\n''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | tail -8
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_a_factory_command_asks_each_read_once - ...
    FAILED tests/test_git_reads.py::test_every_command_function_opens_the_memo - ...
    FAILED tests/test_git_reads.py::test_a_command_called_directly_asks_each_read_once
    FAILED tests/test_git_reads.py::test_a_command_memo_nests_and_ends_with_its_call
    FAILED tests/test_git_reads.py::test_a_write_inside_a_command_memo_is_seen - ...
    FAILED tests/test_git_reads.py::test_a_worker_thread_never_opens_or_reads_the_memo
    6 failed, 9 passed, 1 warning in 4.18s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_git_reads.py -x 2>&1 | grep -E "^E |Error|warning" | head -12
Exit: 0
Output:
    E       TypeError: ContextDecorator.__call__() takes 2 positional arguments but 5 were given
    <path-to-clone>/.claude/worktrees/388-memo-reach/plugins/factory/scripts/factory.py:4108: TypeError

### Call 27

Command:
    sed -n 4100,4110p plugins/factory/scripts/factory.py; grep -n "^memo_call\|memo_call =" plugins/factory/scripts/factory.py
Exit: 0
Output:
        "the review rounds, the decision, the next step",
        arg("id"),
        arg("--head", help="HEAD as `start` printed it; a move is a stop"),
        arg(
            "--record", action="store_true", help=f"write a stop to {STOPPED.as_posix()}, or remove it"
        ),
    )
    def cli_verdicts(root: Path, args) -> int:
        return cmd_verdicts(root, args.id, args.head, args.record)


    594:    call._memo_call = True

### Call 28

Command:
    sed -n 575,600p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def memo_call(fn):
        """`fn` run under `git_memo()` for each call (388 R1): every command function carries it,
        `factory.py`'s as a decorator and each loaded module's by `_memo_commands()` as it is bound,
        so a call made without `main()` asks each read once, and inside `main()`'s memo it is the
        same one. `git_memo` is this module's global, read as the call starts, so a test's stand-in
        reaches it. The wrapper is marked `_memo_call`, which `tests/test_git_reads.py` checks every
        command function for."""

        @functools.wraps(fn)
        def call(*args, **kwargs):
            with globals()["git_memo"]():
                return fn(*args, **kwargs)

        call._memo_call = True
        return call


    def _memo_commands(mod) -> None:
        """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
        it can't name `factory` while it is defined. Its own calls by bare name reach the wrapped one,

### Call 29

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    old='''@contextmanager
    def memo_call(fn):'''
    assert t.count(old)==1
    t=t.replace(old,"def memo_call(fn):")
    old='''_memo_commands(evidence)  # loaded before `memo_call` was defined


    @contextmanager
    def git_memo_off():'''
    assert t.count(old)==1
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | tail -4
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 4.18s

### Call 30

Command:
    sed -n 250,262p tests/test_land.py
Exit: 0
Output:
        # 388 R6: the base branch's `factory.toml`, kept by commit.
        factory._BASE_FILES[(Path("/nowhere"), "0" * 40, "f")] = "mode = 'auto'"
        seeded.append((factory, "_BASE_FILES"))
        in_process.sdlc_stand_in(factory, sdlc)(["config"], ROOT)
        assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
        kept = [name for module, name in seeded if Path("/nowhere") in getattr(module, name)]
        assert kept == [], f"an in-process call kept {kept}"


    def test_an_in_process_step_answers_in_the_loops_shapes(tmp_path, monkeypatch) -> None:
        """349 R3: `_run_one` answers `(exit, JSON, stderr or stdout)`; `_run_group` one
        `{argv, code, said, out}` a member, in the group's order, argparse's refusal exit 2 among
        them, as the processes would. Each step gets `[FACTORY_SCRIPT, *argv]`, its own working

### Call 31

Command:
    cp tests/in_process.py /tmp/388-ip.bak && python3 -c "
    import pathlib;p=pathlib.Path('tests/in_process.py');t=p.read_text();p.write_text(t.replace('    (\"factory\", \"_BASE_FILES\"),\n',''))" && uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named 2>&1 | grep -E "^E .*(kept|reset)|passed|failed" | head -3; cp /tmp/388-ip.bak tests/in_process.py && uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named 2>&1 | tail -1
Exit: 0
Output:
    E       AssertionError: reset it in in_process.RESET, or name why not in EXEMPT
    1 failed in 1.20s
    1 passed in 1.02s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_train.py -k "memo or git or slot_wait" tests/test_prompts.py 2>&1 | tail -8
Exit: 0
Output:
    ................................                                         [100%]
    32 passed, 335 deselected in 67.59s (0:01:07)

### Call 33

Command:
    F=plugins/factory/scripts/factory.py && cp $F /tmp/388-f.bak && python3 -c "
    import pathlib;p=pathlib.Path('$F');t=p.read_text();o='@memo_call\ndef cmd_gate(';assert t.count(o)==1;p.write_text(t.replace(o,'def cmd_gate('))" && uv run --group dev pytest -q tests/test_train.py::test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call 2>&1 | grep -E "^E  +Assert|passed|failed"; cp /tmp/388-f.bak $F; git diff --stat
Exit: 0
Output:
    E       AssertionError: the command's memo held answers as it entered its slot
    E       AssertionError: a step emitted with the memo the wrong way: [('gate', False), ('gate --land', False)]
    2 failed in 3.68s
     plugins/factory/scripts/factory.py | 145 ++++++++++++++++++++++++++++------
     plugins/factory/scripts/landing.py |  26 +++---
     tests/in_process.py                |   1 +
     tests/test_git_reads.py            | 158 +++++++++++++++++++++++++++++++++++++
     tests/test_land.py                 |   9 ++-
     tests/test_train.py                |  38 ++++++++-
     6 files changed, 336 insertions(+), 41 deletions(-)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -3
Exit: none (The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 35

Command:
    uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 74%]
    .........................                                                [100%]
    97 passed in 1.25s

### Call 36

Command:
    cp tests/test_train.py /tmp/388-test_train.bak && python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_train.py"); t=p.read_text()
    t=t.replace("STEP_GIT_BOUND = 175","STEP_GIT_BOUND = 0").replace("TRAIN_GIT_BOUND = 588","TRAIN_GIT_BOUND = 0")
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "test_a_driven_train_of_two_starts_few_git_processes or test_a_driven_trains_steps_read_git_within_their_bound" 2>&1 | grep -E "^E +Assert|passed|failed"; cp /tmp/388-test_train.bak tests/test_train.py && git diff --stat tests/test_train.py
Exit: 0
Output:
    E       AssertionError: 142 git calls in 7 steps
    E       AssertionError: 508 git processes
    2 failed, 268 deselected in 14.27s
     tests/test_train.py | 38 ++++++++++++++++++++++++++++++++++++--
     1 file changed, 36 insertions(+), 2 deletions(-)

### Call 37

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_train.py"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:60]
        t=t.replace(old,new)
    rep('''# The git calls the steps a driven train of three takes (`land`, `gate --land`, `land --close`)
    # start in this process, at most: measured at 149 with the step memos (326 R6, notes.md), and at
    # 395 with `git_memo` stood out.
    STEP_GIT_BOUND = 175''','''# The git calls the steps a driven train of three takes (`land`, `gate --land`, `land --close`)
    # start in this process, at most: measured at 149 with the step memos (326 R6, notes.md), and at
    # 395 with `git_memo` stood out; 146 on the base branch before 388, 142 with every command's memo
    # and the base's `factory.toml` read once a commit (388 R9, its notes.md), the bound that plus 10%.
    STEP_GIT_BOUND = 156''')
    rep('''# Every git process a driven train of two starts, `train --begin` and every in-process step's and
    # `sdlc.py` call's included (385 R11): 593 on the base branch before 385, 535 with it, the bound
    # that plus 10%. Not half the base's, as R11 asked: the driver calls each step's `cmd_*` by
    # itself, never through `main()`, and every step is a process of its own asking its own
    # questions (notes.md, `## Measurements`); the person accepted this bound as built (decisions.md,
    # D1).
    TRAIN_GIT_BOUND = 588''','''# Every git process a driven train of two starts, `train --begin` and every in-process step's and
    # `sdlc.py` call's included (385 R11): 593 on the base branch before 385, 535 with it; 527 on the
    # base branch before 388, measured by this test with the bound set to 0, and 508 with every
    # command function under its own memo (`memo_call`) and the base's `factory.toml` read once a
    # commit (388 R9, its notes.md, `## Measurements`), the bound that plus 10%.
    TRAIN_GIT_BOUND = 559''')
    p.write_text(t)
    EOF
    mkdir -p .sdlc/work/388-memo-reach && cat > .sdlc/work/388-memo-reach/notes.md <<'EOF'
    # Notes

    ## Measurements

    R9's figures, each taken by running the bound's own test with the bound set to 0 so its
    assertion prints the count (`uv run --group dev pytest -q tests/test_train.py -k
    "test_a_driven_train_of_two_starts_few_git_processes or
    test_a_driven_trains_steps_read_git_within_their_bound"`), on this worktree before any code
    change and again after it, 2026-12-15:

    | Count | Before 388 | With 388 | Bound |
    | --- | --- | --- | --- |
    | Git processes a driven train of two starts (`TRAIN_GIT_BOUND`) | 527 | 508 | 588 → 559 |
    | Git calls the steps of a driven train of three start (`STEP_GIT_BOUND`) | 146 | 142 | 175 → 156 |

    Each bound is the figure with 388 plus 10%. The train's fall is modest: the driver already ran
    every landing step under its own memo (326) and every in-process step through `main()`'s (385);
    what 388 adds there is `train --begin`'s, `accept`'s and the direct readings' memo, and
    `_base_factory()`'s read once a commit.

    The suite-wide re-profile (231,968 git processes, 14,498 `rev-parse --verify` for `_base()`,
    8,898 `show …:.sdlc/factory.toml` for `_base_factory()` before) is the person's, in the spec's
    Verification; its figures go here when taken.
    EOF
    cat > .sdlc/work/388-memo-reach/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. The landing reruns every one from the checkout root before
    > it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    > and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## Measurements recorded

    R10: the before and after figures R9 measured are kept in `notes.md`; only removing that record
    could fail this.

    ```sh
    grep -q '^## Measurements$' .sdlc/work/388-memo-reach/notes.md && grep -q 'TRAIN_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md && grep -q 'STEP_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md
    ```
    EOF
    uv run --group dev ruff format plugins/factory/scripts tests/test_git_reads.py tests/test_land.py tests/test_train.py tests/in_process.py && uv run --group dev ruff check plugins/factory/scripts tests
Exit: 0
Output:
    2 files reformatted, 9 files left unchanged
    All checks passed!
    [This command modified 3 files you've previously read: tests/test_land.py, tests/test_train.py, tests/test_git_reads.py. Call Read before editing.]

### Call 38

Command:
    sh -c "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/388-memo-reach/checks.md | sed '1d;$d')" && echo check-ok; git status --short
Exit: 0
Output:
    check-ok
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/in_process.py
     M tests/test_git_reads.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/388-memo-reach/

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 388
Exit: 1
Output:
    plugins/factory/scripts/holding.py:710: in hold_wait
        _pause(factory.HOLD_POLL)
    tests/test_holding.py:1097: in pause
        then(len(pauses))
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    n = 3

    >   pauses = _pauses(monkeypatch, lambda n: _close(root, ["288-open-one", "290-open-two"][n - 1]))
                                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E   IndexError: list index out of range

    tests/test_holding.py:1113: IndexError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[evidence_problems-21]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[_resolve_trunk-39]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    FAILED tests/test_holding.py::test_hold_wait_returns_when_the_last_wait_closes
    5 failed, 6304 passed, 62 skipped in 634.28s (0:10:34)

### Call 40

Command:
    echo "max=$BASH_MAX_TIMEOUT_MS default=$BASH_DEFAULT_TIMEOUT_MS"; sed -n 1085,1105p tests/test_holding.py; grep -n "def _pause" -A12 plugins/factory/scripts/holding.py; grep -n "def test_the_selection_on_this_repo_is_bounded" -B25 -A25 tests/test_round_tests.py
Exit: 0
Output:
    1051-    `evidence.py`'s leaf, measured as built, below `evidence_problems`' cap. `cmd_ready`'s and
    1052-    `folder_ignores`' rose by one with 377's `tests/test_guard.py`, which starts `guard.py` as a
    1053-    process and names `status` and `vet` in the commands it hands the guard."""
    1054-    picked = set(rounds.select_names(ROOT, {name})) - {"tests/test_round_tests.py"}
    1055-    assert len(picked) <= cap, sorted(picked)
    1056-
    1057-
    1058-# A module function listing the folder it is passed (373 R7).
    1059-F_MD = 'def _f(d):\n    return list(d.glob("*.md"))\n\n\n'
    1060-WIDE_LISTERS = {
    1061-    # Each lists `skills/ship/SKILL.md` through a part, a tuple or a listing it can't fully read.
    1062-    "tests/test_list_part.py": (
    1063-        HEAD + 'def test_it(name):\n    assert list((ROOT / "skills" / name).glob("*.md"))\n'
    1064-    ),
    1065-    "tests/test_list_tuple.py": (
    1066-        HEAD + 'def test_it():\n    for d in (ROOT / "skills", ROOT / "docs"):\n'
    1067-        '        assert list(d.rglob("*.md"))\n'
    1068-    ),
    1069-    "tests/test_list_listed.py": (
    1070-        HEAD + 'def test_it():\n    for d in (ROOT / "skills").iterdir():\n'

### Call 41

Command:
    env -u BASH_MAX_TIMEOUT_MS -u BASH_DEFAULT_TIMEOUT_MS uv run --group dev pytest -q "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait" 2>&1 | tail -1; uv run --group dev pytest -q "tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded" 2>&1 | grep -E "^E +(Assert|assert)" | head -4
Exit: 0
Output:
    3 passed in 0.66s
    E       AssertionError: ['tests/test_autopilot.py', 'tests/test_defaults.py', 'tests/test_evidence_record.py', 'tests/test_factory_agent.py', 'tests/test_factory_decisions.py', 'tests/test_factory_depth.py', ...]
    E       assert 22 <= 21
    E       AssertionError: ['tests/test_archive.py', 'tests/test_base_ci.py', 'tests/test_board.py', 'tests/test_bugs.py', 'tests/test_cleanup.py', 'tests/test_config_resolution.py', ...]
    E       assert 40 <= 39

### Call 42

Command:
    cat > /tmp/388-picks.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    ROOT = Path.cwd()
    spec = importlib.util.spec_from_file_location("rounds", ROOT / "plugins/factory/scripts/rounds.py") if (ROOT/"plugins/factory/scripts/rounds.py").exists() else None
    print(spec)
    EOF
    grep -n "^rounds\s*=\|rounds = \|import.*rounds" tests/test_round_tests.py | head
Exit: 0
Output:
    26:rounds = importlib.util.module_from_spec(_spec)

### Call 43

Command:
    sed -n 18,30p tests/test_round_tests.py
Exit: 0
Output:
    from pathlib import Path

    import pytest

    ROOT = Path(__file__).resolve().parents[1]
    SELECTOR = ROOT / ".sdlc" / "round-tests.py"
    ROUND_CHECK = ROOT / "round-check.sh"
    _spec = importlib.util.spec_from_file_location("sdlc_round_tests_test", SELECTOR)
    rounds = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(rounds)

    APP = """\
    import os

### Call 44

Command:
    cat > /tmp/388-picks.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    ROOT = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("r", ROOT / ".sdlc" / "round-tests.py")
    r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
    for name in ("evidence_problems", "_resolve_trunk"):
        print(name, sorted(set(r.select_names(ROOT, {name})) - {"tests/test_round_tests.py"}))
    EOF
    uv run --group dev python /tmp/388-picks.py "$PWD" > /tmp/388-after.txt; git show HEAD:tests/test_git_reads.py > /tmp/388-gr.py; cp tests/test_git_reads.py /tmp/388-gr-new.py; cp /tmp/388-gr.py tests/test_git_reads.py; uv run --group dev python /tmp/388-picks.py "$PWD" > /tmp/388-before.txt; cp /tmp/388-gr-new.py tests/test_git_reads.py; diff <(tr ',' '\n' < /tmp/388-before.txt) <(tr ',' '\n' < /tmp/388-after.txt); git diff --stat tests/test_git_reads.py
Exit: 0
Output:
    11a12
    >  'tests/test_git_reads.py'
    38a40
    >  'tests/test_git_reads.py'
     tests/test_git_reads.py | 160 ++++++++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 160 insertions(+)

### Call 45

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_round_tests.py"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:60]
        t=t.replace(old,new)
    rep('''    [("evidence_problems", 21), ("queue_order", 13), ("cmd_ready", 25), ("render_issue", 8),
         ("folder_ignores", 62), ("_resolve_trunk", 39), ("command_parts", 8)],''','''    [("evidence_problems", 22), ("queue_order", 13), ("cmd_ready", 25), ("render_issue", 8),
         ("folder_ignores", 62), ("_resolve_trunk", 40), ("command_parts", 8)],''')
    rep('''    process and names `status` and `vet` in the commands it hands the guard."""''','''    process and names `status` and `vet` in the commands it hands the guard. `evidence_problems`'
        and `_resolve_trunk`'s rose by one with 388's `tests/test_git_reads.py`, which calls
        `cmd_verdicts` directly, a caller of both."""''')
    p.write_text(t)
    p=pathlib.Path("tests/test_holding.py"); t=p.read_text()
    rep('''    """Stand in for `hold --wait`'s pause: each call recorded, `then(n)` run on the n-th, and a
        failure past `most` calls, so a wait that never returns fails rather than loops."""
        pauses: list[float] = []

        def pause(seconds: float) -> None:
            pauses.append(seconds)
            assert len(pauses) <= most, "the wait didn't return"
            if then is not None:
                then(len(pauses))
    ''','''    """Stand in for `hold --wait`'s pause: each call recorded, `then(n)` run on the n-th, and a
        failure past `most` calls, so a wait that never returns fails rather than loops. Like the real
        pause, it empties the memo after (385 R3), so what `then` moved is read anew."""
        pauses: list[float] = []

        def pause(seconds: float) -> None:
            pauses.append(seconds)
            assert len(pauses) <= most, "the wait didn't return"
            if then is not None:
                then(len(pauses))
            factory._git_forget()
    ''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_round_tests.py tests/test_holding.py && uv run --group dev ruff check tests/test_round_tests.py tests/test_holding.py
Exit: 0
Output:
    2 files left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_round_tests.py. Call Read before editing.]

### Call 46

Command:
    uv run --group dev pytest -q tests/test_holding.py tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded
Exit: 0
Output:
    ........................................................................ [ 85%]
    ............                                                             [100%]
    84 passed in 67.72s (0:01:07)

### Call 47

Command:
    env -u BASH_MAX_TIMEOUT_MS -u BASH_DEFAULT_TIMEOUT_MS uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 388
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/388-memo-reach/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 48

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path(".sdlc/work/388-memo-reach/plan.md"); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:60]
        t=t.replace(old,new)
    rep('''- `tests/test_git_reads.py`: the new tests for R1, R2, R3, R4, R5, R7.''','''- `tests/test_git_reads.py`: the new tests for R1, R2, R3, R4 (its write half), R5, R7.
    - `tests/test_holding.py`: `_pauses()`'s stand-in for `hold --wait`'s pause empties the memo after
      it, as the real `_pause()` does (385 R3); with `cmd_hold` now under a memo, a stand-in that
      skipped it read a stale tip. It now holds whether a memo is open or not.
    - `tests/test_round_tests.py`: `evidence_problems`' and `_resolve_trunk`'s selection caps up by
      one (21 → 22, 39 → 40), the docstring saying why: R2's test calls `cmd_verdicts`, a caller of
      both, so the selector now picks `tests/test_git_reads.py` for them, as earlier changes' tests
      raised these caps.''')
    rep('''- `tests/test_train.py`: `test_each_landing_step_opens_one_memo_for_its_call` expects `gate` with
      a memo (R8);''','''- `tests/test_train.py`: `test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait` (new,
      R4's gate half, beside the landing gate's slot-wait test, where the build-round fixture
      `_three()` lives); `test_each_landing_step_opens_one_memo_for_its_call` expects `gate` with
      a memo (R8);''')
    rep('''6. **Measure and lower the bounds (R9, R10, R11).** Run the two bound tests with the old bounds
       printed, before (base branch, from a clean `git stash`-free copy: the figures on `main` are
       585/588 and 149/175 per the existing comments, re-measured by running the tests with the
       assert printing the count) and after; set each bound to the after figure plus 10%; record in
       `notes.md`; write `checks.md`. Then the full gate through `factory.py check 388`.''','''6. **Measure and lower the bounds (R9, R10, R11).** Run the two bound tests with each bound set
       to 0, so the assertion prints the count, once before any code change and once after; set each
       bound to the after figure plus 10%; record in `notes.md`; write `checks.md`. Then the full
       gate through `factory.py check 388`.''')
    rep('''- R4: `test_a_write_inside_a_command_memo_is_seen` (new; the gate half drives `cmd_gate` with a
      `machine_slots` stand-in that moves the tip as the slot is entered).''','''- R4: `test_a_write_inside_a_command_memo_is_seen` (new, `test_git_reads.py`), and
      `test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait` (new, `test_train.py`), which
      drives a build round's `cmd_gate` directly with a `machine_slots` stand-in that keeps the base's
      tip and then moves it as the slot is entered.''')
    p.write_text(t)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 49

Command:
    uv run --group dev pytest -q tests/test_git_reads.py
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 3.70s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_train.py -k "memo or git or slot_wait"
Exit: 0
Output:
    ................................                                         [100%]
    32 passed, 238 deselected in 64.31s (0:01:04)

### Call 51

Command:
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 29.58s

### Call 52

Command:
    grep -q '^## Measurements$' .sdlc/work/388-memo-reach/notes.md && grep -q 'TRAIN_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md && grep -q 'STEP_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: 4898eeed-ea68-48fe-a230-a6d79e33e821
Task: mend
Replaced: 4bd5c8a00f2db9ea

### Call 1

Command:
    uv run --group dev pytest -q tests/test_prompts.py
Exit: 0
Output:
    ........................................................................ [ 74%]
    .........................                                                [100%]
    97 passed in 1.23s

### Call 2

Command:
    env -u BASH_MAX_TIMEOUT_MS -u BASH_DEFAULT_TIMEOUT_MS uv run --group dev pytest -q "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.73s

