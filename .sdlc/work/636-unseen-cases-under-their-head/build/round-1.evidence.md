# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cdf7b5de-b3c1-4c96-b254-44f4508bd94c
Task: build

### Call 1

Command:
    ls .sdlc/work/636-unseen-cases-under-their-head && cat .sdlc/work/636-unseen-cases-under-their-head/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Affected

    - **Area:** the factory's landing question, and the docs on where the factory runs `claude`.
    - **Files & components:** `plugins/factory/scripts/landing.py` (`unseen_cases()`, its docstring),
      its tests, `AGENTS.md`, `plugins/factory/README.md`.
    - **Downstream:** every landing of a change whose skills' cases are in scope.
    - **Contracts:** the landing's yes covers only what its question showed (632 R6, R7); the record of
      what a question showed is the factory's own state (`read_shown()`).

    ## Constraints

    - A missing or shorter record leaves more out, never less.
    - No new command, file or step; the record's format is unchanged.

    ## Open questions
    ?? .sdlc/work/636-unseen-cases-under-their-head/
    34e9f168 Close 632-landing-runs-once-on-the-yes
    c9573fba The landing's one yes runs its cases and checks once, on the tree that lands
    35ccf91d Close 631-tunes-point-to-each-other

### Call 2

Command:
    grep -n "def unseen_cases\|def block_items\|def read_shown\|def write_shown" -A40 plugins/factory/scripts/landing.py | head -150; grep -rn "unseen_cases\|block_items" plugins/factory/scripts tests | grep -v "^plugins/factory/scripts/landing.py" | head -30
Exit: 0
Stages: 0 0 0
Output:
    2949-    unseen = unseen_cases(root, folder, record)
    2950-    if not unseen:
    2951-        return None
    2952-    if pre is None:
    2953-        pre = _preflight(folder, root)[0]
    2954-    if pre is not None and not _cases_due(pre):
    2955-        return None
    2956-    return CASES_UNSEEN.format(results="; ".join(unseen))
    2957-
    2958-
    2959-def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    2960-    """Whether `land --by` can take change `folder`, read before anything is written: `refusal`, why
    2961-    it can't at all (not ready, `ship it by hand`, or `the gate is the person's` for `auto` with a
    2962-    signal standing, or cases whose result the landing's question never showed, `cases_unseen()`,
    2963-    632 R7), else None; `before`, what the skill runs first at `stage: test` (`accept` while
    2964-    `accept_due()`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
    2965-    and `impact`: the person's from the train (`persons`, 275 R4, R6), else the approver's
    tests/test_train.py:9594:def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result(
    tests/test_land.py:8629:    assert factory.landing.block_items(lines) == [
    tests/test_land.py:8737:    items = factory.landing.block_items(lines)

### Call 3

Command:
    grep -n "CASES_RESULTS\|def _cases_shown\|def _cases_part\|PART_HEAD_RE =\|SINGLE_LINE_RE =\|Skills' cases" plugins/factory/scripts/landing.py | head -30; grep -n "unseen" tests/test_land.py | head -40
Exit: 0
Stages: 1 0
Output:
    803:def _cases_part(root: Path, folder: Path, cases: dict) -> dict:
    915:            lines.append(f"  Skills' cases ({ceiling}{later}): {scope}")
    960:SINGLE_LINE_RE = re.compile(
    961:    r"^  (Impact|Skills' cases|Host's probe|Deploy after its close|Cleanup after its close)\b"
    964:PART_HEAD_RE = re.compile(r"^  [^\s-].*:$")
    1124:def _cases_shown(cases: dict) -> list[str]:
    2043:# short form's line, and the change's `Skills' cases` line.
    2918:CASES_RESULTS = ("  - failed: ", "  - hit the environment: ", "  - inconclusive: ", "  - skipped: ")
    2938:    return [ln[4:] for ln in lines if ln.startswith(CASES_RESULTS) and ln not in seen]

### Call 4

Command:
    sed -n 895,966p plugins/factory/scripts/landing.py; sed -n 1120,1150p plugins/factory/scripts/landing.py; grep -rn "unseen_cases\|cases_unseen" tests | head
Exit: 0
Stages: 0 0
Output:
        for f in cases.get("failed") or []:
            graders = f" ({', '.join(f['graders'])})" if f["graders"] else ""
            lines.append(f"  - failed: {f['case']}{graders}{where}")
        if cases.get("environment"):
            lines.append(f"  - hit the environment: {', '.join(cases['environment'])}")
        if cases.get("inconclusive"):
            lines.append(f"  - inconclusive: no case failed{_run_in(cases)}")
        if cases.get("skipped"):
            lines.append(f"  - skipped: {cases['skipped']}")
        return lines


    def _patch_reviewed(folder: Path, k: int) -> bool:
        """Whether done patch round `k` was reviewed: its done record's `REVIEWED: yes`."""
        lines = factory.patch_path(folder, k, "done").read_text(encoding="utf-8").splitlines()
        said = next((m.group(1) for x in lines if (m := factory.PATCH_REVIEWED_RE.match(x))), "no")
        return said == "yes"


    tests/test_train.py:9594:def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result(

### Call 5

Command:
    grep -rln "CASES_UNSEEN\|never showed\|632 R6\|632" tests | head; grep -rn "def test.*unseen\|def test.*never_showed\|def test.*shown.*cases\|def test.*cases.*shown" tests | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py
    tests/test_skills.py
    tests/test_land.py
    tests/test_train.py:9541:def test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed(
    tests/test_train.py:9594:def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result(
    tests/test_autopilot.py:3997:def test_autopilot_holds_an_unseen_finding(tmp_path) -> None:

### Call 6

Command:
    grep -n "CASES_UNSEEN\|632" tests/test_land.py | head -30
Exit: 0
Stages: 0 0
Output:
    3393:    """308 R11, as 632 R2 and R3 run it: the land skill's Step 3 runs `accept` only for a change
    3791:    `land-check --asking` recorded, 632 R7), does. `land` never refuses a change whose cases ran
    6961:    """313 R16: two changes capped at $2 and $3 are at most $5 between them, still to run (632
    6972:    """632 R8: a change whose cases are due and not `noted` puts one clause in the full terms
    7005:    """632 R8: with every change's cases `noted`, the question, its short form and the blocks are
    7021:    """632 R9: a change whose cases are due and not `noted` has the `cases` signal, so the batch

### Call 7

Command:
    sed -n 3780,3880p tests/test_land.py; sed -n 9530,9600p tests/test_train.py
Exit: 0
Output:
        state = factory.read_train(root)
        assert state["changes"][cased.name].get("moved") is None, state["changes"][cased.name]
        assert state["changes"][cased.name]["ejected"] == reason
        stop = factory.run_records.read_land_stop(folder)
        said = stop["problems"][0]
        assert said.startswith("left out of the train: its skills' cases"), said
        assert said.endswith("/sdlc-factory:land 001 shows the result and asks"), said
        assert "/sdlc:ship" not in said, "the bring-up's way on is not this one's"
        rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
        assert [json.loads(r)["cause"] for r in rows] == ["refusal"]


    @needs_uv
    def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """632 R6: when every change is left out over its cases, no train begins, nothing moves, and
        the refusal names each change with its way on."""
        root = _repo(tmp_path)
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]

### Call 8

Command:
    sed -n 800,860p plugins/factory/scripts/landing.py; grep -n "^FAILED_NOTE\|^def _asked\|^def _cases_for" -A12 tests/test_train.py | head -50
Exit: 0
Stages: 0 0
Output:
    9513-        if args[0] == "preflight" and data is not None and args[1].endswith(slugs):
    9514-            data["cases"] = {"available": True, "scope": ["reopen-drafts"]}
    9515-        return code, data, out
    9516-
    9517-    monkeypatch.setattr(factory, "_sdlc", fake)
    9518-
    --
    9520:def _asked(root: Path, capsys) -> dict:
    9521-    """The land skill's Step 2 `land-check --asking` over every ready change, as the person's
    9522-    session runs it."""
    9523-    with pytest.MonkeyPatch.context() as patched:
    9524-        patched.delenv(factory.AGENT_SESSION_ENV, raising=False)
    9525-        code, out = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
    9526-    assert code == 0 and not out.get("refusals"), out
    9527-    return out
    9528-
    9529-
    9530-def _begun(root: Path, capsys, *trees: Path) -> tuple[int, dict]:
    9531-    return _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by="person")
    9532-

### Call 9

Command:
    grep -n "def read_cases_note\|def _note_line" -A15 plugins/factory/scripts/factory.py | head -50; sed -n 1,40p tests/test_land.py; sed -n 8720,8760p tests/test_land.py
Exit: 0
Output:
        assert ("Person's steps", "upload the build") in items, items
        assert ("Skills' cases", "failed: one") in items, items


    # ------------------------------------------------------- landing through a pull request (527)


    @needs_uv
    def test_a_change_that_turns_pr_mode_on_is_named_at_its_landing(tmp_path, capsys) -> None:
        """527 R28: `git.land` is a close key, so the landing's question says who sets it."""
        root = _repo(tmp_path)
        tree = _ready(root, "sets", "sets'")
        _sets(tree, '[git]\nland = "pr"\n')
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        (entry,) = out["batch"]
        assert entry.get("commands") == [{"key": "git.land", "base": "unset", "lands": '"pr"'}]
        assert out["clear"] is False and "git.land" in out["shown"]


    # ---------------------------------------------------------------- the builder's panel (569)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            def unseen(lines: list[str] | None) -> list[str]:
                record = None if lines is None else {"changes": {"001-a": {"lines": lines}}}
                return factory.landing.unseen_cases(tmp_path, folder, record)

    >       assert unseen(elsewhere) == [result]
    E       AssertionError: assert [] == ['skipped: de...d at landing']
    E
    E         Right contains one more item: 'skipped: declined at landing'
    E         Use -v to get more diff

    tests/test_land.py:8761: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head
    1 failed in 1.24s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.11s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head 2>&1 | grep -E "Error|assert|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    >       assert unseen(elsewhere) == [result]
    E       AssertionError: assert [] == ['skipped: de...d at landing']
    tests/test_land.py:8761: AssertionError
    1 failed in 0.19s

### Call 13

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head tests/test_train.py -k "unseen_cases or cases_result or seen_only or failed_case_is_a_signal" tests/test_land.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed in 3.93s

### Call 14

Command:
    git grep -n "one place it runs a .claude\|runs a .claude. session\|the one place.*claude" -- AGENTS.md plugins/factory/README.md plugins/factory/scripts/landing.py docs README.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    AGENTS.md:334:runs a `claude` session, the only other runs the read-only `claude --version` and `sweep`'s
    plugins/factory/README.md:1984:(`agent`, the one place it runs `claude` for a session); an approved spec draft copied into `spec.md` byte for
    plugins/factory/scripts/landing.py:19:included, the one place the factory runs `claude`), `gate` and `check` (`_run_check()`, the one

### Call 15

Command:
    sed -n 332,336p AGENTS.md; sed -n 1980,1988p plugins/factory/README.md; sed -n 14,24p plugins/factory/scripts/landing.py; grep -n "def _claude\|def cmd_seed_spec" plugins/factory/scripts/factory.py; git grep -n "_claude(" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    `factory.py` keeps `agent` (the landing tasks
    included, the one place the factory runs `claude`), `gate` and `check` (`_run_check()`, the one
    function that runs a host's check and build; the host's other commands are `open-seed`'s worktree
    setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step record
    (`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's depth. A
    constant moves only when it is named or its whole commented block moves.

    9962:def _claude(
    10197:def _claude_version() -> tuple[int, ...] | None:
    14278:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    plugins/factory/scripts/factory.py:5851:# The marker of an agent's own session (378 R4): `_claude()` gives it to every session, an agent's
    plugins/factory/scripts/factory.py:7340:    (332). Nor a session's own `CLAUDE_CODE_SHELL_PREFIX` (363): a wrapper `_claude()` wrote is
    plugins/factory/scripts/factory.py:9882:# around its `_claude()` call alone, so a stand-in for `_claude()` keeps its two arguments.
    plugins/factory/scripts/factory.py:9962:def _claude(
    plugins/factory/scripts/factory.py:10062:# audit of its stream found (R11). What `_claude()` tells the session, and how it starts it.
    plugins/factory/scripts/factory.py:10117:# the run's own scratch file beside it, `<this name>.<hex>` (611 R5), which `_claude()` reads once
    plugins/factory/scripts/factory.py:10199:    when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
    plugins/factory/scripts/factory.py:10538:    for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
    plugins/factory/scripts/factory.py:12233:            # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
    plugins/factory/scripts/factory.py:12234:            code, replies, problem, figures, *streamed = _claude(argv, root)

### Call 16

Command:
    grep -n "_claude(" plugins/factory/scripts/*.py | grep -v "def _claude\|^.*#" ; sed -n 14278,14290p plugins/factory/scripts/factory.py; grep -n "seed-spec" plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/factory.py:7340:    (332). Nor a session's own `CLAUDE_CODE_SHELL_PREFIX` (363): a wrapper `_claude()` wrote is
    plugins/factory/scripts/factory.py:10199:    when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
    plugins/factory/scripts/factory.py:10538:    for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
    plugins/factory/scripts/factory.py:12234:            code, replies, problem, figures, *streamed = _claude(argv, root)
    plugins/factory/scripts/factory.py:12473:            code, replies, problem, figures, *_ = _claude(argv, main)
    plugins/factory/scripts/factory.py:14358:        code, replies, problem, figures, *_ = _claude(argv, main)
    def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
        """Run the spec-writer on seed `seed`'s draft intent before any change exists, as a session in
        the main checkout, and file its reply in the seed folder's `runs/` as `agent` files a change's
        (`_file_draft()`). Writes only in that folder: the scaffold `spec.md` before a first draft,
        the draft and its questions, `runs/spec-writer.sessions` and `runs/costs.jsonl`. `--revise`
        (words from the folder's `decisions.md`) and `--recheck` resume the session. Refused, running
        no agent, with no seed folder, no draft intent, or a draft that isn't Tier 2."""
        main = main_checkout(root)
        folder = seed_folder(main, seed)
        rel = folder.relative_to(main).as_posix()
        text, meta, title = _seed_draft(folder)
        refusals = []
        if not folder.is_dir():

### Call 17

Command:
    awk 'NR<=12473 && /^def /{l=$0; n=NR} END{} NR==12473{print n": "l}' plugins/factory/scripts/factory.py; awk 'NR<=14358 && /^def /{l=$0; n=NR} NR==14358{print n": "l}' plugins/factory/scripts/factory.py; awk 'NR<=12234 && /^def /{l=$0; n=NR} NR==12234{print n": "l}' plugins/factory/scripts/factory.py
Exit: 0
Output:
    12416: def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    14278: def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    11925: def cmd_agent(

### Call 18

Command:
    sed -n 12416,12425p plugins/factory/scripts/factory.py; grep -n '"autopilot-agent"\|"seed-spec"' plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 1 0
Output:
    def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
        """Run autopilot's planner (`wave`) or its intent-writer (`intent --seed`) as a fresh session
        in the main checkout, and file its reply in the run's report folder (216 R11): only in a live
        run's children, and only with the brief the loop wrote for it. Writes only under the run's
        `.sdlc/reports/autopilot/<id>/`: the reply, the session's id and its figures."""
        if not autopilot_running(root):
            return emit(
                {"refusals": [f"--task {task} runs only in autopilot's run: {BY_AUTOPILOT_REFUSED}"]}, 1
            )
        trees = worktrees(root)

### Call 19

Command:
    grep -n 'cmd_autopilot_agent\|cmd_seed_spec' plugins/factory/scripts/factory.py | grep -v "^.*def " ; grep -n "autopilot-agent\|agent --task wave\|--task wave" plugins/factory/README.md | head -5
Exit: 0
Stages: 0 0
Output:
    6730:    (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
    12375:        return cmd_autopilot_agent(root, args.task, args.seed)
    12382:        return cmd_seed_spec(root, args.id, args.revise, args.recheck)
    1803:for the next wave's plan while there is room (`agent --task wave`, its reply checked by the script)

### Call 20

Command:
    sed -n 12365,12385p plugins/factory/scripts/factory.py; sed -n 6726,6734p plugins/factory/scripts/factory.py; grep -n "seed-spec\|seed_spec" plugins/factory/scripts/factory.py plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
            if args.task != "spec":
                raise UsageError(f"{args.id} is a seed, not a change: only --task spec takes one")
            return cmd_seed_spec(root, args.id, args.revise, args.recheck)
        return cmd_agent(root, args.id, args.task, args.role, args.decision, args.revise, args.recheck)


    def _host_redacted(text: str, root: Path) -> str:
        """`text` with each match of the base branch's `[evidence] redact` (`evidence_redact()`)
        written as `evidence.REDACTED`, as the evidence record writes it (414): a filed reply and its
        record never disagree. Autopilot's planner and intent-writer replies
        (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
        `write-spec` commit with the change) are filed through it too, though they owe no record
        (440). `text` as it is when none matches or none is set."""
        for shape in evidence_redact(root):
            text = shape.sub(evidence.REDACTED, text)
    plugins/factory/scripts/factory.py:6730:    (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
    plugins/factory/scripts/factory.py:12382:        return cmd_seed_spec(root, args.id, args.revise, args.recheck)
    plugins/factory/scripts/factory.py:14257:def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    plugins/factory/scripts/factory.py:14278:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    plugins/factory/scripts/factory.py:14351:        argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]

### Call 21

Command:
    sed -n 330,340p AGENTS.md
Exit: 0
Output:
    factory README's *What sdlc reads and writes of the factory's* lists all `sdlc` touches; a run's
    records alone are read in `scripts/run_records.py`, which both load. Agents that judge have no
    Write; only the builder and the resolver edit, no agent commits, and no agent but the builder runs
    `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it
    runs a `claude` session, a change's, a seed's spec draft's (`cmd_seed_spec()`) or autopilot's
    (`cmd_autopilot_agent()`), each through `_claude()`; the only other runs the read-only `claude
    --version` and `sweep`'s
    `claude agents --json` (`live_sessions()`), and `_run_check()` the one place it runs a host's
    command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s
    `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every child gets `child_env()`, built
    on `host_env()`, and every git call `git_env()`. `landing.py` is the one place it commits, through

### Call 22

Command:
    sed -n 330,342p AGENTS.md; sed -n 14,26p plugins/factory/scripts/landing.py; sed -n 1982,1988p plugins/factory/README.md
Exit: 0
Output:
    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is one of those commands, or when only code here calls it; anything `factory.py`
    also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
    `factory.py` keeps `agent` (the landing tasks
    included, the one place the factory runs `claude`, a seed's spec draft, `cmd_seed_spec()`, and
    autopilot's, `cmd_autopilot_agent()`, among them, each through `_claude()`), `gate` and `check`
    (`_run_check()`, the one function that runs a host's check and build; the host's other commands are `open-seed`'s worktree
    setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step record
    (`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's depth. A
    constant moves only when it is named or its whole commented block moves.

    `factory.py` loads this file by path and binds `factory` here to a live view of its own names right
    change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's
    included, each through `_claude()`); an approved spec draft copied into `spec.md` byte for
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to land and their order (`ready`); each change at `stage:
    build`, the step its supervisor owes it, whether anything runs on it and whether it is stalled

### Call 23

Command:
    sed -n 338,344p AGENTS.md; sed -n 16,24p plugins/factory/scripts/landing.py; git diff --stat
Exit: 0
Output:
    child gets `child_env()`, built on `host_env()`, and every git call `git_env()`. `landing.py` is
    the one place it commits, through `sdlc`'s own `ship` and `close`, but for `tune --commit`, which
    commits `.sdlc/factory.toml` alone through `sdlc`'s own `setup-commit`, behind `/sdlc-factory:tune`'s yes (616); a batch lands as a
    train (`train.py`), its `train --run` stopped between steps by `--cancel`. No agent edits an
    approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits), and
    `tell` and `instruct` are refused in an agent's session. A record is a verdict only while the
    here when it is one of those commands, or when only code here calls it; anything `factory.py`
    also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
    `factory.py` keeps `agent` (the landing tasks included, the one place the factory runs `claude`, a
    seed's spec draft, `cmd_seed_spec()`, and autopilot's, `cmd_autopilot_agent()`, among them, each
    through `_claude()`), `gate` and `check` (`_run_check()`, the one function that runs a host's check
    and build; the host's other commands are `open-seed`'s worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step record
    (`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's depth. A
    constant moves only when it is named or its whole commented block moves.

     AGENTS.md                          | 15 ++++++++-------
     plugins/factory/README.md          |  3 ++-
     plugins/factory/scripts/landing.py | 24 +++++++++++++-----------
     tests/test_land.py                 | 23 +++++++++++++++++++++++
     4 files changed, 46 insertions(+), 19 deletions(-)

### Call 24

Command:
    git diff AGENTS.md plugins/factory/README.md plugins/factory/scripts/landing.py | head -90
Exit: 0
Stages: 0 0
Output:
    -    record is the factory's own state, as trusted as the train's: a hand edit by the same user
    -    could claim a result was shown."""
    +    `record` (`read_shown()`, the landing's last question) never showed as an item under the
    +    change's `Skills' cases` head (`block_items()`), bare of its `  - ` (632 R6, 636): the same
    +    words under any other head, an agent's among them, leave it unseen. [] with no note. A change
    +    with no entry in `record`, or no record, has every result unseen: a missing or shorter record
    +    leaves more out, never less. The record is the factory's own state, as trusted as the train's:
    +    a hand edit by the same user could claim a result was shown."""
         if factory.read_cases_note(folder) is None:
             return []
         lines = _cases_shown(_cases_part(root, folder, {}))
         entry = ((record or {}).get("changes") or {}).get(folder.name) or {}
    -    seen = set(entry.get("lines") or [])
    -    return [ln[4:] for ln in lines if ln.startswith(CASES_RESULTS) and ln not in seen]
    +    items = block_items(entry.get("lines") or [])
    +    seen = {item for head, item in items if head == "Skills' cases"}
    +    return [ln[4:] for ln in lines if ln.startswith(CASES_RESULTS) and ln[4:] not in seen]


     def cases_unseen(

### Call 25

Command:
    git diff -U0 | grep '^+' | awk 'length > 101' ; echo "---"; git grep -n "one place.*runs .claude\|runs .claude. for a session\|one place the factory runs" -- docs README.md plugins AGENTS.md
Exit: 0
Output:
    +between steps by `--cancel`. No agent edits an approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits), and
    +`read_land_step()`, which the board's copies follow) and the review's depth. A constant moves only when it is named or its whole commented block moves.
    ---
    plugins/factory/README.md:1984:(`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's
    plugins/factory/scripts/landing.py:18:`factory.py` keeps `agent` (the landing tasks included, the one place the factory runs `claude`, a

### Call 26

Command:
    git diff -U0 | grep '^+' | awk 'length > 101'; sed -n 342,346p AGENTS.md
Exit: 0
Output:
    +the person's answer, are its only edits), and `tell` and `instruct` are refused in an agent's session. A record is a verdict only while the
    `/sdlc-factory:tune`'s yes (616); a batch lands as a train (`train.py`), its `train --run` stopped
    between steps by `--cancel`. No agent edits an approved spec (`move`, `amend` and `rewrite`, on
    the person's answer, are its only edits), and `tell` and `instruct` are refused in an agent's session. A record is a verdict only while the
    records ledger vouches for it (`vouched()`), and the landing approves itself only when no change
    carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`, `patch_round.py`,

### Call 27

Command:
    git diff -U0 | grep '^+' | awk 'length > 101'; uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    +session. A record is a verdict only while the records ledger vouches for it (`vouched()`), and the landing approves itself only when no change
    All checks passed!
    2 files already formatted

### Call 28

Command:
    git diff -U0 | grep '^+' | awk 'length > 101'; sed -n 344,350p AGENTS.md
Exit: 0
Output:
    +the landing approves itself only when no change carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`, `patch_round.py`,
    the person's answer, are its only edits), and `tell` and `instruct` are refused in an agent's
    session. A record is a verdict only while the records ledger vouches for it (`vouched()`), and
    the landing approves itself only when no change carries a risk signal (`Sdlc-Landed: by=auto`). `landing.py`, `train.py`, `patch_round.py`,
    `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py`, `tuning.py` and
    `run_state.py` are each loaded by path and bound to `factory.py`'s names, each one's docstring its
    rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step.

### Call 29

Command:
    git diff -U0 | grep '^+' | awk 'length > 101' | wc -l; uv run --group dev pytest -q -n 4 tests/test_land.py -k "seen_only_under or failed_case_is_a_signal or block_items or singles" tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed tests/test_train.py::test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result tests/test_modules.py tests/test_nothing_local.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
           0
    ..                                                                       [100%]
    2 passed in 2.93s

### Call 30

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; uv run --group dev pytest -q -n 4 tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal "tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed" tests/test_train.py::test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result tests/test_modules.py tests/test_nothing_local.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    SDLC_CPUS=1
    ..........                                                               [100%]
    226 passed in 13.09s

### Call 31

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 636 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/636-unseen-cases-under-their-head/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    636-unseen-cases-under-their-head: the remote gate warns: the gate mirror's Actions budget runs out in about 0.2 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there

### Call 32

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 636 >/dev/null 2>&1; echo "exit $?"
Exit: 0
Output:
    exit 0

## Run 2

Session: cdf7b5de-b3c1-4c96-b254-44f4508bd94c
Task: mend
Replaced: 9ed66de1de46efa7

### Call 1

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.51s

### Call 2

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal "tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed" tests/test_train.py::test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result tests/test_modules.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 31%]
    ........................................................................ [ 63%]
    ........................................................................ [ 95%]
    ..........                                                               [100%]
    226 passed in 48.64s

### Call 3

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    All checks passed!

### Call 4

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 636
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/636-unseen-cases-under-their-head/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    636-unseen-cases-under-their-head: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there

