# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5d546ee1-5101-4453-9b5e-32cdee1e62e3
Task: build

### Call 1

Command:
    ls .sdlc/work/456-answers-built-before-landing && cat .sdlc/work/456-answers-built-before-landing/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    A factory change at `stage: test` can carry an answer of the person's that the build doesn't
    follow, and nothing before the landing either says so or can build it.

    **Ready shows changes that can't land as they stand (2026-12-19-8).** `sdlc.answered()` counts an
    ESCALATE as answered once `needs_of()` names nothing (every ledger line ticked, every gate reason
    cleared, any Reconsider look acknowledged), and never asks whether an answer is one the build
    made. `factory.py ask --answered` does, and says `next: rebuild` when an answer isn't
    `KEPT_ANSWER`, or when a reviewer's or the approver's default was kept with no later builder round
    saying `- BUILT:` for it (`unbuilt_defaults()`). But `column()` doesn't read that, so the card sits
    in Ready under "escalated: answered". A READY is worse off: if the person answers one of its
    carried defaults differently at decide, `column()` still says Ready, and `land_signals()` in
    `plugins/factory/scripts/landing.py` reads no unbuilt answers. The line is ticked, so neither
    `open` nor `assumed` fires, and with no other signal the batch reads clear and its WAIT approves
    itself. One record is missing too: `ask` knows which ids were just answered only because decide
    passes them, and the ledger records no round for an answer.

    **There is no light way to build an answer, so the landing edits code (2026-12-19-13).**
    `decided_after_decision()` refuses to resume the builder once `decision.md` exists, and `tell`
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/456-answers-built-before-landing/intent.md && ls -R .sdlc/work/456-answers-built-before-landing/runs && git status --short && git log --oneline -3
Exit: 0
Output:
      default, or fixed?~~ Resolved: a base branch key, `.sdlc/factory.toml` `[patch] review_lines`,
      default 200, 0 meaning always, besides any `[review] sensitive` path (spec R13).
    - ~~Is the new round a task of `/sdlc-factory:build NNN` at `stage: test`, or a skill of its own?~~
      Resolved: a mode of `/sdlc-factory:build NNN`, the patch round (spec R9, R24).
    - ~~How does a run from before the `- BUILT: D<n>` rule read: its changed answers counted unbuilt,
      or trusted as built?~~ Resolved: answers a builder was sent during the build read built by their
      vouched directed record; answers given at decide after the decision read unbuilt (spec R2).
    - ~~Does the round's own gate replace the train's tip gate for that change, or stand beside it?~~
      Resolved: it stands beside it; the train still gates the tip with `[commands] check` (spec R12).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/456-answers-built-before-landing/
    c34bb15e Update 2026-12-19-9, 2026-12-19-10, 2026-12-19-11, 2026-12-19-12
    2482880b Update 2026-12-19-7, 2026-12-19-8, 2026-12-19-12
    81109921 File 2026-12-19-5, 2026-12-19-6, 2026-12-19-7, 2026-12-19-8, 2026-12-19-9, 2026-12-19-10, 2026-12-19-11, 2026-12-19-12, 2026-12-19-13

### Call 3

Command:
    cat .sdlc/work/456-answers-built-before-landing/spec.md
Exit: 0
Output:
    ## Requirements

    Nits taken in: 2026-12-19-3, 2026-12-19-4

    Test names are given as `file::name`. `tests/test_patch_round.py` is new. A `checks.md` section is a `## ` section of this change's `checks.md`, one `sh` block that exits 0 while the outcome holds.

    **Which answers are unbuilt (2026-12-19-8)**

    R1. `factory.py` gains `unbuilt_answers(root, folder)`, which reads only from disk. A ledger line is unbuilt when the person or autopilot decided it, it is `blocking` or `default`, and it is one of two kinds:
    - a *changed answer*: its answer, version token stripped (`answer_version()`), is neither `KEPT_ANSWER` nor `CONFIRMED`;
    - a *kept default* that a role other than the builder raised.

      It counts as built only when one of these holds:
      - a builder report of a later round (`build/round-<R>.md`, R past the round its `source` names) holds an unfenced `- BUILT: D<n>` line for it;
      - any patch report (`build/patch-<k>.md`, R11) holds one;
      - it is a changed answer, and a vouched directed record (`build/round-<R>.directed.md`) names it.

    ...
    </persisted-output>

### Call 4

Command:
    cat .sdlc/work/456-answers-built-before-landing/plan.md; ls .sdlc/work/456-answers-built-before-landing/runs; cat .sdlc/work/456-answers-built-before-landing/runs/spec-questions.md | head -50; wc -l plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    - **Taken: 2026-12-19-4 (the Fable round recorded as `newest_round() + 1`, looked up by `run_first()`).** Cost S, and the design edits `_start_out()` in `factory.py` (R26).
    - **Left:** none.
        2027 plugins/factory/scripts/autopilot.py
        1324 plugins/factory/scripts/evidence.py
       13840 plugins/factory/scripts/factory.py
         848 plugins/factory/scripts/holding.py
        5346 plugins/factory/scripts/landing.py
         362 plugins/factory/scripts/parking.py
         599 plugins/factory/scripts/run_state.py
        1333 scripts/board.py
         142 scripts/ci_reading.py
        1818 scripts/closing.py
        2756 scripts/factory_records.py
         780 scripts/indicators.py
        2308 scripts/metrics.py
        7033 scripts/retro.py
       14207 scripts/sdlc.py
         267 scripts/updates.py
         500 scripts/upstream.py
       55490 total

### Call 5

Command:
    cat .sdlc/work/456-answers-built-before-landing/runs/builder.sessions; grep -n "def unbuilt_defaults\|^BUILT_RE\|^KEPT_ANSWER\|^CONFIRMED\|def record_directed\|^DIRECTED_RE\|def decided_after_decision\|def cmd_ask\|def answer_version\|def hold_causes\|def ledger_lines\|def read_ledger\|def parse_ledger\|^def cmd_start\|def _start_out\|def fable_recorded\|def next_first\|def cmd_fable\|^TASKS\b\|^TASK_ROLE\|^TASK_PURPOSE\|^LAND_TASKS\|^LAND_TASK_STEP\|^RESUMES\|^PROMPT_PARTS\|^TASK_PROMPTS\|^HELP_ORDER\|^STEPS\b\|^def cmd_gate\|^def cmd_agent\|^def cmd_verdicts" plugins/factory/scripts/factory.py
Exit: 0
Output:
    3445:def read_ledger(folder: Path) -> list[dict]:
    3989:def unbuilt_defaults(folder: Path, lines: list[dict]) -> list[dict]:
    4052:def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
    4548:def cmd_verdicts(
    5480:def fable_recorded(root: Path, folder: Path, first: int) -> bool:
    5504:def next_first(folder: Path | None) -> int:
    5575:def cmd_fable(root: Path, ident: str) -> int:
    7574:def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    8458:LAND_TASK_STEP = {
    8513:STEPS = (
    8542:TASKS = (
    8548:TASK_ROLE = {
    8556:TASK_PURPOSE = {
    8568:LAND_TASKS = (
    8577:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    8605:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    8651:TASK_PROMPTS = {
    9848:def decided_after_decision(folder: Path, decided: str) -> str:
    10523:def cmd_agent(
    11108:CONFIRMED = "the assumed default, confirmed when landing"

### Call 6

Command:
    grep -rn "land-fix\|land_fix\|LAND_FIX\|_say_fixed\|_fix_made_path\|_fix_untracked_path\|_not_already_made\|_train_fix\|_stored_fixes\|FIX_DOCS\|LANDING_FIXED\|CARRIED_SAID\|carried_fix\|_carry_fix\|kept_at_landing\|_fix_tried" --include=*.py --include=*.md --include=*.html --include=*.toml . | grep -v "^./.sdlc/work/\|^./.sdlc/retros\|^./.sdlc/reports\|CHANGELOG" | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 7

Command:
    git grep -n -E "land-fix|land_fix|LAND_FIX|_say_fixed|_fix_made_path|_fix_untracked_path|_not_already_made|_train_fix|_stored_fixes|FIX_DOCS|LANDING_FIXED|CARRIED_SAID|carried_fix|_carry_fix|kept_at_landing|_fix_tried" -- . ':!.sdlc/work' ':!CHANGELOG.md' ':!.sdlc/retros' | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Output:
       1 plugins/factory/prompts/land-fix.md
       4 plugins/factory/README.md
      16 plugins/factory/scripts/factory.py
      68 plugins/factory/scripts/landing.py
       3 plugins/factory/skills/land/SKILL.md
       1 tests/test_autopilot.py
       1 tests/test_factory_agent.py
       1 tests/test_factory_edits.py
       1 tests/test_indicators.py
      70 tests/test_land.py
       2 tests/test_modules.py
       6 tests/test_prompts.py
       1 tests/test_skills.py
      18 tests/test_train.py
       3 tests/train_driver.py

### Call 8

Command:
    grep -n "^def \|^[A-Z_]* = \|^@command\|^    \"[a-z-]*\",$" plugins/factory/scripts/landing.py | head -300
Exit: 0
Output:
    4568:def _run_end(
    4606:def _met_lock(result: dict) -> bool:
    4616:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    4638:def _run_loop(main: Path) -> int:
    4646:def _run_steps(main: Path) -> int:
    4734:def _settle_counter(root: Path) -> None:
    4748:def _rebase_settling(
    4772:LAND_RESOLUTION = Path("runs") / "land-resolution"
    4775:REPLAYED = "replayed"
    4779:SYMLINK_MODE = "120000"
    4782:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    4796:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    4816:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    4858:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
    5130:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    5152:def _land_verdicts_step(root: Path, ident: str, record: bool) -> int:
    5167:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    5292:def land_reviews(path: Path, roles: list[str]) -> dict[str, dict]:
    5311:def _fix_tried(folder: Path, k: int) -> int | None:
    5326:def kept_at_landing(folder: Path) -> dict | None:

### Call 9

Command:
    grep -n "LAND_STEPS\|readme_row\|README" tests/test_land.py tests/test_factory*.py tests/test_train.py | head -20; grep -n "^LAND_STEPS\|^LAND_AT\|^LAND_LABEL\|LAND_STEPS = " -r scripts plugins/factory/scripts
Exit: 0
Output:
    tests/test_land.py:456:    """A change made by `sdlc.py new`, built (its README's first line), at `stage: test` with the
    tests/test_land.py:471:    (tree / "README.md").write_text(f"{first_line}\ntwo\nthree\n", encoding="utf-8")
    tests/test_land.py:517:        ["README.md"],
    tests/test_land.py:521:    assert (out["next"], out["files"]) == ("resolve", ["README.md"]), out
    tests/test_land.py:523:    (second / "README.md").write_text(resolved, encoding="utf-8")
    tests/test_land.py:529:    assert marker == ["land-1", "README.md"], "the round under way, then the files"
    tests/test_land.py:561:    assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")
    tests/test_land.py:681:        "Evidence: README.md:1\nClass: a class\nDisposition: open\n",
    tests/test_land.py:721:    code_md.write_text(code_md.read_text() + "\n## Notes\n\n- NIT: README.md:1: terse\n")
    tests/test_land.py:1299:    bug = "filed as a bug, med: The second line is never read (README.md, docs/a.md)"
    tests/test_land.py:1307:                {"line": 4, "text": "pre-existing: README.md:2: two", "bug": {}, "shown": bug},
    tests/test_land.py:1324:        "  - pre-existing: README.md:2: two → " + bug + "\n"
    tests/test_land.py:1395:        tree, _folder(tree), "person", False, (), ["README.md"], persons="patch", proposed=None
    tests/test_land.py:1462:    """275 R9: the answer is `yes, with a change` everywhere the factory or the README speaks;
    tests/test_land.py:1466:    paths = [ROOT / "README.md", *(p for p in factory_files if p.is_file() and p.suffix in kept)]
    tests/test_land.py:1527:    _git(tree, "add", "README.md", ".sdlc/last-id", f"{rel}/intent.md")
    scripts/board.py:112:LAND_AT = {
    scripts/board.py:117:LAND_LABEL = {
    scripts/factory_records.py:208:LAND_STEPS = (
    plugins/factory/scripts/factory.py:8452:LAND_STEPS = (

### Call 10

Command:
    git grep -n "STEPS" tests/ | grep -i "readme\|row\|table" | head; sed -n 8440,8720p plugins/factory/scripts/factory.py
Exit: 0
Output:
            if not template.is_valid():
                return f"{shown}, part {key}: a $ that names no placeholder (write $$ for a $)"
            named = set(template.get_identifiers())
            if extra := sorted(named - declared[key]):
                shown_names = ", ".join(f"${{{n}}}" for n in extra)
                return f"{shown}, part {key}: names {shown_names}, which the script doesn't fill"
            if unnamed := sorted(declared[key] - named):
                shown_names = ", ".join(f"${{{n}}}" for n in unnamed)
                return f"{shown}, part {key}: never names {shown_names}, which the script fills"
            parts[key] = body
        return parts


    def prompt_refusal(task: str) -> str | None:
        """Why `task`'s prompt can't be sent, from the first of its files that doesn't match what the
        script fills (`_prompt_file()`), even in a part this run wouldn't send; None when all do."""
        for name in (*TASK_PROMPTS.get(task, ()), "common"):
            parts = _prompt_file(name)
            if isinstance(parts, str):
                return parts

### Call 11

Command:
    grep -n "^def restart_state\|^def build_question\|^def build_preview\|^def cmd_restart\|^def _agent_refusal\|^def _unvouched_refusal\|^def _vouch\b\|^def vouched\b\|^def vouched_text\|^def land_ask\b\|^def land_ask_path\|^def land_round\|^def edit_problems\|^def session_edits\|^def write_snapshot\|^def read_snapshot\|^def _tree_hashes\|^def risk_paths\|^def _sensitive\|^def _base_check\|^def _base_command\|^def _run_check\|^def autopilot_running\|^def unfenced_lines\|^def newest_round\|^def build_round\|^def _rounds_at_depth\|^def read_restarts\|^RESTART_WORDS\|^def restart_words\|^def _changed_paths\|^def load_config\|^DEFAULTS\|^def _factory_toml\|^def base_factory" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2960:def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
    3056:def build_round(folder: Path) -> int:
    3169:def read_restarts(folder: Path) -> tuple[list[dict], list[str]]:
    3360:def newest_round(folder: Path) -> int:
    3402:def restart_state(folder: Path) -> tuple[dict | None, str | None]:
    4908:def _tree_hashes(root: Path, base: str) -> dict[str, str]:
    5068:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    5097:def vouched(root: Path, folder: Path, path: Path) -> bool:
    5108:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    5251:def session_edits(
    5319:def edit_problems(root: Path, folder: Path) -> list[str]:
    5408:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    6632:def autopilot_running(root: Path) -> bool:
    7303:def _run_check(
    8175:def _agent_refusal(what: str) -> str | None:
    8311:def cmd_restart(root: Path, ident: str, words: str | None) -> int:
    8772:def unfenced_lines(text: str) -> Iterator[str]:
    11315:def land_ask_path(folder: Path, n: int) -> Path:
    11321:def land_ask(folder: Path, n: int) -> str | None:
    11656:def land_round(folder: Path) -> int:

### Call 12

Command:
    grep -n "^def \|^[A-Z_]* = " tests/test_factory_decisions.py | head -80; grep -n "unbuilt" tests/*.py | head -30
Exit: 0
Output:
    1173:def test_start_refuses_a_ready_or_unreadable_test_change(tmp_path, capsys) -> None:
    1193:def test_restart_keeps_the_decision_as_history(tmp_path, capsys) -> None:
    1209:def test_restart_numbers_archives_from_one_and_never_overwrites(tmp_path, capsys) -> None:
    1231:def test_restart_refuses_to_overwrite_an_archive(tmp_path, capsys, monkeypatch) -> None:
    1242:def test_restart_moves_no_head(tmp_path, capsys) -> None:
    1254:def test_restart_refuses_what_start_refuses(tmp_path, capsys) -> None:
    1267:def test_a_restart_cut_short_finishes_on_rerun(tmp_path, capsys) -> None:
    1283:def test_restart_then_verdicts_builds_round_r(tmp_path, capsys, claude) -> None:
    1300:def test_the_restart_prompt_carries_the_escalation(tmp_path, capsys, claude) -> None:
    1331:def test_the_restart_prompt_carries_the_persons_words(tmp_path, capsys, claude) -> None:
    1352:def test_the_round_limit_counts_from_the_restart(tmp_path, capsys) -> None:
    1368:def test_a_restarted_light_run_stays_light_and_a_full_one_stays_full(tmp_path, capsys) -> None:
    tests/test_autopilot.py:1590:    "unbuilt": (ENABLED, "a reviewer's or the approver's default no build made: D1"),
    tests/test_autopilot.py:1623:        if cause == "unbuilt":
    tests/test_factory_decisions.py:1094:    assert out["next"] == "ship" and out["unbuilt"] == [], out
    tests/test_factory_decisions.py:1098:    assert out["unbuilt"] == [
    tests/test_factory_decisions.py:2155:    assert out["next"] == "ship" and out["unbuilt"] == [], out
    tests/test_factory_decisions.py:2161:    assert [u["id"] for u in out["unbuilt"]] == ["D2"], out
    tests/test_skills.py:2301:    `factory.py ask` reads, and decide's `rebuild` names the `unbuilt` lines it gives."""
    tests/test_skills.py:2306:    assert "`unbuilt`" in rebuild and "a reviewer's or the approver's" in rebuild, rebuild

### Call 13

Command:
    git grep -n -E "land-fix|land_ask|LAND_FIX|FIX_RE|FIX_MADE" plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:350:FIX_RE = re.compile(r"^FIX: (\S.*?)\s*$")
    plugins/factory/scripts/factory.py:351:FIX_MADE = "ALREADY MADE"
    plugins/factory/scripts/factory.py:7296:    if COMMAND_PREFIX_RE.match(PurePosixPath(env.get(SHELL_PREFIX_ENV, "")).name):
    plugins/factory/scripts/factory.py:8459:    "resolve": "resolve", "train-resolve": "resolve", "land-fix": "fix", "land-review": "review",
    plugins/factory/scripts/factory.py:8544:    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    plugins/factory/scripts/factory.py:8552:    "train-resolve": "resolver", "land-fix": "builder", "land-arbitrate": "arbiter",
    plugins/factory/scripts/factory.py:8558:    "land-mend": "mend", "resolve": "land", "train-resolve": "land", "land-fix": "land",
    plugins/factory/scripts/factory.py:8569:    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    plugins/factory/scripts/factory.py:8577:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    plugins/factory/scripts/factory.py:8641:        "land-fix": {"main": "ask"},
    plugins/factory/scripts/factory.py:8656:                         "decided", "resolve", "train-resolve", "land-fix", "land-review",
    plugins/factory/scripts/factory.py:9127:COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\.sh$")
    plugins/factory/scripts/factory.py:10382:    ask = land_ask(folder, n)
    plugins/factory/scripts/factory.py:10383:    if task == "land-fix":
    plugins/factory/scripts/factory.py:10385:            return f"no fix was asked for in landing round {n}: run land-fix --ask first"
    plugins/factory/scripts/factory.py:10387:            head + prompt_part("land-fix", "main", ask=ask) + f"\n\n{check_line(folder)}",
    plugins/factory/scripts/factory.py:11315:def land_ask_path(folder: Path, n: int) -> Path:
    plugins/factory/scripts/factory.py:11321:def land_ask(folder: Path, n: int) -> str | None:
    plugins/factory/scripts/factory.py:11323:    path = land_ask_path(folder, n)
    plugins/factory/scripts/factory.py:13787:    "land-fix",

### Call 14

Command:
    grep -n "_close_value\|CLOSE_HIDDEN\|u2028\|u200b" tests/test_land.py | head
Exit: 0
Output:
    7167:def test_a_close_value_escapes_hidden_characters() -> None:
    7171:    hidden = "make \u202edeploy\u200b {id}\u2028make other \U000e0001"
    7172:    got = factory.landing._close_value(
    7175:    assert got == '"make \\u202edeploy\\u200b {id}\\u2028make other \\U000e0001"', got
    7176:    assert not any(c in got for c in "\u202e\u200b\u2028\U000e0001")
    7177:    para = factory.landing._close_value({"git": {"push": ["a\u2029b"]}}, "git", "push")
    7180:    assert factory.landing._close_value(plain, "release", "remote") == '"ürsprung — 起源"'
    7181:    assert factory.landing._close_value(plain, "git", "push") == factory.landing.CLOSE_UNSET

### Call 15

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_close_key_shows_its_control_characters_escaped 2>&1 | tail -5
Exit: 0
Output:
    tests/test_land.py:7190: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_close_key_shows_its_control_characters_escaped
    1 failed in 1.64s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_close_key_shows_its_control_characters_escaped tests/test_land.py::test_a_close_value_escapes_hidden_characters 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.19s

### Call 17

Command:
    grep -n "def test.*fable\|def _fable" tests/test_factory_agent.py
Exit: 0
Output:
    371:def test_start_with_model_fable_names_it_and_refuses_a_resumed_builder(
    408:def test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder(
    459:def test_a_restart_on_fable_records_the_new_runs_first_round(

### Call 18

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_fable_records_the_round_start_reads 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Output:
    >       assert code == 0 and out["fable"]["round"] == factory.next_first(folder) == 1, out
    E       assert (0 == 0 and 3 == 1)
    1 failed in 0.46s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "fable" 2>&1 | tail -3
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 173 deselected in 1.87s

### Call 20

Command:
    git grep -n "BEFORE_BUILD_TEXT\|UPGRADE_ANSWER_RE\|MOVE_ANSWER_RE\|AMEND_ANSWER_RE\|^LOOK_SEEN\|^CONFIRMED\|^DECIDED\b\|^DECIDED =" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:389:# blocking ledger line, `BEFORE_BUILD_TEXT` and the step, that autopilot never answers (R16, R17).
    plugins/factory/scripts/factory.py:391:BEFORE_BUILD_TEXT = "Before the slow gate: "
    plugins/factory/scripts/factory.py:417:UPGRADE_ANSWER_RE = re.compile(r"^upgrade to tier 2\b", re.I)
    plugins/factory/scripts/factory.py:421:MOVE_ANSWER_RE = re.compile(r"^move (R\d+) to verification\b", re.I)
    plugins/factory/scripts/factory.py:426:AMEND_ANSWER_RE = re.compile(r"^add a requirement:\s*(\S.*?)\s*$", re.I)
    plugins/factory/scripts/factory.py:492:DECIDED = " → decided: "
    plugins/factory/scripts/factory.py:497:LOOK_SEEN = "seen"
    plugins/factory/scripts/factory.py:3105:            if not (before and BEFORE_BUILD_TEXT + s in settled)]  # fmt: skip
    plugins/factory/scripts/factory.py:3112:    `raised_decisions()`'s shape: a blocking line, `BEFORE_BUILD_TEXT` and the step, from the
    plugins/factory/scripts/factory.py:3122:            text = BEFORE_BUILD_TEXT + step
    plugins/factory/scripts/factory.py:3212:        if d["kind"] == "blocking" and d["decided"] and UPGRADE_ANSWER_RE.match(d["answer"] or ""):
    plugins/factory/scripts/factory.py:3225:        and MOVE_ANSWER_RE.match(d["answer"] or "")
    plugins/factory/scripts/factory.py:3237:        m = AMEND_ANSWER_RE.match(answer_version(d["answer"] or "")[0])
    plugins/factory/scripts/factory.py:4168:    if entry["text"].startswith(BEFORE_BUILD_TEXT):
    plugins/factory/scripts/factory.py:4174:    if UPGRADE_ANSWER_RE.match(answer):
    plugins/factory/scripts/factory.py:4176:    if MOVE_ANSWER_RE.match(answer):
    plugins/factory/scripts/factory.py:11109:CONFIRMED = "the assumed default, confirmed when landing"

### Call 21

Command:
    sed -n 380,430p plugins/factory/scripts/factory.py && sed -n 488,530p plugins/factory/scripts/factory.py && sed -n 11100,11115p plugins/factory/scripts/factory.py
Exit: 0
Output:
    KEPT_ANSWER = "the assumed default, confirmed"
    # A builder report's line saying it built a default another role raised (218): `- BUILT: D8: ...`.
    BUILT_RE = re.compile(r"^\s*- BUILT:\s*(D\d+)\b")
    # The version of an artifact a person approved, one token at the end of their answer (274):
    # A notes.md item a landing (or ship) gave its disposition, as `land_message()` reads it back.
    # An unticked note, as `sdlc.py`'s `OPEN_ITEM_RE` reads one.
    OPEN_NOTE_RE = re.compile(r"^\s*[-*] \[ \] (.+?)\s*$")
    TICKED_RE = re.compile(r"^\s*[-*] \[x\] (.+?) → (seed|dropped|bug): (.+?)\s*$")
    # findings.md's note lines ship reads, and the cost ceiling of a change's run of the skills'
    # cases: copies of `sdlc.py`'s `FRESH_RE`, `CASES_RE` and `CASE_CAP["change"]`, pinned by a test.
    FRESH_RE = re.compile(r"^>?\s*Fresh review:\s*(ran|skipped)\b,?\s*(.*)$")
    CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
    CASE_CAP_USD = 5
    CONFIRMED = "the assumed default, confirmed when landing"
    # The lists `sdlc.py`'s `cases_note()` puts after `ran, <passed> of <cases>`, each `<word>: …`.
    CASES_NOTE_LISTS = {"failed": "failed", "environment": "environment",
                        "passed on rerun": "passed_on_rerun"}  # fmt: skip


    def read_cases_note(folder: Path) -> dict | None:

### Call 22

Command:
    grep -n "^def _build_report\|^def _review\|^def _change\|^def _escalated\|^def _run\b\|^def _round\|^def _verified\|^NAME\|^PAGING\|^def _gate\b\|^def _record\b\|^def _decision" -A6 tests/factory_helpers.py | head -120; sed -n 640,653p tests/test_factory_decisions.py; sed -n 225,241p tests/test_factory_decisions.py
Exit: 0
Output:
    def test_the_approver_settles_one_default_and_escalates_another(tmp_path, capsys) -> None:


    PAGING = (
        "- DECISION: [default] Page the drafts list at 50?\n"
        "  - OPTION: 50 — one screen's worth; long lists need a second page\n"
        "  - OPTION: 100 — fewer pages; a slower first paint\n"
        "  - WHY: the spec's list view shows 50\n"
    )
    PAGING_LEDGER = (
        "- [ ] D1 (builder round 1, default): Page the drafts list at 50?\n"
        "  - OPTION: 50 — one screen's worth; long lists need a second page\n"
        "  - OPTION: 100 — fewer pages; a slower first paint\n"
        "  - WHY: the spec's list view shows 50\n"
    )


    def _ledger_text(root: Path) -> str:

### Call 23

Command:
    grep -n "directed" tests/test_factory_decisions.py | head -20; grep -rn "def test.*directed" tests/*.py | head
Exit: 0
Output:
    tests/test_factory_agent.py:2115:def test_an_unvouched_directed_record_delivers_nothing(tmp_path, capsys, monkeypatch) -> None:
    tests/test_machine.py:1773:def test_a_redirected_command_holds_its_slot(tmp_path, capfd, monkeypatch) -> None:

### Call 24

Command:
    grep -n "\"decided\"" tests/test_factory_*.py | head -10
Exit: 0
Output:
    tests/test_factory_agent.py:1483:        ("decided", "builder", 1, 1, "build"), ("decided", "builder", 2, 1, "rework"),
    tests/test_factory_agent.py:1671:    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decision)
    tests/test_factory_decisions.py:86:    assert (d1["decided"], d1["answer"], d1["text"]) == (
    tests/test_factory_decisions.py:128:    assert (d2["superseded_by"], d2["decided"], d2["open"], d2["answer"]) == (
    tests/test_factory_decisions.py:156:        ("decided", ["- DECISION: [default] Page at 50.\n"], "D1", "decided"),
    tests/test_factory_decisions.py:174:    if case == "decided":
    tests/test_factory_decisions.py:204:    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    tests/test_factory_decisions.py:273:         "decided": False, "open": True, "answer": None, "superseded_by": None,
    tests/test_factory_decisions.py:277:         "decided": True, "open": False, "answer": "30 days", "superseded_by": None,
    tests/test_factory_decisions.py:687:@pytest.mark.parametrize("case", ["blocking", "decided", "superseded", "unknown", "twice"])

### Call 25

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "unbuilt_answers_reads or run_from_before_built or ask_reads_an_unbuilt or ask_names_the_build" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'unbuilt_answers'
    E       AttributeError: module 'factory_under_test' has no attribute 'unbuilt_answers'
    ______________ test_ask_reads_an_unbuilt_answer_it_was_not_passed ______________
        def test_ask_reads_an_unbuilt_answer_it_was_not_passed(tmp_path, capsys) -> None:
            passed: one answered before, never built, still says `rebuild`; the ids passed are still
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': 'ESCALATE', 'items': [], 'gate': None, ...}
    E       assert (0 == 0 and 'ship' == 'rebuild'
    E
    E         - rebuild
    E         + ship)
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': 'READY', 'items': [], 'gate': None, ...}
    E       assert ('rebuild', '/sdlc:ship 008') == ('rebuild', '...ry:build 008')

### Call 26

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "unbuilt or ask or run_from_before" 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': 'READY', 'items': [], 'gate': None, ...}
    E       assert ('rebuild' == 'rebuild'
    E
    E           rebuild and '/sdlc-factory:build 008' == '/sdlc:ship 008'
    E
    E         - /sdlc:ship 008
    E         + /sdlc-factory:build 008)
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': 'ESCALATE', 'items': [], 'gate': None, ...}
    E       assert ('rebuild' == 'ship'
    E
    E         - ship
    E         + rebuild)
    E       AssertionError: assert [{'id': 'D1',...': 'changed'}] == []
    E
    E         Left contains 2 more items, first extra item: {'id': 'D1', 'source': 'code round 1', 'question': 'Soft delete or hard?', 'why': 'changed'}
    E         Use -v to get more diff
    FAILED tests/test_factory_decisions.py::test_ask_says_rebuild_when_an_answer_overturns_a_default
    FAILED tests/test_factory_decisions.py::test_ask_says_rebuild_for_a_reviewer_s_default_never_built
    FAILED tests/test_factory_decisions.py::test_a_run_from_before_built_lines_reads_its_loop_answers_built
    3 failed, 20 passed, 149 deselected in 3.81s

### Call 27

Command:
    sed -n 10840,10880p plugins/factory/scripts/factory.py; grep -n "def record_answer\|def read_answered\|ANSWERED_RE\|def answered_path" plugins/factory/scripts/factory.py; grep -n "directing" plugins/factory/scripts/run_state.py | head
Exit: 0
Output:
            out["evidence"] = evidence._record_evidence(
                root, folder, target, session, task, calls, replaced
            )
        # Whether a reviewer's session could run its commands, from its own stream: its line in
        # `runs/unrun` dropped, and added only when this run's session couldn't (419 R7).
        if role in REVIEWERS and task in (*reviewing, "mend", "land-mend"):
            why = unrun_reply(calls, reply)
            _note_unrun(root, folder, target, why)
            if why:
                out["unrun"] = why
        if mending:
            landed = task in LAND_TASKS
    1826:ANSWERED_RE = re.compile(r"^ANSWERED: (D\d+)\s*$")
    1830:def answered_path(folder: Path, n: int) -> Path:
    1840:def read_answered(folder: Path, n: int) -> dict | None:
    1850:    ids = [m.group(1) if (m := ANSWERED_RE.match(x)) else None for x in lines[:-1]]
    1856:def record_answer(root: Path, folder: Path, report: Path, decided: str, before: str | None) -> bool:
    251:    out["directing"] = [d["id"] for d in out["directions"]] + [a["id"] for a in out["again"]]
    390:    elif unreviewed and out["directing"] and not (gate and gate["current"] == "FAIL"):
    415:    elif out["directing"]:

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    t = p.read_text()
    t = t.replace('''    "- [x] D17 (builder round 1, blocking): Use v2? → decided: approved @ fig-v12\\n"
    )''', '''    "- [x] D17 (builder round 1, blocking): Use v2? → decided: approved @ fig-v12\\n"
        "- [x] D18 (code round 1, blocking): Hide the badge? → decided: yes\\n"
        "- [x] D19 (code round 1, blocking): Bold the title? → decided: no\\n"
    )''')
    t = t.replace('''    (folder / "build" / "round-3.directed.md").write_text("DIRECTED: D7\\n", encoding="utf-8")
        return root, folder''', '''    (folder / "build" / "round-3.directed.md").write_text("DIRECTED: D7\\n", encoding="utf-8")
        # What a first `agent --task decided` leaves (456 D1): an answered record, vouched or not.
        answered = factory.answered_text(["D18"], "report")
        factory._vouch(root, folder, factory.answered_path(folder, 2), answered)
        factory.answered_path(folder, 2).write_text(answered, encoding="utf-8", newline="\\n")
        factory.answered_path(folder, 3).write_text(
            factory.answered_text(["D19"], "report"), encoding="utf-8", newline="\\n"
        )
        return root, folder''')
    t = t.replace('''        ("D17", "changed"),  # a version approved is an answer
        ], got''', '''        ("D17", "changed"),  # a version approved is an answer
            ("D19", "changed"),  # its answered record is unvouched
        ], got''')
    t = t.replace('''    builder's own kept default."""
        root, folder = _unbuilt_fixture(tmp_path)''', '''    builder's own kept default. D1: a vouched answered record builds a changed answer too."""
        root, folder = _unbuilt_fixture(tmp_path)''')
    # old tests changed by R3
    t = t.replace('''    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D3")[1]
        assert out["next"] == "rebuild" and out["then"] == "/sdlc:ship 008", out''', '''    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D3")[1]
        assert out["next"] == "rebuild" and out["then"] == "/sdlc-factory:build 008", out''')
    t = t.replace('''    """137 R14: with a line open, `decide`; once all are answered, an answer that isn't the kept
        default means a rebuild, by `build` for an ESCALATE and by ship for a READY."""''', '''    """137 R14: with a line open, `decide`; once all are answered, an answer that isn't the kept
        default means a rebuild, by `build` for an ESCALATE and, 456 R3, for a READY too."""''')
    t = t.replace('''    """218: a reviewer's default confirmed, with no later builder report saying it built it, is a
        call the build never made: `rebuild`, naming it, by `build` for an ESCALATE and by ship for a
        READY. The builder's own default confirmed still means ship."""
        root = _reviewer_default(tmp_path, capsys)
        _answer(root, "D1", factory.KEPT_ANSWER)
        _answer(root, "D2", factory.KEPT_ANSWER)
        out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
        assert out["next"] == "ship" and out["unbuilt"] == [], out
        code, out''', '''    """218: a reviewer's default confirmed, with no later builder report saying it built it, is a
        call the build never made: `rebuild`, naming it, by `build` for an ESCALATE and, 456 R3, for a
        READY too. The builder's own default confirmed is never unbuilt."""
        root = _reviewer_default(tmp_path, capsys)
        _answer(root, "D1", factory.KEPT_ANSWER)
        _answer(root, "D2", factory.KEPT_ANSWER)
        code, out''')
    t = t.replace('''        {"id": "D2", "source": "security round 1", "question": "Guard the sensitive paths? "
             "Assuming yes."}
        ], out  # fmt: skip
        path = root / ".sdlc" / "work" / NAME / "decision.md"
        path.write_text(path.read_text().replace("DECISION: ESCALATE", "DECISION: READY"))
        out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")[1]
        assert (out["next"], out["then"]) == ("rebuild", "/sdlc:ship 008"), out''', '''        {"id": "D2", "source": "security round 1", "question": "Guard the sensitive paths? "
             "Assuming yes.", "why": "kept"}
        ], out  # fmt: skip
        path = root / ".sdlc" / "work" / NAME / "decision.md"
        path.write_text(path.read_text().replace("DECISION: ESCALATE", "DECISION: READY"))
        out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")[1]
        assert (out["next"], out["then"]) == ("rebuild", "/sdlc-factory:build 008"), out''')
    p.write_text(t)
    EOF
    grep -n '"/sdlc:ship 008"' tests/test_factory_decisions.py
Exit: 0
Output:
    965:        assert (out["next"], out["then"]) == ("rebuild", "/sdlc:ship 008"), out
    2754:        assert "/sdlc:ship 008" in said, said

### Call 29

Command:
    sed -n 940,966p tests/test_factory_decisions.py
Exit: 0
Output:
        (`confirm`), never as escalated; the kept default answered means ship, any other rebuild,
        then `/sdlc:ship`."""
        root = _carried(tmp_path, capsys, "- CONFIRM: D1: 50 a page; the landing's yes is enough\n")
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
        code, out = _run(capsys, factory.cmd_ask, root, "008", None)
        assert code == 0 and out["decision"] == "READY", out
        [item] = out["items"]
        assert (item["id"], item["escalated"]) == ("D1", None), item
        assert item["confirm"] == "50 a page; the landing's yes is enough", item
        words = factory.KEPT_ANSWER if answer == "kept" else "100 a page"
        path = root / ".sdlc" / "work" / NAME / "decisions.md"
        path.write_text(path.read_text().replace("- [ ] D1", "- [x] D1").replace(
            "at 50?", f"at 50? → decided: {words}"))  # fmt: skip
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
        assert code == 0, out
        if answer == "kept":
            assert out["next"] == "ship", out
        else:
            assert (out["next"], out["then"]) == ("rebuild", "/sdlc:ship 008"), out

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    t = p.read_text()
    t = t.replace('''        assert (out["next"], out["then"]) == ("rebuild", "/sdlc:ship 008"), out''','''        assert (out["next"], out["then"]) == ("rebuild", "/sdlc-factory:build 008"), out''')
    t = t.replace('''    (`confirm`), never as escalated; the kept default answered means ship, any other rebuild,
        then `/sdlc:ship`."""''','''    (`confirm`), never as escalated; the kept default answered means ship, any other rebuild,
        then, 456 R3, `/sdlc-factory:build`."""''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_decisions.py tests/test_factory_agent.py tests/test_land.py plugins/factory/scripts/landing.py >/dev/null; uv run --group dev pytest -q tests/test_factory_decisions.py -n 4 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Output:
    172 passed in 10.98s
    [This command modified 1 file you've previously read: tests/test_factory_decisions.py. Call Read before editing.]

### Call 31

Command:
    grep -n "^def cmd_snapshot" -A34 plugins/factory/scripts/factory.py | head -50; grep -n "REPLY_RE\|^def evidence_record\|^def evidence_path" -A8 plugins/factory/scripts/evidence.py | head -50
Exit: 0
Output:
    192-# What a record never holds (round 1, security C1): a credential a call printed or named, each
    193-# shape written as `REDACTED`, in its command and in all of its output before the tail is cut, so a
    194-# key block cut in half is still found. A record is committed and pushed: a secret in it is in the
    195-# history for good. Conservative: any name holding a secret's word is a secret's, a suffix after
    196-# the word included (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`), but for `tokens`, a count of them
    --
    335:def evidence_record(folder: Path, target: Path) -> Path | None:
    336-    """The evidence record of the reply at `target` in change `folder`: `build/<kind>-<n>.md`'s is
    337-    `build/<kind>-<n>.evidence.md`, `reviews/<kind>-<n>/<role>.md`'s is
    338-    `build/<kind>-<n>.<role>.evidence.md` for a role that runs the change, `<kind>` `round` or
    339-    `land`. None for any other file."""
    340:    m = REPLY_RE.match(target.relative_to(folder).as_posix())
    341-    if not m or (m.group(1) == "build") == bool(m.group(4)):
    342-        return None
    343-    if m.group(4) and m.group(4) not in RUNS_THE_CHANGE:
    344-        return None
    345-    role = f".{m.group(4)}" if m.group(4) else ""
    346-    return folder / "build" / f"{m.group(2)}-{m.group(3)}{role}.evidence.md"
    347-
    348-

### Call 32

Command:
    grep -n "VERSION_RE\|^def \|^FENCE\|fence" scripts/factory_records.py | head -120; grep -n "^VERSION_RE\|^def unfenced_lines" -A22 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    552-> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
    553-> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
    554-> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
    --
    8843:def unfenced_lines(text: str) -> Iterator[str]:
    8844-    """Each line of `text` outside a fenced code block, as `split_draft()` reads a fence: it
    8845-    opens on three or more backticks or tildes, closes only on the same character, at least as
    8846-    long, with nothing after it, and one that never closes runs to the end (228 R8). The fence
    8847-    lines themselves are never yielded."""
    8848-    fence = None
    8849-    for line in text.splitlines():
    8850-        m = FENCE_MARK_RE.match(line)
    8851-        if fence:
    8852-            if (
    8853-                m
    8854-                and m.group(1)[0] == fence[0]
    8855-                and len(m.group(1)) >= len(fence)
    8856-                and not m.group(2).strip()
    8857-            ):
    8858-                fence = None

### Call 33

Command:
    grep -n "^def needs_of\|^def answered\|^def column\|^def decide_step" scripts/sdlc.py
Exit: 0
Output:
    7548:def needs_of(rec: dict) -> list[str]:
    7690:def decide_step(rec: dict) -> str | None:
    7701:def answered(rec: dict) -> bool:
    7718:def column(entry: dict) -> str:

### Call 34

Command:
    grep -n "^FENCE_MARK_RE" plugins/factory/scripts/factory.py; grep -n "^def unfenced_lines" -A26 plugins/factory/scripts/factory.py | tail -8; grep -n "^import\|^from" scripts/factory_records.py
Exit: 0
Output:
    8888:FENCE_MARK_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
    8910-            yield line
    8911-
    8912-
    8913-def split_draft(reply: str) -> tuple[str | None, str, str | None]:
    8914-    """A spec-writer's reply as (preamble, draft, questions). The draft runs from the first bare
    8915-    `---` line, its frontmatter's opening, up to the last bare `---` after the frontmatter's
    8916-    closing that sits outside a fenced block; the questions are what follows that line. A fence
    8917-    closes only on its own character, at least as long, so a `---` inside one is the draft's text.
    42:from __future__ import annotations
    44:import getpass
    45:import hashlib
    46:import json
    47:import re
    48:import tempfile
    49:import time
    50:from collections import Counter
    51:from datetime import UTC, datetime, timedelta
    52:from fractions import Fraction
    53:from pathlib import Path

### Call 35

Command:
    sed -n 8895,8912p plugins/factory/scripts/factory.py; grep -n "Iterator" scripts/factory_records.py | head -3
Exit: 0
Output:
        lines themselves are never yielded."""
        fence = None
        for line in text.splitlines():
            m = FENCE_MARK_RE.match(line)
            if fence:
                if (
                    m
                    and m.group(1)[0] == fence[0]
                    and len(m.group(1)) >= len(fence)
                    and not m.group(2).strip()
                ):
                    fence = None
            elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                fence = m.group(1)
            else:
                yield line


    821:def unfenced_lines(text: str) -> Iterator[str]:

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    t = t.replace('''                fence = None
            elif m:
                fence = m.group(1)
            else:
                yield line


    def _vouched_record''','''                fence = None
            elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                fence = m.group(1)
            else:
                yield line


    def _vouched_record''')
    t = t.replace("from pathlib import Path\n", "from collections.abc import Iterator\nfrom pathlib import Path\n", 1)
    p.write_text(t)
    EOF
    grep -n "^from collections" scripts/factory_records.py
Exit: 0
Output:
    50:from collections import Counter
    53:from collections.abc import Iterator

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    old = '''def reading(folder: Path) -> dict:'''
    assert old in t
    t = t.replace(old, '''def reading(folder: Path, ledger: Path | None = None) -> dict:''')
    t = t.replace('''    pending, assumed or a decision line, and `specifying`, whether its spec is under way
        (`specifying()`). A look line is current only while it names the newest round and the
        current decision gives it word for word. Never raises."""
        found = {"decision": None, "reconsider": False, "pending": [], "assumed": [],
                 "ledger_lines": 0, "problems": [], "reasons": [], "looks": [],
                 "specifying": False, "findings": []}  # fmt: skip''', '''    pending, assumed or a decision line, and `specifying`, whether its spec is under way
        (`specifying()`). A look line is current only while it names the newest round and the
        current decision gives it word for word. `unbuilt`, the answers the build doesn't follow
        (`unbuilt()`), and `patch`, the newest patch round (`patch_reading()`), each read with the
        records `ledger` (456 R4): with none, no directed record or patch round counts. Never
        raises."""
        found = {"decision": None, "reconsider": False, "pending": [], "assumed": [],
                 "ledger_lines": 0, "problems": [], "reasons": [], "looks": [],
                 "specifying": False, "findings": [], "unbuilt": [], "patch": None}  # fmt: skip''')
    t = t.replace('''    if garbled:
            found["problems"].append(GARBLED_LEDGER)
        found["specifying"] = specifying(folder)
        return found''', '''    if garbled:
            found["problems"].append(GARBLED_LEDGER)
        found["specifying"] = specifying(folder)
        found["unbuilt"] = unbuilt(folder, ledger)
        found["patch"] = patch_reading(folder, ledger)
        return found''')
    p.write_text(t)
    EOF
    grep -n "reading(folder" scripts/factory_records.py scripts/sdlc.py scripts/board.py
Exit: 0
Output:
    scripts/factory_records.py:736:def reading(folder: Path, ledger: Path | None = None) -> dict:
    scripts/factory_records.py:804:    found["patch"] = patch_reading(folder, ledger)
    scripts/factory_records.py:941:def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    scripts/factory_records.py:1080:def card_reading(folder: Path, problems: list[str], ledger: Path | None = None) -> dict:
    scripts/factory_records.py:1145:    read = reading(folder)
    scripts/sdlc.py:14092:        seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}
    scripts/board.py:502:        entry.update(sdlc.factory_records.card_reading(folder, problems, ledger))

### Call 38

Command:
    sed -n 1140,1155p scripts/factory_records.py; sed -n 14085,14096p scripts/sdlc.py
Exit: 0
Output:
            "assumed": assumed, "cost": cost(folder), "reconsider": read["reconsider"],
            "ledger_lines": ledger_lines, "reasons": read["reasons"], "looks": read["looks"],
            "accept": accept_verdict(folder), "specifying": read["specifying"],
            "findings": read["findings"],
        }  # fmt: skip


    def accept_verdict(folder: Path) -> str | None:
            # A gate run by hand (`gate`) says whether the build as it stands is green; a factory
            # run's gate is its own while it builds, and at `test` the hand gate clears a `gate` reason.
            folder = Path(root, rec["dir"])
            hand = not (folder / "runs").is_dir() or rec["stage"] == "test"
            rec["gate"] = hand_gate(folder, home, a["trunk"]) if hand else None
            # What it needs from the person, by the rules the board reads (`needs_of()`); a factory
            # run's decision and ledger only where it ran, and nothing but the two answers kept.
            seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}
            reading = rec | seen | {
                "problems": rec["errors"] + seen["problems"],
                "spec_filled": "spec.md" in rec["artifacts"] and "spec.md" not in rec["unfilled"],
                # A landing stopped before its commit; one stopped after is in the ready list.

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    t = t.replace('''    read = reading(folder)
        return {''','''    read = reading(folder, ledger)
        return {''')
    t = t.replace('''        "findings": read["findings"],
        }  # fmt: skip


    def accept_verdict''','''        "findings": read["findings"], "unbuilt": read["unbuilt"], "patch": read["patch"],
        }  # fmt: skip


    def accept_verdict''')
    p.write_text(t)
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    t = t.replace('''        seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}''','''        # The records ledger vouches for what the build was sent and a patch round (456 R4).
            ledger = _ledger_dir(home) / factory_records.RECORDS_LEDGER if _ledger_dir(home) else None
            seen = (
                factory_records.reading(folder, ledger)
                if (folder / "runs").is_dir()
                else {"problems": []}
            )''')
    p.write_text(t)
    EOF
    grep -n "^def _ledger_dir" -A8 scripts/sdlc.py; sed -n 14040,14075p scripts/sdlc.py | grep -n "home" 
Exit: 0
Output:
    4729-    """The git common dir, where the factory's records ledger lives; None outside a repo."""
    4730-    return git_common_dir(root)
    4731-
    4732-
    4733-# A landed change's deploy until it is done (448): `{<change>: {state, command?, line?, exit?,
    4734-# why?, at}}` in the git common dir, state like the caches, never in a tree. Close writes
    4735-# `pending` under `_main_lock()` with its `Close` commit and rewrites it after the deploy; the
    4736-# person's `deployed` removes it. `state` is `pending`, `owed` or `failed`; a done deploy has none.
    1:                          "direction": direction_open(home, cfg),
    3:                          "changes": _stalled_changes(root, home, a),
    4:                          "deploys": deploys_of(home)}))  # fmt: skip
    6:    a["ready"] = ready_to_close(root) + held_by_rebase(home)
    7:    a["deploys"] = deploys_of(home)
    9:    cfg = load_config(home)[0]
    15:        a["problems"].append({"dir": "git.base", "detail": trunk_refusal(home, None)})
    18:        ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), cfg["release"]["remote"]
    23:        rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
    26:    deadline = _park_deadline_at(home, a["trunk"])
    27:    loop_idle = _loop_reading(home)
    28:    stall = _stall_reading(home)

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    t = t.replace('''        ledger = _ledger_dir(home) / factory_records.RECORDS_LEDGER if _ledger_dir(home) else None
    ''','''        where = _ledger_dir(home)
            ledger = where / factory_records.RECORDS_LEDGER if where else None
    ''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''    elif stage == "plan" and rec.get("tier") == 2 and rec.get("spec_filled"):
            needs.append("approve its spec")
        if stage in ("build", "test"):
            needs += findings
        return needs'''
    assert old in t
    t = t.replace(old, '''    elif stage == "plan" and rec.get("tier") == 2 and rec.get("spec_filled"):
            needs.append("approve its spec")
        if stage == "test":
            # An answer the build doesn't follow, READY or ESCALATE alike (456 R5): a patch round
            # builds it, so none is the person's while one runs; a stopped one is.
            patch = rec.get("patch") or {}
            if patch.get("state") == "stopped":
                needs.append(f"patch round {patch['round']} stopped: {patch.get('why')}")
            if (unbuilt := rec.get("unbuilt")) and patch.get("state") != "running":
                needs.append("build answers " + ", ".join(u["id"] for u in unbuilt))
        if stage in ("build", "test"):
            needs += findings
        return needs''')
    t = t.replace('''    `build` (stopped or not) and at `test` (READY or ESCALATE), each open finding in `findings`,
        `read finding D<n>`, which stops nothing but is the person's to read (378 R9)."""''', '''    `build` (stopped or not) and at `test` (READY or ESCALATE), each open finding in `findings`,
        `read finding D<n>`, which stops nothing but is the person's to read (378 R9). Before the
        findings, at `test` for either decision (456 R5): a stopped patch round (`patch`,
        `factory_records.patch_reading()`), `patch round <k> stopped: <why>`, and, while no patch round
        runs, the answers the build doesn't follow (`unbuilt`), `build answers D<n>, …`."""''')
    old = '''    if stage == "test" and entry["mode"] == "factory":
            ready = entry.get("decision") == "READY" or answered(entry)'''
    assert old in t
    t = t.replace(old, '''    if stage == "test" and entry["mode"] == "factory":
            # A patch round under way builds the person's answers (456 R5): the factory's, not theirs.
            if (entry.get("patch") or {}).get("state") == "running":
                return "building"
            ready = entry.get("decision") == "READY" or answered(entry)''')
    t = t.replace('''    factory change at `test` with no decision, a restart cut short, too; a factory change at''', '''    factory change at `test` with no decision, a restart cut short, or a patch round running, 456,
        too; a factory change at''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 42

Command:
    sed -n 1075,1112p scripts/board.py; grep -n "answered" scripts/board.html | head
Exit: 0
Output:
            return f"{step} for {what}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
        if "gate it green" in (entry.get("needs") or []):
            # A `gate` reason alone is left: the hand gate, green on the change as it stands, clears it.
            return f"sdlc.py gate {entry['id']}, once its gate's fault is fixed"
        if ids:
            return f"{decide}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
        if entry.get("decision") and stage == "test":
            return "/sdlc:ship, or /sdlc-factory:land with the others ready"
        if entry["mode"] == "factory" and stage in ("design", "build") and entry.get("built"):
            return "the factory is building it: wait for its decision"
        # A spec the factory is drafting (319): never a second one by hand.
        if landing.get("kind") == "spec":
            if landing.get("paused"):
                return (
                    "answer the spec draft's question in the session running /sdlc-factory:spec "
                    f"{entry['id']} (rerun it if that session ended)"
                )
    138:.badge.answered { color: var(--accent); }
    781:  if (c.stage === "test" && c.decision === "ESCALATE" && !c.answered) flags.push(h("div", { class: "flag" }, "the approver escalated it to you"));
    787:    c.answered ? h("span", { class: "badge answered" }, "escalated: answered") : null,

### Call 43

Command:
    grep -n "^function h\b\|function h(" -A14 scripts/board.html | head -20; sed -n 776,790p scripts/board.html; sed -n 590,600p scripts/board.py
Exit: 0
Output:
      const chip = decisionWord(c);
      const badges = [
        c.gate && c.gate.current ? h("span", { class: c.gate.verdict === "PASS" ? "badge gate-green" : "badge gate-red" },
          c.gate.verdict === "PASS" ? "gate green" : "gate red") : null,
        c.rebasing ? h("span", { class: "badge rebasing" }, "rebasing") : null,
        c.answered ? h("span", { class: "badge answered" }, "escalated: answered") : null,
        c.opened_by === "autopilot" ? h("span", { class: "badge autopilot" }, "autopilot") : null,
        chip ? h("span", { class: "badge" }, chip) : null,
      ].filter(Boolean);
            {"owed": None, "live": None, "autopilot_held": False},
        )
        entry.update(fields)
        entry["stalled"] = sdlc.stalled_of(entry)
        # What it needs from the person, by the rules `status` reads too, and whether an escalation
        # is answered: read from its files on every request, never stamped.
        entry["needs"] = sdlc.needs_of(entry)
        entry["answered"] = sdlc.answered(entry)
        entry["next"] = next_action(entry)
        entry["column"] = sdlc.column(entry)
        return entry

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    t = p.read_text()
    old = '''    entry["needs"] = sdlc.needs_of(entry)
        entry["answered"] = sdlc.answered(entry)
        entry["next"] = next_action(entry)
        entry["column"] = sdlc.column(entry)
        return entry'''
    assert old in t
    t = t.replace(old, '''    entry["needs"] = sdlc.needs_of(entry)
        entry["answered"] = sdlc.answered(entry)
        entry.update(unbuilt_row(entry))
        entry["next"] = next_action(entry)
        entry["column"] = sdlc.column(entry)
        return entry


    # The card's row for answers the build doesn't follow (456 R6), and its hover, one line an answer.
    UNBUILT_ROW = "Answers not built · build it first"


    def unbuilt_row(entry: dict) -> dict:
        """`unbuilt_row`, the row's text, and `unbuilt_hover`, `D<n> (<source>): <question>` for each
        answer, at `test` while `unbuilt` (`factory_records.unbuilt()`) names any; None and [] else."""
        found = entry.get("unbuilt") or [] if entry.get("stage") == "test" else []
        return {
            "unbuilt_row": UNBUILT_ROW if found else None,
            "unbuilt_hover": [f"{u['id']} ({u['source']}): {u['question']}" for u in found],
        }''')
    old = '''    if "gate it green" in (entry.get("needs") or []):'''
    assert old in t
    t = t.replace(old, '''    if stage == "test" and (entry.get("patch") or {}).get("state") == "running":
            # A patch round under way (456 R5): the factory's, as a landing in flight is.
            return (
                f"the factory is patching it, in patch round {entry['patch']['round']}: wait for it, "
                f"or /sdlc-factory:build {entry['id']} if its session ended"
            )
        if stage == "test" and entry.get("unbuilt"):
            # Answers the build doesn't follow (456 R6): a patch round builds them first.
            return f"/sdlc-factory:build {entry['id']} builds them, then /sdlc-factory:land"
        if "gate it green" in (entry.get("needs") or []):''', 1)
    p.write_text(t)
    p = Path("scripts/board.html")
    t = p.read_text()
    old = '''  if (c.stage === "test" && c.decision === "ESCALATE" && !c.answered) flags.push(h("div", { class: "flag" }, "the approver escalated it to you"));'''
    assert old in t
    t = t.replace(old, old + '''
      if (c.unbuilt_row) {
        // Answers the build doesn't follow (456 R6): the row, its hover one line an answer.
        const row = h("div", { class: "flag", title: (c.unbuilt_hover || []).join("\\n") });
        row.textContent = c.unbuilt_row;
        flags.push(row);
      }''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    t = p.read_text()
    t = t.replace('''    found = entry.get("unbuilt") or [] if entry.get("stage") == "test" else []''','''    found = (entry.get("unbuilt") or []) if entry.get("stage") == "test" else []''')
    p.write_text(t)
    EOF
    sed -n 1395,1420p tests/test_board.py; sed -n 1986,2000p tests/test_board.py; grep -n "def _ledger_vouch\|RECORDS_LEDGER\|_vouch" tests/test_board.py | head
Exit: 0
Output:
        _escalated(repo, "023-esc-back", "build")
        stopped = _worktree(repo, "024-stop-shipped", 1, "shipped", commit=["src/c.py"], factory=True)
        _write(stopped / factory.STOPPED, factory.stop_text("024", "rerun", STOP_PROBLEMS))
        pending = _worktree(repo, "025-pend-shipped", 1, "shipped", commit=["src/d.py"], factory=True)
    def test_an_answered_escalation_is_ready_to_ship(repo) -> None:
        """R5: every ledger line ticked and no Reconsider section: Ready to ship, marked answered."""
        folder = _escalated(repo, "040-esc-done", "test", commit=["src/done.py"])
        _write(folder / "decisions.md", TICKED)
        card = _cards(repo)["040-esc-done"]
        assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)
        assert card["problems"] == [] and card["ledger_lines"] == 2, "R1 is no ledger line"
        _write(
            folder / "decisions.md",
            TICKED + "- [ ] D3 (approver, blocking): which store?\n"
            "- [ ] D4 (builder round 1, default): CSV\n- [ ] D5 (code round 1, default): UTC\n",
        )
        card = _cards(repo)["040-esc-done"]
        assert card["column"] == "needs-you" and card["answered"] is False
        assert card["needs"] == ["decide D3", "confirm 2 defaults"]
    4965:    ledger = repo / ".git" / records.RECORDS_LEDGER

### Call 46

Command:
    sed -n 1970,1985p tests/test_board.py; uv run --group dev pytest -q tests/test_board.py tests/test_sdlc.py -n 6 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Output:
    TICKED = (
        "# Decisions\n\n"
        "- [x] D1 (code round 1, blocking): keep drafts 30 days? → decided: 30\n"
        "- [x] D2 (builder round 1, default): page at 50 → decided: 50\n"
        "- [x] R1 (person, restart): try the other store\n"
    )


    @pytest.mark.portable
            why = "sdlc.py close failed: run /sdlc:close 030 by hand to see why"
    FAILED tests/test_board.py::test_an_escalation_names_the_decision_it_still_needs_first
    FAILED tests/test_board.py::test_a_factory_run_shows_its_rounds_decision_and_ledger
    FAILED tests/test_board.py::test_status_lists_a_stopped_landing_under_needs_you
    FAILED tests/test_board.py::test_an_answered_escalation_is_ready_to_ship - As...
    FAILED tests/test_board.py::test_a_malformed_open_line_keeps_the_escalation
    FAILED tests/test_board.py::test_a_written_spec_at_plan_needs_the_person - As...
    FAILED tests/test_board.py::test_status_ends_with_needs_you - AssertionError:...
    FAILED tests/test_board.py::test_each_factory_signal_counts_only_at_its_stage
    FAILED tests/test_board.py::test_status_reads_a_malformed_open_line_as_a_problem
    9 failed, 809 passed, 68 skipped in 36.32s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_board.py -n 6 2>&1 | grep -E "^E  " | head -30
Exit: 0
Output:
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:
    E         {'028-esc-answered': ('needs-you', '/sdlc-factory:build 028 builds them, then /sdlc-factory:land')} != {'028-esc-answered': ('ready', '/sdlc:ship, or /sdlc-factory:land with the others ready')}
    E         Use -v to get more diff
    E       AssertionError: assert ('needs-you',..., D2'], False) == ('ready', [], True)
    E
    E         At index 0 diff: 'needs-you' != 'ready'
    E         Use -v to get more diff
    E       AssertionError: assert (['fix: decisi...swers D1, D2'] == ['fix: decisi...s a decision']
    E
    E         Left contains one more item: 'build answers D1, D2'
    E         Use -v to get more diff)
    E       AssertionError: a READY with an unticked default is not the person's
    E       assert (['build answers D1'] == []
    E
    E         Left contains one more item: 'build answers D1'
    E         Use -v to get more diff)
    E       AssertionError: assert (['fix: decisi...swers D1, D2'] == ['fix: decisi...s a decision']
    E
    E         Left contains one more item: 'build answers D1, D2'

### Call 48

Command:
    grep -n "TICKED\|→ decided" tests/test_board.py | head -40
Exit: 0
Output:
    118:           "- [x] D1 (code round 1, default): CSV or JSON → decided: CSV\n"
    176:           "- [x] D1 (code round 1, default): CSV or JSON → decided: CSV\n"
    1425:    _write(answered / "decisions.md", TICKED)
    1649:           "- [x] D1 (code round 1, default): page at 50 → decided: 50\n"
    1657:    _write(folder / "decisions.md", TICKED)
    1977:TICKED = (
    1979:    "- [x] D1 (code round 1, blocking): keep drafts 30 days? → decided: 30\n"
    1980:    "- [x] D2 (builder round 1, default): page at 50 → decided: 50\n"
    1989:    _write(folder / "decisions.md", TICKED)
    1995:        TICKED + "- [ ] D3 (approver, blocking): which store?\n"
    2001:    _write(folder / "decisions.md", TICKED)
    2012:    _write(folder / "decisions.md", TICKED + f"- [ ] D3 (approver round 1, look): {look}\n")
    2017:        TICKED + f"- [x] D3 (approver round 1, look): {look} → decided: seen\n",
    2056:    _write(folder / "decisions.md", TICKED + "- [ ] D3 which store, blocking?\n")
    2103:    _write(done / "decisions.md", TICKED)
    2107:        TICKED + "- [ ] D3 (approver, blocking): which store?\n"
    2177:    _write(folder / "decisions.md", TICKED + "- [ ] D3 which store, blocking?\n")
    3121:    ticked = line.replace("[ ]", "[x]").rstrip() + " → decided: seen\n"
    4818:        "- [x] D2 (code round 1, finding): R4 names no table. → decided: seen\n",

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    old = '''    _write(folder / "decision.md", "DECISION: ESCALATE\\n\\nThe spec leaves the retention open.\\n")
        return folder


    @pytest.mark.portable
    def test_each_factory_signal_counts_only_at_its_stage(repo) -> None:'''
    assert old in t
    t = t.replace(old, '''    _write(folder / "decision.md", "DECISION: ESCALATE\\n\\nThe spec leaves the retention open.\\n")
        _write(folder / "build" / "patch-1.md", BUILT_ALL)
        return folder


    # A patch report saying the answers `TICKED` and its kin give are built (456 R1), so a fixture's
    # ticked answers read as the build's, not as answers it doesn't follow.
    BUILT_ALL = "Patched.\\n" + "".join(f"- BUILT: D{n}: built\\n" for n in range(1, 10))


    @pytest.mark.portable
    def test_each_factory_signal_counts_only_at_its_stage(repo) -> None:''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py -n 6 2>&1 | grep -E "^E  |^FAILED" | head -30
Exit: 0
Output:
    E       assert ('■ Needs you: 4' == '■ Needs you: 3'
    E
    E         - ■ Needs you: 3
    E         ?              ^
    E         + ■ Needs you: 4
    E         ?              ^)
    E       AssertionError:     003  T2 test      32d  draft-export                 decision decisions intent  · 1 open question(s)  · touched 0m ago
    E                                       003 — Draft export
    E                                       needs you: build answers D1
    E             004  T1 build     32d  draft-purge                  decisions intent  · 1 open question(s)  · touched 0m ago
    E                                       004 — Draft purge
    E                                       needs you: decide D1
    E             031  T1 test      32d  draft-early                  decision intent  · 1 open question(s)  · touched 0m ago
    E                                       031 — draft-early
    E                                       needs you: landing stopped at ship
    E             030  draft-land                   → /sdlc:close 030
    E                                       needs you: landing stopped at close
    E       assert ['003', 'need...at ship', ...] == ['004', 'need...ped at close']
    E
    E         At index 0 diff: '003' != '004'

### Call 50

Command:
    sed -n 105,125p tests/test_board.py; sed -n 168,182p tests/test_board.py; sed -n 1645,1662p tests/test_board.py
Exit: 0
Output:
            "ended), and fix what its problems name"
        )


    @pytest.mark.portable
    def test_an_escalation_names_the_decision_it_still_needs_first(repo) -> None:
        """2026-11-17-70: the next step follows the `needs you:` line, so an escalation that still
        needs `decide D2` names it before ship or land; one with nothing to decide names ship."""
        folder = _escalated(repo, "033-esc-open", "test", commit=["src/h.py"])
        _write(folder / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): page at 50 → decided: 50\n"
               "- [ ] D2 (builder round 1, blocking): keep drafts 30 days?\n")  # fmt: skip
        card = _cards(repo)["033-esc-open"]
        assert card["needs"] == ["decide D2"] and card["column"] == "needs-you"
        assert card["next"] == (
            "/sdlc-factory:decide 033 for D2, then /sdlc:ship, or /sdlc-factory:land with the others "
            "ready"
        )

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    old = '''           "- [x] D1 (code round 1, default): CSV or JSON → decided: CSV\\n"
               "- [ ] D2 (builder round 2, default): keep the old flag\\n")  # fmt: skip
    '''
    assert t.count(old) == 1
    t = t.replace(old, old + '''    _write(three / "build" / "patch-1.md", BUILT_ALL)  # its answer built (456)
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py tests/test_sdlc.py -n 6 2>&1 | grep -E "^E  |^FAILED|passed" | head -20
Exit: 0
Output:
    818 passed, 68 skipped in 39.63s

### Call 52

Command:
    sed -n 4955,4985p tests/test_board.py; grep -n "^def _status\b" -A16 tests/test_board.py | head -20
Exit: 0
Output:
        gate("build/land-1.gate.md", ["FAIL"])
        gate("build/land-accept.md", ["PASS"], vouch=False)
        unrun = "reviews/round-2/test.md: its commands were refused\n"
    2091:def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    2092-    """`sdlc.py status` run in `root`: what it printed, and the records it printed from."""
    2093-    seen = {}
    2094-    real = sdlc.print_status
    2095-
    2096-    def keep(a: dict) -> None:
    2097-        seen["a"] = a
    2098-        real(a)
    2099-
    2100-    monkeypatch.chdir(root)
    2101-    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
    2102-    monkeypatch.setattr(sdlc, "print_status", keep)
    2103-    capsys.readouterr()
    2104-    assert sdlc.main() == 0
    2105-    return capsys.readouterr().out, seen["a"]
    2106-
    2107-

### Call 53

Command:
    grep -n "^def test_a_factory_run_shows_its_rounds_decision_and_ledger" tests/test_board.py; grep -n "^def _worktree" -A30 tests/test_board.py | grep -n "return\|folder =" | head
Exit: 0
Output:
    158:def test_a_factory_run_shows_its_rounds_decision_and_ledger(repo) -> None:
    8:203-    folder = _change(tree, name, tier, stage, name.split("-", 1)[1])
    20:215-    return folder
    30:225-    folder = _worktree(repo, "009-draft-share", 1, "plan", commit=["src/share.py"])

### Call 54

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- answers the build doesn't follow


    def _vouch(repo: Path, folder: Path, rel: str, text: str) -> None:
        """Record `rel` written in change `folder`, vouched in the records ledger as the script does."""
        records = sdlc.factory_records
        _write(folder / rel, text)
        with (repo / ".git" / records.RECORDS_LEDGER).open("a", encoding="utf-8", newline="\n") as f:
            f.write(records.ledger_line(folder.name, rel, text))


    def _unbuilt_ready(repo: Path, name: str) -> Path:
        """A READY at `test` whose reviewer's default the person answered otherwise at decide."""
        folder = _worktree(repo, name, 2, "test", commit=["src/ready.py"], factory=True)
        _write(folder / "build" / "round-1.md", "Built.\n\n## Evidence\n\n$ ./check.sh\nexit: 0\n")
        _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
        _write(folder / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
        _write(folder / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
        return folder


    @pytest.mark.portable
    def test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you(
        repo, monkeypatch, capsys
    ) -> None:
        """456 R5: at `test`, an answer the build doesn't follow is `build answers D<n>` for a READY
        and an ESCALATE alike, so neither is Ready nor answered; a patch round running silences it
        and makes the column Building; a stopped one is `patch round <k> stopped: <why>`. `status`
        reads the same needs."""
        ready = _unbuilt_ready(repo, "050-ready-unbuilt")
        esc = _escalated(repo, "051-esc-unbuilt", "test", commit=["src/esc.py"])
        _write(esc / "decisions.md", TICKED + "- [x] D12 (code round 1, blocking): Bold? → decided: no\n")
        cards = _cards(repo)
        for name, ids in (("050-ready-unbuilt", "D1"), ("051-esc-unbuilt", "D12")):
            card = cards[name]
            assert card["needs"] == [f"build answers {ids}"], card["needs"]
            assert (card["column"], card["answered"]) == ("needs-you", False), card
        _, a = _status(repo, monkeypatch, capsys)
        seen = {r["dir"].rsplit("/", 1)[-1]: r for r in a["changes"]}
        assert seen["050-ready-unbuilt"]["needs"] == ["build answers D1"]
        assert seen["051-esc-unbuilt"]["needs"] == ["build answers D12"]

        _vouch(repo, ready, "build/patch-1.ask.md", "ANSWER: D1\nBASE-TREE: " + "a" * 40 + "\n")
        card = _cards(repo)["050-ready-unbuilt"]
        assert (card["column"], card["needs"]) == ("building", []), card
        assert card["next"].startswith("the factory is patching it, in patch round 1"), card["next"]
        unvouched = "build/patch-2.ask.md"
        _write(ready / unvouched, "ANSWER: D1\n")
        assert _cards(repo)["050-ready-unbuilt"]["patch"]["round"] == 1, "an unvouched ask opens none"

        _vouch(repo, ready, "build/patch-1.stop.md", "STOP\nWHY: the gate was red three times\n")
        card = _cards(repo)["050-ready-unbuilt"]
        assert card["needs"] == [
            "patch round 1 stopped: the gate was red three times", "build answers D1"
        ], card["needs"]
        assert card["column"] == "needs-you"


    @pytest.mark.portable
    def test_the_card_names_its_unbuilt_answers(repo) -> None:
        """456 R6: the card's row reads `Answers not built · build it first`, its hover one line an
        answer, `D<n> (<source>): <question>`, and its next step names the build then the landing;
        a decision still to make comes first."""
        folder = _unbuilt_ready(repo, "052-ready-row")
        card = _cards(repo)["052-ready-row"]
        assert card["unbuilt_row"] == "Answers not built · build it first"
        assert card["unbuilt_hover"] == ["D1 (code round 1): page at 50"]
        assert card["next"] == "/sdlc-factory:build 052 builds them, then /sdlc-factory:land"
        with (folder / "decisions.md").open("a", encoding="utf-8") as f:
            f.write("- [ ] D2 (code round 1, default): sort by date\n")
        card = _cards(repo)["052-ready-row"]
        assert card["next"].startswith("/sdlc-factory:decide 052"), card["next"]
        _write(folder / "build" / "patch-1.md", "Patched.\n- BUILT: D1: paged at 100\n")
        with (folder / "decisions.md").open("a", encoding="utf-8") as f:
            f.write("")
        _write(folder / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
        card = _cards(repo)["052-ready-row"]
        assert (card["unbuilt_row"], card["unbuilt_hover"], card["column"]) == (None, [], "ready")
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "unbuilt" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: /sdlc-factory:build 052 builds them, then /sdlc-factory:land
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x108aa9d10>('/sdlc-factory:decide 052')
    E        +    where <built-in method startswith of str object at 0x108aa9d10> = '/sdlc-factory:build 052 builds them, then /sdlc-factory:land'.startswith
    1 failed, 1 passed, 546 deselected in 4.66s

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    t = t.replace('''        f.write("- [ ] D2 (code round 1, default): sort by date\\n")''','''        f.write("- [ ] D2 (code round 1, finding): R4 names no table.\\n")''')
    t = t.replace('''    _write(folder / "build" / "patch-1.md", "Patched.\\n- BUILT: D1: paged at 100\\n")
        with (folder / "decisions.md").open("a", encoding="utf-8") as f:
            f.write("")
        _write''','''    _write(folder / "build" / "patch-1.md", "Patched.\\n- BUILT: D1: paged at 100\\n")
        _write''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "unbuilt" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    2 passed, 546 deselected in 4.66s

### Call 56

Command:
    grep -n "def test_ever_vouched_in_is_the_factorys" -A22 tests/test_modules.py; grep -n "^records = \|^factory = \|^RECORDS = \|^FACTORY = " tests/test_modules.py
Exit: 0
Output:
    1761-    row of another change or record, or a garbled line doesn't."""
    1762-    records = _load("factory_records_ever_pin", RECORDS_PY)
    1763-    factory = _load("factory_ever_pin_theirs", FACTORY_PY)
    1764-    ledger = tmp_path / factory.RECORDS_LEDGER
    1765-    monkeypatch.setattr(factory, "_slot_dir", lambda root: tmp_path)
    1766-    folder = tmp_path / "008-reopen-drafts"
    1767-    rows = [
    1768-        "not json",
    1769-        json.dumps({"change": "009-other", "record": "runs/unrun", "sha256": "a"}),
    1770-        json.dumps({"change": folder.name, "record": "runs/unrecorded", "sha256": "a"}),
    1771-        json.dumps({"change": folder.name, "record": "runs/unrun", "from": "x", "sha256": "a"}),
    1772-        json.dumps({"change": folder.name, "record": "runs/unrun", "sha256": "a"}),
    1773-    ]
    1774-    for n in range(len(rows) + 1):
    1775-        ledger.write_text("".join(f"{r}\n" for r in rows[:n]), encoding="utf-8", newline="\n")
    1776-        theirs = factory.ever_vouched(tmp_path, folder, "runs/unrun")
    1777-        assert records.ever_vouched_in(ledger, folder.name, "runs/unrun") == theirs, n
    1778-        assert theirs is (n == len(rows)), n
    1779-    ledger.unlink()
    1780-    assert not records.ever_vouched_in(ledger, folder.name, "runs/unrun")

### Call 57

Command:
    cat >> tests/test_modules.py <<'EOF'


    def test_core_reads_unbuilt_answers_as_the_factorys(tmp_path, capsys, monkeypatch) -> None:
        """456 R4: `factory_records.unbuilt()` reads the R1 and R2 fixtures as `factory.py`'s
        `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record
        counts, erring towards Needs you; `patch_reading()` agrees with `patch_state()`, and with no
        ledger reads no patch round; and `unfenced_lines()` is the factory's on every fence case."""
        import test_factory_decisions as decisions
        from factory_helpers import factory

        records = _load("factory_records_unbuilt_pin", RECORDS_PY)
        root, folder = decisions._unbuilt_fixture(tmp_path / "r1")
        ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
        without = {u["id"] for u in records.unbuilt(folder)}
        assert without - {u["id"] for u in factory.unbuilt_answers(root, folder)} == {"D6", "D18"}

        decisions.test_a_run_from_before_built_lines_reads_its_loop_answers_built(
            tmp_path / "r2", capsys, monkeypatch
        )
        folder = tmp_path / "r2" / "repo" / ".sdlc" / "work" / decisions.NAME
        root = folder.parents[2]
        ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
        assert [u["id"] for u in records.unbuilt(folder, ledger)] == ["D3"]

        ask = factory.patch_path(folder, 1, "ask")
        ask.write_text("ANSWER: D3\n", encoding="utf-8", newline="\n")
        assert records.patch_reading(folder, ledger) is factory.patch_state(root, folder) is None
        factory._vouch(root, folder, ask, "ANSWER: D3\n")
        assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
        assert factory.patch_state(root, folder)["state"] == "running"
        assert records.patch_reading(folder) is None, "no ledger: no patch round counts"
        stop = factory.patch_path(folder, 1, "stop")
        stop.write_text("WHY: red\n", encoding="utf-8", newline="\n")
        factory._vouch(root, folder, stop, "WHY: red\n")
        assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
        assert factory.patch_state(root, folder) == {"round": 1, "state": "stopped", "why": "red"}

        cases = ["a\n```\nb\n```\nc", "~~~~\nx\n~~~\ny\n~~~~\nz", "```text\nnever closed", "``` `x`\nk"]
        for text in cases:
            assert list(records.unfenced_lines(text)) == list(factory.unfenced_lines(text)), text
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "unbuilt or shared_name" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    2 passed, 155 deselected in 4.07s

### Call 58

Command:
    sed -i '' 's/def test_core_reads_unbuilt_answers_as_the_factorys(/def test_core_reads_unbuilt_answers_as_the_factory_does(/' tests/test_modules.py && ls tests/test_modules.py-* 2>/dev/null; uv run --group dev ruff check --fix scripts/ plugins/factory/scripts/ tests/ 2>&1 | tail -5; uv run --group dev ruff format scripts/ plugins/factory/scripts/ tests/ 2>&1 | tail -1; uv run --group dev pytest -q tests/test_modules.py tests/test_board.py tests/test_sdlc.py tests/test_factory_decisions.py -n 6 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Output:
    (eval):1: no matches found: tests/test_modules.py-*
    5211 |     cards = _cards(repo)
    5212 |     for name, ids in (("050-ready-unbuilt", "D1"), ("051-esc-unbuilt", "D12")):
         |

    Found 4 errors (1 fixed, 3 remaining).
    2 files reformatted, 193 files left unchanged
    E       AssertionError: only autopilot.py calls these; they should move: ['unbuilt_defaults']
    E       assert not ['unbuilt_defaults']
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[autopilot]
    1 failed, 1148 passed, 68 skipped in 49.02s
    [This command modified 2 files you've previously read: tests/test_board.py, scripts/factory_records.py. Call Read before editing.]

### Call 59

Command:
    git grep -n "unbuilt_defaults" -- '*.py' '*.md' | grep -v "^.sdlc/work"; uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ 2>&1 | grep -E "^[a-z].*:[0-9]+:[0-9]+" 
Exit: 0
Output:
    .sdlc/retros/2026-11-22.md:302:| plugins/factory/scripts/factory.py::unbuilt_defaults | commits | 2 | — | — |
    .sdlc/retros/2026-11-22.md:303:| plugins/factory/scripts/factory.py::unbuilt_defaults | lines | 25 | — | — |
    plugins/factory/scripts/autopilot.py:843:    default a reviewer or the approver raised that no later build made (`unbuilt_defaults()`,
    plugins/factory/scripts/autopilot.py:865:    if unbuilt := factory.unbuilt_defaults(folder, open_lines):
    plugins/factory/scripts/factory.py:4005:def unbuilt_defaults(folder: Path, lines: list[dict]) -> list[dict]:
    tests/test_factory_decisions.py:1215:    assert factory.unbuilt_defaults(folder, factory.read_ledger(folder)) is not None

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    f = Path("plugins/factory/scripts/factory.py")
    t = f.read_text()
    start = t.index("def unbuilt_defaults(folder: Path, lines: list[dict]) -> list[dict]:")
    end = t.index("\n\n\n", start) + 3
    func = t[start:end]
    t = t[:start] + t[end:]
    f.write_text(t)
    func = func.replace("unfenced_lines(", "factory.unfenced_lines(").replace("BUILT_RE.match", "factory.BUILT_RE.match")
    func = func.replace("`cmd_ask()` passes the defaults the person kept (`KEPT_ANSWER`), autopilot's `hold_causes()`\n    the open ones it would answer.", "`hold_causes()` passes the open ones autopilot would answer, kept here, its one caller, since\n    `cmd_ask()` reads `factory.unbuilt_answers()` (456).")
    a = Path("plugins/factory/scripts/autopilot.py")
    s = a.read_text()
    s = s.replace("factory.unbuilt_defaults(folder, open_lines)", "unbuilt_defaults(folder, open_lines)")
    i = s.index("def hold_causes(")
    # find decorator lines above? insert before def hold_causes
    s = s[:i] + func + s[i:]
    a.write_text(s)
    t2 = Path("tests/test_factory_decisions.py").read_text()
    t2 = t2.replace("    assert factory.unbuilt_defaults(folder, factory.read_ledger(folder)) is not None\n", "")
    Path("tests/test_factory_decisions.py").write_text(t2)
    EOF
    grep -n "def unbuilt_defaults" -B3 -A12 plugins/factory/scripts/autopilot.py | head -24
Exit: 0
Output:
    835-    return {**out, "results": results, "place": "ready"}
    836-
    837-
    838:def unbuilt_defaults(folder: Path, lines: list[dict]) -> list[dict]:
    839-    """The defaults among the ledger's `lines` the build never made (218): a line a builder raised
    840-    is its own build, but one a reviewer or the approver raised counts as built only when a
    841-    builder report of a later round (`build/round-<R>.md`, R past the round its `source` names)
    842-    holds a `- BUILT: D<n>` line for it, outside a code fence (`factory.unfenced_lines()`, 228 R8).
    843-    `hold_causes()` passes the open ones autopilot would answer, kept here, its one caller, since
    844-    `cmd_ask()` reads `factory.unbuilt_answers()` (456). Each as its id, source and question."""
    845-    built: dict[str, int] = {}
    846-    for path in sorted((folder / "build").glob("round-*.md")):
    847-        m = re.fullmatch(r"round-(\d+)\.md", path.name)
    848-        if not m:
    849-            continue
    850-        for line in factory.unfenced_lines(path.read_text(encoding="utf-8")):

### Call 61

Command:
    grep -n "^import re\|^from pathlib" plugins/factory/scripts/autopilot.py; uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ 2>&1 | grep -E "^[A-Z]+[0-9]+|-->" | head
Exit: 0
Output:
    32:import re
    40:from pathlib import Path
    E501 Line too long (120 > 100)
        --> plugins/factory/scripts/factory.py:4086:101

### Call 62

Command:
    sed -n 4080,4089p plugins/factory/scripts/factory.py
Exit: 0
Output:
        any ` @ <version>` dropped, neither `KEPT_ANSWER` nor `CONFIRMED`) or a *kept default* a role
        other than the builder raised (218). Built when a builder report of a round past the one its
        `source` names, or any patch report, holds an unfenced `- BUILT: D<n>` line for it; a changed
        answer also when a vouched directed record names it (`record_directed()`), or a vouched
        answered record (`record_answer()`, which a first `agent --task decided` writes in its place,
        456 D1): the answer a builder was sent in the loop, which is how a run from before the `BUILT`
        rule reads its loop answers built (R2). Settled, superseded, look and finding lines never are. Each as `{id, source,
        question, why}`, `why` `changed` or `kept`, in id order."""
        rounds, patched = built_lines(folder)
        directed: set[str] | None = None

### Call 63

Command:
    uv run --group dev ruff check scripts/ plugins/factory/scripts/ tests/ 2>&1 | tail -2; uv run --group dev pytest -q tests/test_modules.py tests/test_autopilot.py tests/test_factory_decisions.py -n 6 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Output:
    All checks passed!
    461 passed in 33.76s

### Call 64

Command:
    grep -n "kept\|carried" plugins/factory/scripts/landing.py | sed -n 1,200p | grep -v "^\s*#" | awk -F: '$1>600 && $1<1700' 
Exit: 0
Output:
    1325:        add("fixed", f"{CARRIED_SAID}: {carried['ask']}")
    1326:    # What a landing review kept goes back to its builder at the next landing, the person's
    1327:    # `yes, with a change` (311 R3); kept again after that fix, it is shipped by hand.
    1328:    if kept := kept_at_landing(folder):
    1329:        said = f"the landing review kept {len(kept['lines'])} change(s) in land-{kept['round']}"
    1330:        if kept["tried"]:
    1331:            j = _fix_tried(folder, kept["round"])
    1334:            add("kept", f"{said}: answer yes, with a change to send them to its builder")
    1427:    dispositions and confirmations, for the agents' nits to file, for a fix carried from an
    1475:        "its undone notes carried, filed as bugs or nits, or dropped" if len(filed) == 2
    1476:        else f"its undone notes carried, filed as {filed[0]}s or dropped" if filed
    1477:        else "its undone notes carried or dropped"
    1487:    if any(c.get("carried") for c in batch):
    1488:        parts.append("its carried fixes made again as shown")
    1537:    what its last landing review kept and the offer of it as the fix (`kept`, 311 R4), the fix it
    1538:    carries from an earlier landing (`carried`, `carried_fix()`, 400 R3), whether
    1578:            "kept": kept_at_landing(folder), "carried": carried_fix(worktree, folder),
    1673:    kept, gone, dropping, fenced = [], [], False, False
    1683:            kept.append(line)
    1685:        register.write_text("".join(kept), encoding="utf-8", newline="\n")

### Call 65

Command:
    sed -n 762,775p plugins/factory/scripts/landing.py; sed -n 815,828p plugins/factory/scripts/landing.py; sed -n 1533,1545p plugins/factory/scripts/landing.py; sed -n 1570,1585p plugins/factory/scripts/landing.py; sed -n 1300,1316p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
            if "probe" in kinds:
                entry["probe"] = signals[kinds.index("probe")]
            # Only a change `train --begin` brings up to date carries the key (415).
        `land-check` (a change it excludes, or one with skills' cases in scope, a person's step,
        a signal from the host's probe, 365 R10, a fix carried from an earlier landing, 400 R6, or
        a config of its own that sets what a close runs, a `commands` signal, 452 R10,
        held), then `train --begin --by autopilot` and
        `train --run`; a train stop the loop can't take is ended with `train --stop`, which puts
        every change not landed back, and those are held."""
        held, results, kinds = {}, [], {}
        for name in names:
            mine = state["changes"][name]
            tree = Path(mine["worktree"])
            folder = tree / factory.work_rel(tree) / name
            # A current `PASS`, `precheck`'s during the build (308 R10), needs no run before the
            # train, which runs the checks again as stacked.
            if (
                factory.landing._checks_now(folder, tree)[0]
                and factory.landing._accept_state(tree, folder) != "PASS"
            ):

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)

    rep('''    add("resolved", *resolution_signals(worktree, folder, cfg))
        if list(folder.glob("build/land-*.ask.md")):
            add("fixed", LANDING_FIXED)
        # A fix an earlier landing's put-back took off the branch, made again by this train (400 R3).
        if carried := carried_fix(worktree, folder):
            add("fixed", f"{CARRIED_SAID}: {carried['ask']}")
        # What a landing review kept goes back to its builder at the next landing, the person's
        # `yes, with a change` (311 R3); kept again after that fix, it is shipped by hand.
        if kept := kept_at_landing(folder):
            said = f"the landing review kept {len(kept['lines'])} change(s) in land-{kept['round']}"
            if kept["tried"]:
                j = _fix_tried(folder, kept["round"])
                excluded.append(f"{said} after a fix asked for those of land-{j}: ship it by hand")
            else:
                add("kept", f"{said}: answer yes, with a change to send them to its builder")
    ''', '''    add("resolved", *resolution_signals(worktree, folder, cfg))
        # What the build doesn't follow yet, which a patch round builds before the landing (456 R7).
        add("unbuilt", *unbuilt_signals(worktree, folder))
    ''')
    rep('''    the base branch's tip (preflight's `ci`), and the changes its last landing review kept
        (`kept_at_landing()`, 311 R3), and a fix it carries from an earlier landing (`carried_fix()`,
        400 R3). The exclusions
        are an irreversible path the approver proposed no way back for, a bug it proposed that
        `bad_bugs()` refuses, and changes a landing review kept again after a fix (`_fix_tried()`).''', '''    the base branch's tip (preflight's `ci`), and what the build doesn't follow yet
        (`unbuilt_signals()`, 456 R7). The exclusions
        are an irreversible path the approver proposed no way back for, and a bug it proposed that
        `bad_bugs()` refuses.''')
    rep('''    "assumed", "settled", "resolved", "fixed", "kept", "unreviewed", "auto_off", "undone", "checks",''',
        '''    "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",''')
    rep('''        if carried := c.get("carried"):
                lines.append(f"  Carried fix: {carried['ask']}: {carried['words']}")
            if kept := c.get("kept"):
                lines += listed(f"Kept by the landing review (land-{kept['round']})", kept["lines"])
                lines.append(f"  Offered as the fix: {kept['offer']}")
    ''', '')
    rep('''    recover:` lines, the agents' nits to file, by their `shown` line, what its last landing
        review kept, with the offer of them as the fix (`kept_at_landing()`, 311 R4), the fix it
        carries from an earlier landing (`Carried fix:`, 400 R3), and for an escalation how each of its
        reasons was cleared."""''', '''    recover:` lines, the agents' nits to file, by their `shown` line, and for an escalation how
        each of its reasons was cleared."""''')
    rep('''            "kept": kept_at_landing(folder), "carried": carried_fix(worktree, folder),
    ''', '')
    rep('''    what its last landing review kept and the offer of it as the fix (`kept`, 311 R4), the fix it
        carries from an earlier landing (`carried`, `carried_fix()`, 400 R3), whether''', '''    whether''')
    rep('''    if any(c.get("carried") for c in batch):
            parts.append("its carried fixes made again as shown")
    ''', '')
    rep('''    dispositions and confirmations, for the agents' nits to file, for a fix carried from an
        earlier landing (400 R3), for a far-behind''', '''    dispositions and confirmations, for the agents' nits to file, for a far-behind''')
    # kept_at_landing: drop tried and offer
    rep('''        lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
            tried = _fix_tried(folder, k) is not None
            return {"round": k, "lines": lines, "offer": "; ".join(lines), "tried": tried}''', '''        lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
            return {"round": k, "lines": lines}''')
    rep('''def kept_at_landing(folder: Path) -> dict | None:
        """What the newest landing round with a reply kept, for the next landing to offer as the fix
        (311 R1): `{round, lines, offer, tried}`, each line `<role>: <change>` as the reviewer asked
        it (`read_verified()`), `offer` the lines on one line, joined by `; `, and `tried` whether a fix
        already followed a kept round (`_fix_tried()`). None when that round kept nothing, or its
        `verified.md` is missing or doesn't read (the mend's business, never an offer). An empty
        round a stack opened is passed over."""''', '''def kept_at_landing(folder: Path) -> dict | None:
        """What the newest landing round with a reply kept (311 R1), for a patch round to build (456
        R9): `{round, lines}`, each line `<role>: <change>` as the reviewer asked it
        (`read_verified()`). None when that round kept nothing, or its `verified.md` is missing or
        doesn't read (the mend's business). An empty round a stack opened is passed over."""''')
    # add unbuilt_signals before land_signals
    rep('''def land_signals(
        folder: Path,''', '''def unbuilt_signals(root: Path, folder: Path) -> list[str]:
        """What the build doesn't follow yet, each an `unbuilt` signal (456 R7), so a batch holding
        one never passes itself: the answers `unbuilt_answers()` returns; the newest landing round's
        kept lines (`kept_at_landing()`) while no patch round opened since names that round; a fix
        carried from an earlier landing (`carried_fix()`) while no done patch round names it as its
        direction; and a newest patch round that stopped. Each names the patch round as the way on."""
        build = f"/sdlc-factory:build {folder.name.split('-', 1)[0]}"
        out = []
        if found := factory.unbuilt_answers(root, folder):
            ids = ", ".join(u["id"] for u in found)
            out.append(f"answers the build doesn't follow: {ids}: {build} builds them")
        asks = factory.patch_asks(root, folder)
        if kept := kept_at_landing(folder):
            named = {k["round"] for ask in asks.values() for k in ask["kept"]}
            if f"land-{kept['round']}" not in named:
                out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
                           f"land-{kept['round']}: {build} builds them")  # fmt: skip
        if carried := carried_fix(root, folder):
            done = [k for k in asks if factory.vouched(root, folder, factory.patch_path(folder, k, "done"))]
            if not any(carried["ask"] in asks[k]["directions"] for k in done):
                out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
                           "builds it")  # fmt: skip
        state = factory.patch_state(root, folder)
        if state and state["state"] == "stopped":
            out.append(f"patch round {state['round']} stopped: {state['why']}: {build} again")
        return out


    def land_signals(
        folder: Path,''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py >/dev/null; grep -n "_fix_tried\|LANDING_FIXED\|CARRIED_SAID" plugins/factory/scripts/landing.py
Exit: 0
Output:
    286:LANDING_FIXED = "a fix was made while landing"
    290:CARRIED_SAID = "a fix asked at an earlier landing is carried, to be made again"
    2666:            why = f"landed by={by_}, and {LANDING_FIXED}: the gate is the person's"
    5290:            if _fix_tried(folder, n) is not None
    5319:def _fix_tried(folder: Path, k: int) -> int | None:
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 67

Command:
    sed -n 2655,2672p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if by_:
            cfg, _ = factory.load_config(root)
            if LANDING_RESOLVED in resolution_signals(root, folder, cfg):
                why = f"landed by={by_}, and {LANDING_RESOLVED}: no landing review has passed it"
                plain = (
                    "the landing passed itself, but it resolved a conflict that no landing "
                    "review has passed: read the resolution (runs/land-resolved names the files), "
                    f"then /sdlc:close {num} by hand"
                )
                return _close_stopped(root, folder, why, plain)
            if list(folder.glob("build/land-*.ask.md")):
                why = f"landed by={by_}, and {LANDING_FIXED}: the gate is the person's"
                plain = (
                    "the landing passed itself, but a fix was made while it landed, which only you "
                    f"may pass: read the fix (build/land-<n>.ask.md says what was asked), then "
                    f"/sdlc:close {num} by hand"
                )
                return _close_stopped(root, folder, why, plain)

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)
    rep('''        if list(folder.glob("build/land-*.ask.md")):
                why = f"landed by={by_}, and {LANDING_FIXED}: the gate is the person's"
                plain = (
                    "the landing passed itself, but a fix was made while it landed, which only you "
                    f"may pass: read the fix (build/land-<n>.ask.md says what was asked), then "
                    f"/sdlc:close {num} by hand"
                )
                return _close_stopped(root, folder, why, plain)
    ''', '')
    rep('''

    # A fix the person asked for at landing: new behaviour, a signal for the rest of the change's life.
    LANDING_FIXED = "a fix was made while landing"


    # The signal for a fix a change carries from an earlier landing, its id after it (400 R3).
    CARRIED_SAID = "a fix asked at an earlier landing is carried, to be made again"
    ''', '')
    # land_verdict R19
    rep('''    resolved = (folder / "runs" / "land-resolved").is_file()
        fixed = factory.land_ask(folder, n) is not None
        rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
        wanted = list(run["reviewers"]) if resolved or fixed else ["behaviour"]''', '''    # Every reviewer at the run's depth only for a resolved conflict (456 R19): an old fix's ask
        # file is read as none, since the landing never edits code.
        resolved = (folder / "runs" / "land-resolved").is_file()
        rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
        wanted = list(run["reviewers"]) if resolved else ["behaviour"]''')
    rep('''           "resolved": resolved, "fixed": fixed, "gate": gate, "accept": accept,''', '''           "resolved": resolved, "gate": gate, "accept": accept,''')
    rep('''        num, kept = folder.name.split("-", 1)[0], len(verified["kept"])
            # Back to the factory: the next landing offers the kept lines as the fix (311), unless a
            # fix already followed a kept round, the one try a kept change gets.
            why = (
                f"the landing review kept {kept} change(s) again after a fix: ship it by hand with "
                f"/sdlc:ship {num}"
                if _fix_tried(folder, n) is not None
                else f"the landing review kept {kept} change(s): rerun /sdlc-factory:land {num} and "
                "answer yes, with a change, which offers them as the fix"
            )
            out["next"], out["problems"] = "stop", [why]''', '''        num, kept = folder.name.split("-", 1)[0], len(verified["kept"])
            # Back to the factory (456 R19): a patch round builds the kept lines, then it lands.
            why = (
                f"the landing review kept {kept} change(s): build them with /sdlc-factory:build "
                f"{num}, then land it"
            )
            out["next"], out["problems"] = "stop", [why]''')
    i = t.index("def _fix_tried(folder: Path, k: int) -> int | None:")
    j = t.index("\n\n\ndef ", i) + 3
    t = t[:i] + t[j:]
    p.write_text(t)
    EOF
    grep -n "fixed\b\|after a resolved conflict or a fix" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    2335:            plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
    2359:            plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
    2811:    changed (`fixed`) into the change's commit through `_amend_record()`, so the new `HEAD` is
    2816:    saying the fix (`_say_fixed()`, 311 R8), and the paths listed in `build/land-<round>.fixed`,
    2818:    the fix it made and reports it `fixed` (415). An untracked path
    2838:        fixed = [p for xy, p in entries if xy != "??" and not p.startswith(rel)]
    2840:        fixed += [p for _, p in entries if p in {rel + doc for doc in FIX_DOCS}]
    2854:        fixed += new
    2863:            if not fixed
    2872:        made_now = bool(fixed)

### Call 69

Command:
    grep -n "^LAND_FIX_CARRIED\|^def _carry_fix\|^def carried_fix\|^TRAIN_STEPS\|^RUN_STEPS\|^def _train_eject\|^def _train_stop" plugins/factory/scripts/landing.py
Exit: 0
Output:
    4143:LAND_FIX_CARRIED = "runs/land-fix-carried"
    4146:def _carry_fix(tree: Path, folder: Path, fix: dict | None) -> str | None:
    4165:def carried_fix(root: Path, folder: Path) -> dict | None:
    4198:def _train_eject(main: Path, state: dict, ident: str) -> int:
    4240:def _train_stop(main: Path, state: dict) -> int:
    4302:TRAIN_STEPS = (
    4310:RUN_STEPS = {

### Call 70

Command:
    grep -n "fix" plugins/factory/scripts/landing.py | grep -v "prefix\|fixed\b" | awk -F: '$1>4300 || ($1>3380 && $1<4140)' | head -40
Exit: 0
Output:
    3607:    soon as its change is stacked, before the gate, by `train`'s `fix` step. Or why not."""
    3608:    if fixes and by != "person":
    3609:        return {}, ("train --begin --fix needs --by person: a fix is asked for in the person's "
    3611:    # A fix an earlier landing's put-back carried (400 R4): made only after the person's yes.
    3615:        if got := carried_fix(tree, tree / factory.work_rel(tree) / r["change"]):
    3619:        return {}, (f"{name} carries the fix {ask} from an earlier landing: only the person's yes "
    3622:    for item in fixes:
    3626:            return {}, f"--fix names {ident}, which isn't in the batch"
    3628:            return {}, (f"--fix gives {at['change']} two fixes: {stored[at['change']]['ask']}, "
    3631:        if read_fix_words(tree / factory.work_rel(tree) / at["change"], ask) is None:
    3632:            return {}, (f"{ask} isn't a `- [x] {ask} (person, fix): …` line in {at['change']}'s "
    3758:    # 2. Each stacked on the one before it; a fix the person asked for made once its change sits
    3778:            mine["stacked"] = head  # a fix amended in: what is above re-stacks on it
    3779:        fix = _fix_of(state, name)
    3780:        if fix and not fix.get("done"):
    3781:            return done("fix", name, ask=fix["ask"], asked=fix.get("round") is not None)
    4029:                return None  # the newest green build is what the fix is judged against
    4304:    "arbitrate", "mend", "reask", "fix", "close", "stop", "done",
    4309:# names, started together (R10); `fix`'s `--ask` is skipped once `asked`.
    4324:    "fix": (

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:90])
        t = t.replace(old, new)
    def cut(start, endmark="\n\n\ndef "):
        global t
        i = t.index(start)
        j = t.index(endmark, i) + 3
        t = t[:i] + t[j:]

    rep('''    cancel: bool = False,
        fix: list[str] | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        """The landing train.''', '''    cancel: bool = False,
        impacts: list[str] | None = None,
    ) -> int:
        """The landing train.''')
    rep('''    `mend` (as `land-verdicts` names them, in `verdict`), `fix` (the person's fix for a change,
        one `--begin --fix <NNN>=R<n>` each, stored on its entry, once that change sits in the stack,
        before any gate: `land-fix --ask`, unless `asked`, `agent --task land-fix`, `land-fix
        --commit`), `close`''', '''    `mend` (as `land-verdicts` names them, in `verdict`), `close`''')
    rep('''    amended in (its kept resolution with them on a gate's fault, removed on any other, and a fix
        the train stored carried, `runs/land-fix-carried`, 400 R2), and the rest re-stack; `--stop`
        puts every change not landed back, each fix carried the same way, and ends the train (R11).''', '''    amended in (its kept resolution with them on a gate's fault, removed on any other, and an
        unmade fix a state from before 456 stored carried, `runs/land-fix-carried`, 400 R2, 456 R21),
        and the rest re-stack; `--stop` puts every change not landed back, each such fix carried the
        same way, and ends the train (R11).''')
    rep('''    return _train_command(root, begin, by, eject, stop, run, cancel, fix, impacts)''', '''    return _train_command(root, begin, by, eject, stop, run, cancel, impacts)''')
    rep('''    cancel: bool = False,
        fix: list[str] | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        trees''', '''    cancel: bool = False,
        impacts: list[str] | None = None,
    ) -> int:
        trees''')
    rep('''        return _train_begin(main, cfg, begin, by, fix, impacts)''', '''        return _train_begin(main, cfg, begin, by, impacts)''')
    rep('''    by: str | None,
        fix: list[str] | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        if why := factory.by_refusal(main, by):''', '''    by: str | None,
        impacts: list[str] | None = None,
    ) -> int:
        if why := factory.by_refusal(main, by):''')
    rep('''    stored, why = _stored_fixes(picked, by, fix or [])
        if why:
            return factory.emit({"refusals": [why]}, 1)
    ''', '')
    rep('''                          **({"impact": given[r["change"]]} if r["change"] in given else {}),
                              **({"fix": stored[r["change"]]} if r["change"] in stored else {})}''', '''                          **({"impact": given[r["change"]]} if r["change"] in given else {})}''')
    rep('''    if stored:
            out["fixes"] = [{"change": n, "ask": stored[n]["ask"]} for n in state["order"]
                            if n in stored]  # fmt: skip
    ''', '')
    cut("def _stored_fixes(")
    rep('''    # 2. Each stacked on the one before it; a fix the person asked for made once its change sits
    ''', '''    # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
    ''')
    rep('''        fix = _fix_of(state, name)
            if fix and not fix.get("done"):
                return done("fix", name, ask=fix["ask"], asked=fix.get("round") is not None)''', '''        fix = _fix_of(state, name)
            if fix and not fix.get("done"):
                return stopping(UNMADE_FIX.format(name=name, ask=fix["ask"], id=name.split("-")[0]))''')
    rep('''    "arbitrate", "mend", "reask", "fix", "close", "stop", "done",''', '''    "arbitrate", "mend", "reask", "close", "stop", "done",''')
    rep('''# names, started together (R10); `fix`'s `--ask` is skipped once `asked`.''', '''# names, started together (R10).''')
    rep('''    "fix": (
            ("land-fix", "{change}", "--ask", "{ask}"), ("agent", "{change}", "--task", "land-fix"),
            ("land-fix", "{change}", "--commit"),
        ),
    ''', '')
    # carried/_fix_of comments
    rep('''LAND_FIX_CARRIED = "runs/land-fix-carried"
    ''', '''LAND_FIX_CARRIED = "runs/land-fix-carried"


    # A train state written before 456 holding a fix the landing no longer makes (R21): the reading
    # stops on it, and `--stop` or `--eject` carries it (`_carry_fix()`) for a patch round to build.
    UNMADE_FIX = (
        "{name} holds the fix {ask} the landing no longer makes: train --stop, then "
        "/sdlc-factory:build {id}"
    )
    ''')
    # remove fix path functions
    for name in ("def cmd_land_fix(", "def _say_fixed(", "def _fix_untracked_path(", "def _fix_made_path(", "def _not_already_made(", "def _train_fix("):
        cut(name)
    rep('''# The change's own documents a fix at landing may edit, in its folder: an edit to one is the fix,
    # as any edit outside the folder is; the landing's run records beside them never are (350). Never
    # `spec.md`, which no builder edits (`session_edits()`, 400 R12).
    FIX_DOCS = ("checks.md", "plan.md", "intent.md")


    ''', '')
    rep('''    rel = folder.relative_to(tree).as_posix()
        factory._git(tree, "checkout", "-q", kept, "--", rel)
        for doc in FIX_DOCS:
            path = f"{rel}/{doc}"
            if factory._git(tree, "cat-file", "-e", f"{back}:{path}") is not None:
                factory._git(tree, "checkout", "-q", back, "--", path)
            elif (folder / doc).exists():
                factory._git(tree, "rm", "-q", "-f", "--", path)
    ''', '''    rel = folder.relative_to(tree).as_posix()
        factory._git(tree, "checkout", "-q", kept, "--", rel)
    ''')
    p.write_text(t)
    EOF
    grep -n "FIX_DOCS\|_train_fix\|cmd_land_fix\|_say_fixed\|land-fix" plugins/factory/scripts/landing.py
Exit: 0
Output:
    4:branches: `land` (`cmd_land()`, `cmd_land_close()`, `cmd_land_fix()`), `land-check`, `train`
    85:# its round: there before `land-fix --ask`, or with no list from it to tell (252).
    88:    "land-fix --commit"
    286:# `decisions.md`, after the yes, whose id alone `land-fix --ask` takes. Never a shell argument,
    2551:    names: a fix the builder made at landing (`cmd_land_fix()`), staged with the record. An
    3130:    (`FIX_DOCS`) go back to that commit's, or away where it has none, so a landing fix's
    3178:    unmade fix a state from before 456 stored carried, `runs/land-fix-carried`, 400 R2, 456 R21),
    3857:LAND_FIX_CARRIED = "runs/land-fix-carried"
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 72

Command:
    sed -n 1,12p plugins/factory/scripts/landing.py; sed -n 82,92p plugins/factory/scripts/landing.py; sed -n 283,290p plugins/factory/scripts/landing.py; sed -n 2547,2554p plugins/factory/scripts/landing.py; sed -n 3125,3133p plugins/factory/scripts/landing.py
Exit: 0
Output:
    FIX_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, fix\): (.+?)\s*$")


        """The landing's own record (its gate, its review, a resolved conflict's marker, the run's
        costs), written after the change's commit, amended into that commit, so the change lands as
        one commit, and `sdlc.py base` and `close` find the worktree clean. Why not, or None: anything
        dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
        names: a fix the builder made at landing (`cmd_land_fix()`), staged with the record. An
        untracked path outside the folder that the base branch ignores is not counted at all
        (`_base_ignored()`, 405): it can never land, and stays where it is. A tracked one always
        counts."""
    def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
        """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
        it, 422), `git reset --keep`, its records from the
        train's attempt (the gate files, its landing round, its steps) checked out into its folder
        for the caller to record over and amend in: the undo, and why it couldn't. Its own documents
        (`FIX_DOCS`) go back to that commit's, or away where it has none, so a landing fix's
        edit to them goes with the fix's code (400 R1): between the two commits nothing else writes
        them."""
        if factory._rebasing(tree):

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:90])
        t = t.replace(old, new)
    rep("branches: `land` (`cmd_land()`, `cmd_land_close()`, `cmd_land_fix()`), `land-check`, `train`",
        "branches: `land` (`cmd_land()`, `cmd_land_close()`), `land-check`, `train`")
    rep('''# The plain line for a fix at landing that finds an untracked file the builder didn't write in
    # its round: there before `land-fix --ask`, or with no list from it to tell (252).
    FIX_STRAYS = (
        "untracked files the fix didn't write: remove each, or stage it with git add, then rerun "
        "land-fix --commit"
    )''', '''# The plain line for a done patch round amended into a put-back's landing commit that finds an
    # untracked file its builder didn't write: there before the round opened, or with no ask record
    # to tell (252, 456 R18).
    PATCH_STRAYS = (
        "untracked files the patch round didn't write: remove each, or stage it with git add, then "
        "rerun the landing"
    )''')
    rep('''# The person's words for a fix asked at landing: a ticked line the land skill writes at the end of
    # `decisions.md`, after the yes, whose id alone `land-fix --ask` takes. Never a shell argument,
    # where a quote or `$(` in the words breaks the command or runs. The ledger reads past it.''', '''# The person's words for a fix asked at an earlier landing, before 456: a ticked line the land
    # skill wrote at the end of `decisions.md`, whose id a carried fix names (`carried_fix()`). Read
    # for what is in flight, never written now. The ledger reads past it.''')
    rep('''    names: a fix the builder made at landing (`cmd_land_fix()`), staged with the record. An''', '''    names: a done patch round's paths on a change a train put back (456 R18), staged with the
        record. An''')
    rep('''    for the caller to record over and amend in: the undo, and why it couldn't. Its own documents
        (`FIX_DOCS`) go back to that commit's, or away where it has none, so a landing fix's
        edit to them goes with the fix's code (400 R1): between the two commits nothing else writes
        them."""''', '''    for the caller to record over and amend in: the undo, and why it couldn't."""''')
    p.write_text(t)
    EOF
    grep -n "land-fix\|land_fix\|LAND_FIX\|FIX_RE\|FIX_MADE\|\"fix\"\|land_ask\b\|land_ask(" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    8671:    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    8676:    "spec": "spec-writer", "build": "builder", "fix": "builder", "arbitrate": "arbiter",
    8679:    "train-resolve": "resolver", "land-fix": "builder", "land-arbitrate": "arbiter",
    8684:    "spec": "spec", "approve": "build", "rework": "rework", "fix": "gate-fix", "mend": "mend",
    8685:    "land-mend": "mend", "resolve": "land", "train-resolve": "land", "land-fix": "land",
    8696:    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    8700:TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    8704:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    8744:        "fix": {"main": "round rel"},
    8768:        "land-fix": {"main": "ask"},
    8782:    **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
    8783:                         "decided", "resolve", "train-resolve", "land-fix", "land-review",
    9254:COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\.sh$")
    10096:    if task == "fix":
    10099:            prompt_part("fix", "main", round=rnd, rel=rel),
    10509:    ask = land_ask(folder, n)
    10510:    if task == "land-fix":
    10512:            return f"no fix was asked for in landing round {n}: run land-fix --ask first"
    10514:            head + prompt_part("land-fix", "main", ask=ask) + f"\n\n{check_line(folder)}",
    11448:def land_ask(folder: Path, n: int) -> str | None:

### Call 74

Command:
    sed -n 228,240p plugins/factory/scripts/factory.py; grep -n '"--fix"\|land_fix\|"land-fix",$' plugins/factory/scripts/factory.py; grep -n "^@command(\n    \"land-fix\"" plugins/factory/scripts/factory.py; grep -n '^    "land-fix",' -B2 -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    13924:    return landing.cmd_land_fix(root, args.id, args.ask, args.commit)
    13913:@command(
    13914|    "land-fix",
    13912-
    13913-@command(
    13914:    "land-fix",
    13915-    "a fix the person asked for at landing",
    13916-    arg("id"),
    13917-    exclusive(
    13918-        arg("--ask", help="the person's fix in decisions.md (R1): open its round"),
    13919-        arg("--commit", action="store_true", help="amend the builder's fix in"),
    13920-        required=True,
    13921-    ),
    13922-)
    13923-def cli_land_fix(root: Path, args) -> int:
    13924-    return landing.cmd_land_fix(root, args.id, args.ask, args.commit)
    13925-
    13926-
    13927-def main() -> int:
    13928-    _utf8_streams()

### Call 75

Command:
    sed -n 13860,13912p plugins/factory/scripts/factory.py
Exit: 0
Output:
            root,
            args.begin,
            args.by,
            args.eject,
            args.stop,
            args.run,
            args.cancel,
            args.fix,
            args.impact,
        )


    @command(
        "land-verdicts",
        "the landing review, and its next step",
        arg("id"),
        arg("--record", action="store_true", help=f"write a stop to {LAND_STEP.as_posix()}"),
    )
    def cli_land_verdicts(root: Path, args) -> int:
        return landing.cmd_land_verdicts(root, args.id, args.record)

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:90])
        t = t.replace(old, new)
    rep('''    "cases", "land-fix", "ready", "sweep",''', '''    "cases", "ready", "sweep",''')
    rep('''# The land-fix builder's answer, any `FIX:` line, so two that disagree are no answer; only
    # `FIX_MADE` goes on, when the fix it was asked for already holds and it edited nothing.
    FIX_RE = re.compile(r"^FIX: (\\S.*?)\\s*$")
    FIX_MADE = "ALREADY MADE"
    ''', '')
    rep('''    arg(
            "--fix",
            action="append",
            metavar="NNN=R<n>",
            help="with --begin: the person's fix to make, once for each change",
        ),
    ''', '')
    rep('''        args.cancel,
            args.fix,
            args.impact,''', '''        args.cancel,
            args.impact,''')
    rep('''@command(
        "land-fix",
        "a fix the person asked for at landing",
        arg("id"),
        exclusive(
            arg("--ask", help="the person's fix in decisions.md (R1): open its round"),
            arg("--commit", action="store_true", help="amend the builder's fix in"),
            required=True,
        ),
    )
    def cli_land_fix(root: Path, args) -> int:
        return landing.cmd_land_fix(root, args.id, args.ask, args.commit)


    ''', '')
    rep('''    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "fix", "gate", "recheck",''',
        '''    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "recheck",''')
    rep('''    "resolve": "resolve", "train-resolve": "resolve", "land-fix": "fix", "land-review": "review",''',
        '''    "resolve": "resolve", "train-resolve": "resolve", "land-review": "review",''')
    rep('''    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "reask", "land-reask",''', '''    "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "reask", "land-reask",''')
    rep('''    "train-resolve": "resolver", "land-fix": "builder", "land-arbitrate": "arbiter",''',
        '''    "train-resolve": "resolver", "land-arbitrate": "arbiter",''')
    rep('''    "land-mend": "mend", "resolve": "land", "train-resolve": "land", "land-fix": "land",''',
        '''    "land-mend": "mend", "resolve": "land", "train-resolve": "land",''')
    rep('''    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "land-reask",
    )''', '''    "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "land-reask",
    )''')
    rep('''RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")''',
        '''RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve")''')
    rep('''        "land-fix": {"main": "ask"},
    ''', '')
    rep('''                        "replayed": "", "clean": "", "asked": "round ask"},''', '''                        "replayed": "", "clean": ""},''')
    rep('''                         "decided", "resolve", "train-resolve", "land-fix", "land-review",''',
        '''                         "decided", "resolve", "train-resolve", "land-review",''')
    rep('''    ask = land_ask(folder, n)
        if task == "land-fix":
            if ask is None:
                return f"no fix was asked for in landing round {n}: run land-fix --ask first"
            return (
                head + prompt_part("land-fix", "main", ask=ask) + f"\\n\\n{check_line(folder)}",
                folder / "build" / f"land-{n}.md",
                False,
            )
    ''', '')
    rep('''        what = prompt_part("land-review", "rebased", base=base, why=why)
            if ask is not None:
                what = prompt_part("land-review", "asked", round=n, ask=ask)
    ''', '''        what = prompt_part("land-review", "rebased", base=base, why=why)
    ''')
    p.write_text(t)
    EOF
    grep -n "land_ask\b\|land_ask(\|land-fix\|landing builder\|fixed\b" plugins/factory/scripts/factory.py | head -20; grep -n "LAND_TASKS = (" -B8 plugins/factory/scripts/factory.py | head -12
Exit: 0
Output:
    6209:    """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate on its fixed
    6369:# How a hold was admitted (366 R12): by its measured fit, or by its fixed weight.
    6445:    by fit that falls back to its fixed weight rewrites its `weight` (366 R8)."""
    6722:# approved, the base branch's `[autopilot]` fixed at `--begin`, and every change and call.
    6886:    them, never above the fixed one, and once its slots are free it starts only while the CPU is
    6894:    With no measure or no reading as it enters it admits by the fixed weight exactly as before,
    6896:    row say `admitted`; its share stays the fixed weight's (R10). A gate the cores check governs
    6898:    to the fixed weight, which takes one again (370 R1, R5)."""
    6999:                    # No reading now: the fixed weight for the rest of the wait (R8).
    7007:                    print(f"{change}: no CPU reading now, so this step waits on its fixed "
    8683-    "reask": "rerun", "land-reask": "rerun",
    8684-}  # fmt: skip
    8685-# The tasks that are the build in the run's first round and rework after it.
    8686-ROUND_PURPOSE = ("build", "review", "arbitrate", "decided", "direct")
    8687-# The landing's tasks: the builder resolving a rebase's conflicts or making a fix the person asked
    8688-# for, the resolver resolving a train's, the review of the change as it now stands on the base
    8689-# branch, and the mend and the reask of a landing reply `land-verdicts` names. Never steps of the
    8690-# build's loop, so `verdicts` names none.
    8691:LAND_TASKS = (
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 77

Command:
    git grep -n "land_ask" -- plugins scripts tests | head; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''# The landing's tasks: the builder resolving a rebase's conflicts or making a fix the person asked
    # for, the resolver resolving a train's,'''
    assert old in t
    t = t.replace(old, '''# The landing's tasks: the builder resolving a rebase's conflicts, the resolver resolving a train's,''')
    old = "`resolve` (an agent on a conflict), `fix` (the builder on the person's fix), `gate`,"
    assert old in t
    t = t.replace(old, "`resolve` (an agent on a conflict), `gate`,")
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ >/dev/null; uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | grep -E "^[A-Z]+[0-9]+|-->" | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11426:def land_ask_path(folder: Path, n: int) -> Path:
    plugins/factory/scripts/factory.py:11432:def land_ask(folder: Path, n: int) -> str | None:
    plugins/factory/scripts/factory.py:11434:    path = land_ask_path(folder, n)
    scripts/factory_records.py:257:# A fix the person asked for at landing, round <n>, as `factory.py`'s `land_ask_path()` places it,
    scripts/factory_records.py:1852:def land_asks(listing) -> int:
    scripts/retro.py:4646:        fixes += fr.land_asks(listing)
    tests/test_land.py:5485:    assert factory.land_ask(folder, 1) == words
    tests/test_land.py:6187:        factory.land_ask_path(folder, k).parent.mkdir(parents=True, exist_ok=True)
    tests/test_land.py:6188:        factory.land_ask_path(folder, k).write_text(ask + "\n", encoding="utf-8", newline="\n")
    tests/test_modules.py:1402:    "ejections", "land_asks", "LAND_ASK_RE",
    E501 Line too long (154 > 100)
        --> plugins/factory/scripts/factory.py:8687:101
    E501 Line too long (131 > 100)
        --> plugins/factory/scripts/landing.py:1430:101
    F821 Undefined name `TRAIN_STATE`
        --> plugins/factory/scripts/landing.py:2900:20
    E501 Line too long (135 > 100)
        --> plugins/factory/scripts/landing.py:3173:101
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 78

Command:
    git diff plugins/factory/scripts/landing.py | grep "^-" | grep -v "^---" | grep -n "TRAIN_STATE\|^-# \|^-[A-Z_]* = " | head -40
Exit: 0
Output:
    16:-# `decisions.md`, after the yes, whose id alone `land-fix --ask` takes. Never a shell argument,
    17:-# where a quote or `$(` in the words breaks the command or runs. The ledger reads past it.
    28:-CLOSE_HIDDEN = ("Cf", "Zl", "Zp")
    66:-# The change's own documents a fix at landing may edit, in its folder: an edit to one is the fix,
    67:-# as any edit outside the folder is; the landing's run records beside them never are (350). Never
    68:-# `spec.md`, which no builder edits (`session_edits()`, 400 R12).
    69:-FIX_DOCS = ("checks.md", "plan.md", "intent.md")
    276:-# ---------------------------------------------------------------- the landing train
    278:-# `/sdlc-factory:land` lands its batch as a train: each change committed in its worktree (`land`),
    279:-# then stacked on the one before it in `land-check`'s order (`resolve --onto`), the base branch's
    280:-# gate run once at the tip (`gate --land`), a red tip bisected by prefix and the change at fault
    281:-# ejected (`train --eject`), each moved change's landing round reviewed as today (`land-verdicts`),
    282:-# and the changes closed in order (`land --close`, which rebases each onto the base past the
    283:-# `Close` commits before it and runs `sdlc.py close`). `train` is the one reader of the train's
    284:-# state, `TRAIN_STATE` in the git common dir, never in a tree: each reading names the next step and
    285:-# writes the state file alone, with what it derived (a change's pre-train commit, a gate's record,
    286:-# a stacked tree that changed). Branches move only by `resolve --onto`, `land --close`, `--eject`
    287:-# and `--stop`, each printing its undo.
    290:-TRAIN_STATE = "sdlc-factory-train.json"
    367:-# names, started together (R10); `fix`'s `--ask` is skipped once `asked`.

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    old = "\ndef train_path(root: Path) -> Path | None:"
    assert t.count(old) == 1
    block = '''
    # ---------------------------------------------------------------- the landing train
    #
    # `/sdlc-factory:land` lands its batch as a train: each change committed in its worktree (`land`),
    # then stacked on the one before it in `land-check`'s order (`resolve --onto`), the base branch's
    # gate run once at the tip (`gate --land`), a red tip bisected by prefix and the change at fault
    # ejected (`train --eject`), each moved change's landing round reviewed as today (`land-verdicts`),
    # and the changes closed in order (`land --close`, which rebases each onto the base past the
    # `Close` commits before it and runs `sdlc.py close`). `train` is the one reader of the train's
    # state, `TRAIN_STATE` in the git common dir, never in a tree: each reading names the next step and
    # writes the state file alone, with what it derived (a change's pre-train commit, a gate's record,
    # a stacked tree that changed). Branches move only by `resolve --onto`, `land --close`, `--eject`
    # and `--stop`, each printing its undo.


    TRAIN_STATE = "sdlc-factory-train.json"

    '''
    t = t.replace(old, block + old)
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ >/dev/null; uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | grep -E "^[A-Z]+[0-9]+|-->" | head
Exit: 0
Output:
    E501 Line too long (154 > 100)
        --> plugins/factory/scripts/factory.py:8687:101
    E501 Line too long (131 > 100)
        --> plugins/factory/scripts/landing.py:1430:101
    E501 Line too long (135 > 100)
        --> plugins/factory/scripts/landing.py:3190:101
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 80

Command:
    sed -n 8686,8688p plugins/factory/scripts/factory.py; sed -n 1429,1431p plugins/factory/scripts/landing.py; sed -n 3189,3191p plugins/factory/scripts/landing.py
Exit: 0
Output:
    ROUND_PURPOSE = ("build", "review", "arbitrate", "decided", "direct")
    # The landing's tasks: the builder resolving a rebase's conflicts, the resolver resolving a train's, the review of the change as it now stands on the base
    # branch, and the mend and the reask of a landing reply `land-verdicts` names. Never steps of the
        shown, for a host probe's refusal or unread answer approved as shown (365 R9), for the
        dispositions and confirmations, for the agents' nits to file, for a far-behind change brought up to date before its first stack
        (`behind`, 415), and for `How to recover:`, each only when some change in the batch
        once its worktree's print has changed, 400 R8), `accept`, `review`, `arbitrate` and
        `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `stop` (`train --stop`, with its `reason`) or
        `done`.

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    t = t.replace('''# The landing's tasks: the builder resolving a rebase's conflicts, the resolver resolving a train's, the review of the change as it now stands on the base
    # branch, and''', '''# The landing's tasks: the builder resolving a rebase's conflicts, the resolver resolving a
    # train's, the review of the change as it now stands on the base branch, and''')
    p.write_text(t)
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    t = t.replace('''    dispositions and confirmations, for the agents' nits to file, for a far-behind change brought up to date before its first stack
        (`behind`, 415), and''', '''    dispositions and confirmations, for the agents' nits to file, for a far-behind change brought
        up to date before its first stack (`behind`, 415), and''')
    t = t.replace('''    `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `stop` (`train --stop`, with its `reason`) or
        `done`.''', '''    `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `stop`
        (`train --stop`, with its `reason`) or `done`.''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | tail -1; git rm -q --cached plugins/factory/prompts/land-fix.md 2>/dev/null; rm plugins/factory/prompts/land-fix.md; git status --short | head
Exit: 0
Output:
    Found 2 errors.
    D  plugins/factory/prompts/land-fix.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_agent.py

### Call 82

Command:
    git restore --staged plugins/factory/prompts/land-fix.md && git status --short | head -3; uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | grep -E "^[A-Z]+[0-9]+|-->"
Exit: 0
Output:
     D plugins/factory/prompts/land-fix.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
    E501 Line too long (160 > 100)
        --> plugins/factory/scripts/factory.py:8688:101
    E501 Line too long (121 > 100)
        --> plugins/factory/scripts/landing.py:1431:101

### Call 83

Command:
    sed -n 8686,8690p plugins/factory/scripts/factory.py; sed -n 1428,1433p plugins/factory/scripts/landing.py
Exit: 0
Output:
    ROUND_PURPOSE = ("build", "review", "arbitrate", "decided", "direct")
    # The landing's tasks: the builder resolving a rebase's conflicts, the resolver resolving a
    # train's, the review of the change as it now stands on the base branch, and the mend and the reask of a landing reply `land-verdicts` names. Never steps of the
    # build's loop, so `verdicts` names none.
    LAND_TASKS = (
        whose `build` is true, `build_due()`), for failed, inconclusive or skipped cases approved as
        shown, for a host probe's refusal or unread answer approved as shown (365 R9), for the
        dispositions and confirmations, for the agents' nits to file, for a far-behind change brought
        up to date before its first stack (`behind`, 415), and for `How to recover:`, each only when some change in the batch
        has one, and the cases' total ceiling, the sum of each
        change's own cap (313 R16); what the train does (stacked in this order, gated once at the

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    t = t.replace('''# train's, the review of the change as it now stands on the base branch, and the mend and the reask of a landing reply `land-verdicts` names. Never steps of the
    # build's loop, so `verdicts` names none.''', '''# train's, the review of the change as it now stands on the base branch, and the mend and the
    # reask of a landing reply `land-verdicts` names. Never steps of the build's loop, so `verdicts`
    # names none.''')
    p.write_text(t)
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    t = t.replace('''    up to date before its first stack (`behind`, 415), and for `How to recover:`, each only when some change in the batch
        has one, and the cases' total ceiling, the sum of each
        change's own cap''', '''    up to date before its first stack (`behind`, 415), and for `How to recover:`, each only when
        some change in the batch has one, and the cases' total ceiling, the sum of each change's own
        cap''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | tail -1
Exit: 0
Output:
    All checks passed!

### Call 85

Command:
    sed -n 20,35p plugins/factory/prompts/land-review.md; sed -n 60,70p plugins/factory/scripts/autopilot.py; sed -n 186,230p plugins/factory/scripts/autopilot.py; sed -n 1295,1320p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        a signal from the host's probe, 365 R10, a fix carried from an earlier landing, 400 R6, or
        a config of its own that sets what a close runs, a `commands` signal, 452 R10,
        held), then `train --begin --by autopilot` and
        `train --run`; a train stop the loop can't take is ended with `train --stop`, which puts
        every change not landed back, and those are held."""
        held, results, kinds = {}, [], {}
        for name in names:
            mine = state["changes"][name]
            tree = Path(mine["worktree"])
            folder = tree / factory.work_rel(tree) / name
            # A current `PASS`, `precheck`'s during the build (308 R10), needs no run before the
            # train, which runs the checks again as stacked.
            if (
                factory.landing._checks_now(folder, tree)[0]
                and factory.landing._accept_state(tree, folder) != "PASS"
            ):
                result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
                results.append(result)
                if _failed(result) or (result["out"] or {}).get("verdict") not in (None, "PASS"):
                    held[name] = "its acceptance checks didn't pass"

### Call 86

Command:
    sed -n 1320,1345p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        results.append(check)
        out = check["out"] or {}
        for entry in out.get("excluded") or []:
            held[entry["change"]] = "land-check excludes it: " + "; ".join(entry.get("excluded") or [])
        batch = []
        for entry in out.get("batch") or []:
            pairs = list(zip(entry.get("signal_kinds") or [], entry.get("signals") or [], strict=False))
            kinds[entry["change"]] = pairs
            if entry.get("carried"):
                # Autopilot passes no `--fix`: landing it unattended would ship it without the fix the
                # person asked for at an earlier landing (400 R6).
                held[entry["change"]] = ("a fix asked at an earlier landing is carried: only the "
                                         "person's yes makes it")  # fmt: skip
            elif any(k == "cases" for k, _ in pairs):
                held[entry["change"]] = "skills' cases are in its scope: they never run unattended"
            elif any(k == "person" for k, _ in pairs):
                held[entry["change"]] = "a person's step is in it: only the person runs or confirms it"
            elif probed := [s for k, s in pairs if k == "probe"]:
                # The host flagged it before the gate (365 R10): only the person weighs that.
                held[entry["change"]] = "the host's probe flagged it: " + probed[0]

### Call 87

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:90])
        t = t.replace(old, new)
    rep('''RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "fixed": 2,
                    "unreviewed": 2, "issue": 2}  # fmt: skip''', '''RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "unbuilt": 3,
                    "unreviewed": 2, "issue": 2}  # fmt: skip
    # The kinds the landing no longer gives, since it never edits code (456 R7): a host's weight for
    # one is a warning naming it retired, never a refusal.
    RETIRED_RISK = ("fixed", "kept")''')
    rep('''    cfg["risk_weights"], more = _weights({**base_risk, **RISK_FACTORS}, risk, "risk_weights", kinds)
        warnings += more''', '''    retired = {k: v for k, v in risk.items() if k in RETIRED_RISK}
        warnings += [
            f"autopilot.risk_weights.{k} is retired: the landing no longer makes a fix, and what it "
            "weighed is an `unbuilt` signal now (456)"
            for k in retired
        ]
        risk = {k: v for k, v in risk.items() if k not in RETIRED_RISK}
        cfg["risk_weights"], more = _weights({**base_risk, **RISK_FACTORS}, risk, "risk_weights", kinds)
        warnings += more''')
    rep('''        if entry.get("carried"):
                # Autopilot passes no `--fix`: landing it unattended would ship it without the fix the
                # person asked for at an earlier landing (400 R6).
                held[entry["change"]] = ("a fix asked at an earlier landing is carried: only the "
                                         "person's yes makes it")  # fmt: skip
            elif any(k == "cases" for k, _ in pairs):''', '''        if any(k == "cases" for k, _ in pairs):''')
    rep('''    a signal from the host's probe, 365 R10, a fix carried from an earlier landing, 400 R6, or
        a config of its own''', '''    a signal from the host's probe, 365 R10, or a config of its own''')
    p.write_text(t)

    p = Path("plugins/factory/prompts/land-review.md")
    t = p.read_text()
    old = '''

    ## asked

    the builder made a fix the person asked for while landing, in build/land-${round}.md. The person asked: ${ask}'''
    assert old in t
    t = t.replace(old, "")
    p.write_text(t)

    p = Path("scripts/factory_records.py")
    t = p.read_text()
    old = '''    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "fix", "gate", "recheck",'''
    assert old in t
    t = t.replace(old, '''    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "recheck",''')
    p.write_text(t)
    EOF
    sed -n 100,135p scripts/board.py
Exit: 0
Output:
    LAND_LABEL = {
        "checks": "acceptance",
        "cases": "cases",
        "resolve": "resolving",
        "fix": "fixing",
        "mend": "mending",
        "stack": "stacking",
        "wait": "waiting",
        "recheck": "acceptance",
    }
    # The steps whose figures come from the review and gate records history already holds, and those
    # `runs/land-times.jsonl` times. An open-ended step (a conflict, a fix, a mend, a paid case run, a
    # turn in a train) has no typical length: its card shows elapsed time and `running`, never a bar.
    LAND_TIMED = ("gate", "review", "arbitrate")
    LAND_TIMES_STEPS = ("ship", "rebase", "stack", "checks", "recheck", "close")
    LAND_OPEN = ("resolve", "fix", "mend", "cases", "wait")
    # Typical times come from the newest `WINDOW` closed factory changes, and a step's figure at a tier
    # only from `MIN_CHANGES` of them or more. Read once per base-branch tip, kept in memory only.
    WINDOW = 20
    [This command modified 3 files you've previously read: scripts/factory_records.py, plugins/factory/scripts/autopilot.py, plugins/factory/prompts/land-review.md. Call Read before editing.]

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)
    rep('''# commit (`recheck`) at a position of their own after the gate; an agent resolving a conflict or
    # making the person's fix sits at the rebase, as does''', '''# commit (`recheck`) at a position of their own after the gate; an agent resolving a conflict
    # sits at the rebase, as does''')
    rep('''    "fix": 1, "gate": 2, "recheck": 3,''', '''    "gate": 2, "recheck": 3,''')
    rep('''    "fix": "fixing",
        "mend": "mending",''', '''    "mend": "mending",''')
    rep('''# `runs/land-times.jsonl` times. An open-ended step (a conflict, a fix, a mend, a paid case run, a''', '''# `runs/land-times.jsonl` times. An open-ended step (a conflict, a mend, a paid case run, a''')
    rep('''LAND_OPEN = ("resolve", "fix", "mend", "cases", "wait")''', '''LAND_OPEN = ("resolve", "mend", "cases", "wait")''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format scripts plugins/factory/scripts >/dev/null; uv run --group dev ruff check scripts plugins/factory/scripts | tail -1
Exit: 0
Output:
    Found 1 error.

### Call 89

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts | head -8
Exit: 0
Output:
    E501 Line too long (126 > 100)
        --> plugins/factory/scripts/autopilot.py:1311:101
         |
    1309 |     unless its accept record is already a current `PASS` (`precheck`'s, 308), then
    1310 |     `land-check` (a change it excludes, or one with skills' cases in scope, a person's step,
    1311 |     a signal from the host's probe, 365 R10, or a config of its own that sets what a close runs, a `commands` signal, 452 R10,
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^
    1312 |     held), then `train --begin --by autopilot` and

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    t = p.read_text()
    old = '''    a signal from the host's probe, 365 R10, or a config of its own that sets what a close runs, a `commands` signal, 452 R10,
        held), then'''
    assert old in t
    t = t.replace(old, '''    a signal from the host's probe, 365 R10, or a config of its own that sets what a close runs,
        a `commands` signal, 452 R10, held), then''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts plugins/factory/scripts | tail -1
Exit: 0
Output:
    All checks passed!

### Call 91

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_prompts.py tests/test_board.py tests/test_modules.py tests/test_factory_agent.py tests/test_factory_edits.py tests/test_indicators.py tests/test_skills.py tests/test_retro.py 2>&1 | grep -E "^FAILED|^ERROR|passed|failed" | sed 's/ - .*//' | sort | uniq | head -80
Exit: 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-review-asked]
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered
    FAILED tests/test_prompts.py::test_filled_text_is_never_read_as_a_placeholder
    FAILED tests/test_prompts.py::test_the_land_fix_prompt_tells_a_fix_already_made
    FAILED tests/test_train.py::test_a_carried_fix_already_made_is_done_with
    FAILED tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    FAILED tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[eject-made]
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[eject-unreached]
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[stop-made]
    FAILED tests/test_train.py::test_a_put_back_carries_its_fix[stop-unreached]
    FAILED tests/test_train.py::test_a_put_back_takes_a_landing_fixs_documents_with_its_code
    FAILED tests/test_train.py::test_a_train_fix_already_made_goes_on_to_the_gate
    FAILED tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate
    FAILED tests/test_train.py::test_a_train_makes_a_fix_for_each_change_before_the_gate
    FAILED tests/test_train.py::test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate

### Call 92

Command:
    mkdir -p /tmp/sdlc456 && cat > /tmp/sdlc456/cut.py <<'EOF'
    """Delete top-level defs (with their decorators and leading comment block) by name from a file."""
    import re, sys
    from pathlib import Path
    path, names = Path(sys.argv[1]), set(sys.argv[2:])
    lines = path.read_text().splitlines(keepends=True)
    starts = [i for i, l in enumerate(lines) if re.match(r"(def |class |@|[A-Z_]+ = )", l) and not l.startswith(" ")]
    out, i, removed = [], 0, set()
    tops = [i for i, l in enumerate(lines) if l.strip() and not l[0].isspace() and not l.startswith((")", "]", "}"))]
    def block_end(i):
        j = i + 1
        while j < len(lines) and (not lines[j].strip() or lines[j][0].isspace() or lines[j].startswith((")", "]", "}"))):
            j += 1
        return j
    drop = set()
    i = 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r"(?:def (\w+)|([A-Z_][A-Z0-9_]*) = )", l)
        if m and (m.group(1) or m.group(2)) in names:
            name = m.group(1) or m.group(2)
            s = i
            while s > 0 and (lines[s-1].startswith("@") or lines[s-1].startswith("#") or (lines[s-1].startswith((")","]")) and False)):
                s -= 1
            # decorators can span lines: walk back over a decorator block
            k = s
            while k > 0 and lines[k-1].strip() and (lines[k-1][0].isspace() or lines[k-1].startswith((")", "]", "@"))):
                k -= 1
            if k < s and lines[k].startswith("@"):
                s = k
            e = block_end(i)
            drop.update(range(s, e)); removed.add(name); i = e; continue
        i += 1
    text = "".join(l for n, l in enumerate(lines) if n not in drop)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    path.write_text(text)
    missing = names - removed
    print("removed", len(removed), "missing", sorted(missing))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 93

Command:
    python3 /tmp/sdlc456/cut.py tests/test_land.py test_a_landing_fix_resumes_the_builder_as_it_started test_a_fix_asked_at_landing_is_built_gated_and_reviewed_at_depth test_a_fix_amends_the_builders_new_files_and_refuses_a_stray test_a_fix_reads_an_untracked_list_it_didnt_write_as_none test_a_fix_list_that_cant_be_vouched_is_never_written test_a_fix_commit_needs_an_ask test_a_fix_already_made_goes_on_without_a_commit test_a_fix_already_made_is_still_a_signal test_a_fix_asked_with_its_land_round_folder_gone_is_not_a_traceback test_a_fix_is_asked_by_its_line_in_decisions_md_never_on_a_command_line test_a_fix_at_landing_is_never_landed_by_auto_later test_a_fix_after_a_kept_round_counts_as_tried test_land_check_shows_a_carried_fix_and_is_never_clear test_the_question_names_a_carried_fix_only_with_one test_land_shown_offers_the_kept_lines test_a_landing_fix_is_said_in_the_commit test_a_retried_fix_commit_says_the_fix_once test_a_fix_to_the_changes_own_documents_is_a_fix && uv run --group dev ruff check tests/test_land.py 2>&1 | grep -E "F821|F811|F841|F401" -A3 | grep -E "^[A-Z]|-->" | head -30
Exit: 0
Output:
    removed 18 missing []

### Call 94

Command:
    for n in ALREADY_MADE MADE_REPORT FIX_WORDS _asked _builder_edits _already_made _land_round KEPT_ONE KEPT_TWO CARRIED_WORDS _carrying; do echo "$n $(grep -c "\b$n\b" tests/test_land.py)"; done
Exit: 0
Output:
    ALREADY_MADE 2
    MADE_REPORT 2
    FIX_WORDS 2
    _asked 3
    _builder_edits 1
    _already_made 1
    _land_round 14
    KEPT_ONE 12
    KEPT_TWO 8
    CARRIED_WORDS 2
    _carrying 2

### Call 95

Command:
    grep -n "\bALREADY_MADE\b\|\bMADE_REPORT\b\|\bFIX_WORDS\b\|\b_asked\b\|\bCARRIED_WORDS\b\|\b_carrying\b" tests/test_land.py
Exit: 0
Output:
    57:ALREADY_MADE = "FIX: ALREADY MADE"
    58:MADE_REPORT = (
    59:    f"{ALREADY_MADE}\n\nREADME.md already says it.\n\n"
    5046:FIX_WORDS = "keep the second line as TWO"
    5049:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    5082:    assert _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)[0] == 0
    5144:    _asked(folder)
    5153:    (folder / "build" / "land-1.md").write_text(MADE_REPORT, encoding="utf-8")
    5934:CARRIED_WORDS = "add the fixed file"
    5937:def _carrying(folder: Path, monkeypatch, vouch: bool = True, ticked: bool = True) -> None:
    5946:        f"# Decisions\n\n- [{box}] R1 (person, fix): {CARRIED_WORDS}\n", encoding="utf-8"
    5961:    _carrying(folder, monkeypatch, vouch=vouch, ticked=ticked)

### Call 96

Command:
    sed -n 5070,5100p tests/test_land.py; sed -n 5135,5165p tests/test_land.py; sed -n 5930,5975p tests/test_land.py
Exit: 0
Output:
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


    def test_land_check_signals_or_excludes_a_kept_change(tmp_path, capsys, monkeypatch) -> None:
        """311 R3: a change whose landing review kept changes, no fix tried, is a `kept` signal, so
        the batch is never clear; one kept again after a fix is excluded, for a ship by hand."""
        L = factory.landing

### Call 97

Command:
    python3 /tmp/sdlc456/cut.py tests/test_land.py _asked _builder_edits _already_made FIX_WORDS ALREADY_MADE MADE_REPORT && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    assert _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)[0] == 0
        intent = folder / "intent.md"''', '''    (folder / "reviews" / "land-1").mkdir(parents=True, exist_ok=True)
        intent = folder / "intent.md"''')
    rep('''    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-fix", None, None)
        assert code == 1, out
        assert out["refusals"][0].startswith("couldn't record the intent's closes''', '''    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)
        assert code == 1, out
        assert out["refusals"][0].startswith("couldn't record the intent's closes''')
    rep('''    """400 R3: a carried file the ledger doesn't vouch for, or one naming no ticked `(person,
        fix)` line, is no carry: no `carried`, no signal, and the batch clear."""''', '''    """400 R3, 456 R7: a carried file the ledger doesn't vouch for, or one naming no ticked
        `(person, fix)` line, is no carry: no `unbuilt` signal, and the batch clear."""''')
    rep('''    assert entry["carried"] is None and entry["signals"] == [], entry''', '''    assert "carried" not in entry and entry["signals"] == [], entry''')
    p.write_text(t)
    EOF
    grep -n "^def test_land_check_signals_or_excludes_a_kept_change" -A30 tests/test_land.py | head -45; grep -n "^def test_kept_at_landing_reads_the_newest_answered_round\|^def test_a_kept_landing_round_points_back_to_the_factory\|^def test_only_a_kept_change_goes_back\|^def _land_round\|^KEPT_ONE\|^KEPT_TWO" tests/test_land.py
Exit: 0
Output:
    5934-    assert out["batch"] == [], out
    5935-    assert out["excluded"][0]["excluded"] == [
    5936-        "the landing review kept 1 change(s) in land-2 after a fix asked for those of land-1: "
    5937-        "ship it by hand"
    5938-    ], out["excluded"]
    5939-    assert "kept" not in out["excluded"][0]["signal_kinds"], "excluded, never a signal too"
    5940-
    5941-
    5942-def test_only_a_kept_change_goes_back_to_the_factory(tmp_path, capsys, monkeypatch) -> None:
    5943-    """311 R6: every other landing stop still ships by hand, worded as before: a red gate as
    5944-    rebased, acceptance checks failing as stacked, a record the ledger doesn't vouch for, a reply
    5945-    unread after its mend and reask, a second conflict, and land-check's exclusions. None names
    5946-    `yes, with a change`."""
    5947-    import inspect
    5948-
    5760:def _land_round(
    5785:KEPT_ONE, KEPT_TWO = "README.md:1: say more", "README.md:2: and why"
    5789:def test_kept_at_landing_reads_the_newest_answered_round(tmp_path) -> None:
    5835:def test_a_kept_landing_round_points_back_to_the_factory(tmp_path, monkeypatch) -> None:
    5942:def test_only_a_kept_change_goes_back_to_the_factory(tmp_path, capsys, monkeypatch) -> None:

### Call 98

Command:
    sed -n 5760,5870p tests/test_land.py
Exit: 0
Output:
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
        monkeypatch.setattr(factory.parking, "ready", lambda root: ready)
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: ({}, ""))

### Call 99

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    """311 R1: the newest landing round with a reply, its kept changes as `<role>: <change>`, and
        the offer, one line that reads back through `read_fix_words()` exactly."""''', '''    """311 R1, 456 R9: the newest landing round with a reply, its kept changes as `<role>:
        <change>`, for a patch round to build."""''')
    rep('''    assert got == {
            "round": 1,
            "lines": [f"behaviour: {KEPT_ONE}"],
            "offer": f"behaviour: {KEPT_ONE}",
            "tried": False,
        }, got
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                           f"behaviour: {KEPT_TWO}"))  # fmt: skip
        got = L.kept_at_landing(folder)
        assert got["offer"] == f"behaviour: {KEPT_ONE}; behaviour: {KEPT_TWO}", got
        (folder / "decisions.md").write_text(
            f"# Decisions\\n\\n- [x] R1 (person, fix): {got['offer']}\\n", encoding="utf-8"
        )
        assert L.read_fix_words(folder, "R1") == got["offer"], "the offer reads back exactly"
    ''', '''    assert got == {"round": 1, "lines": [f"behaviour: {KEPT_ONE}"]}, got
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                           f"behaviour: {KEPT_TWO}"))  # fmt: skip
        got = L.kept_at_landing(folder)
        assert got["lines"] == [f"behaviour: {KEPT_ONE}", f"behaviour: {KEPT_TWO}"], got
    ''')
    rep('''@pytest.mark.portable
    def test_a_kept_landing_round_points_back_to_the_factory(tmp_path, monkeypatch) -> None:
        """311 R5: a kept landing round names `/sdlc-factory:land <NNN>` and `yes, with a change`,
        never `ship it by hand`; kept again after a fix, it is shipped by hand."""
        _verdict_alone(monkeypatch)
        L, folder = factory.landing, tmp_path / "007-kept"
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                           f"behaviour: {KEPT_TWO}"))  # fmt: skip
        out = L.land_verdict(tmp_path, folder, {}, 1)
        assert out["next"] == "stop" and out["problems"] == [
            "the landing review kept 2 change(s): rerun /sdlc-factory:land 007 and answer yes, with "
            "a change, which offers them as the fix"
        ], out
        _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        out = L.land_verdict(tmp_path, folder, {}, 2)
        assert out["next"] == "stop" and out["problems"] == [
            "the landing review kept 1 change(s) again after a fix: ship it by hand with /sdlc:ship 007"
        ], out''', '''@pytest.mark.portable
    def test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review(
        tmp_path, monkeypatch
    ) -> None:
        """456 R19: a kept landing round names the patch round, `/sdlc-factory:build <NNN>`, then the
        landing, every time, never `yes, with a change` or a ship by hand; a landing round's full set
        of reviewers is wanted only with `runs/land-resolved`, never for an old fix's ask file."""
        _verdict_alone(monkeypatch)
        L, folder = factory.landing, tmp_path / "007-kept"
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                           f"behaviour: {KEPT_TWO}"))  # fmt: skip
        said = "the landing review kept {} change(s): build them with /sdlc-factory:build 007, then land it"
        out = L.land_verdict(tmp_path, folder, {}, 1)
        assert out["next"] == "stop" and out["problems"] == [said.format(2)], out
        _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        out = L.land_verdict(tmp_path, folder, {}, 2)
        assert out["next"] == "stop" and out["problems"] == [said.format(1)], out
        fresh = tmp_path / "008-fresh"
        (fresh / "reviews" / "land-1").mkdir(parents=True)
        factory.land_ask_path(fresh, 1).parent.mkdir(parents=True)
        factory.land_ask_path(fresh, 1).write_text("say more\\n", encoding="utf-8")
        assert L.land_verdict(tmp_path, fresh, {}, 1)["missing"] == ["behaviour"], "an old ask: none"
        (fresh / "runs").mkdir()
        (fresh / "runs" / "land-resolved").write_text("land-1\\n", encoding="utf-8")
        assert L.land_verdict(tmp_path, fresh, {}, 1)["missing"] == ["behaviour", "code"]''')
    rep('''    """311 R3: a change whose landing review kept changes, no fix tried, is a `kept` signal, so
        the batch is never clear; one kept again after a fix is excluded, for a ship by hand."""''', '''    """456 R7: a change whose landing review kept changes is an `unbuilt` signal, so the batch is
        never clear, until a patch round opened since names that round; never an exclusion."""''')
    rep('''    said = ("the landing review kept 1 change(s) in land-1: answer yes, with a change to send "
                "them to its builder")  # fmt: skip
        assert entry["signals"] == [said] and entry["signal_kinds"] == ["kept"], entry
        assert out["clear"] is False and not out["excluded"], out
        _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"] == [], out
        assert out["excluded"][0]["excluded"] == [
            "the landing review kept 1 change(s) in land-2 after a fix asked for those of land-1: "
            "ship it by hand"
        ], out["excluded"]
        assert "kept" not in out["excluded"][0]["signal_kinds"], "excluded, never a signal too"''', '''    said = "the landing review kept 1 change(s) in land-1: /sdlc-factory:build 001 builds them"
        assert entry["signals"] == [said] and entry["signal_kinds"] == ["unbuilt"], entry
        assert out["clear"] is False and not out["excluded"], out
        ask = factory.patch_path(folder, 1, "ask")
        ask.parent.mkdir(parents=True, exist_ok=True)
        ask.write_text(f"KEPT: land-1: behaviour: {KEPT_ONE}\\n", encoding="utf-8", newline="\\n")
        real = factory.vouched
        monkeypatch.setattr(factory, "vouched", lambda r, f, p: p == ask or real(r, f, p))
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"][0]["signals"] == [] and out["clear"] is True, out''')
    p.write_text(t)
    EOF
    grep -n "^def test_only_a_kept_change_goes_back_to_the_factory" -A40 tests/test_land.py | grep -n "with a change\|kept\|fix" | head
Exit: 0
Output:
    1:5938:def test_only_a_kept_change_goes_back_to_the_factory(tmp_path, capsys, monkeypatch) -> None:
    5:5942-    `yes, with a change`."""

### Call 100

Command:
    sed -n 5930,5990p tests/test_land.py && grep -n "def _land_round" -A26 tests/test_land.py
Exit: 0
Output:
    5767-    path = folder / "reviews" / f"land-{k}"
    5768-    path.mkdir(parents=True, exist_ok=True)
    5769-    says = "CHANGES" if asks else "PASS"
    5770-    (path / "behaviour.md").write_text(
    5771-        _verdict("behaviour", says, asks), encoding="utf-8", newline="\n"
    5772-    )
    5773-    (path / "code.md").write_text(_verdict("code"), encoding="utf-8", newline="\n")
    5774-    if kept or dropped:
    5775-        lines = [f"- KEPT: {c}" for c in kept] + [f"- DROPPED: {c} — not so" for c in dropped]
    5776-        (path / factory.VERIFIED).write_text(
    5777-            "\n".join(lines) + "\n", encoding="utf-8", newline="\n"
    5778-        )
    5779-    if ask is not None:
    5780-        factory.land_ask_path(folder, k).parent.mkdir(parents=True, exist_ok=True)
    5781-        factory.land_ask_path(folder, k).write_text(ask + "\n", encoding="utf-8", newline="\n")
    5782-    return path
    5783-
    5784-
    5785-KEPT_ONE, KEPT_TWO = "README.md:1: say more", "README.md:2: and why"
    5786-

### Call 101

Command:
    echo $SDLC_CPUS && uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_land.py -x -q 2>&1 | tail -30
Exit: 0
Output:
            entry = batch["batch"][0]
            assert entry["checks"] == [] and entry["person"] == [STEP]
            assert not any("acceptance checks" in s for s in entry["signals"]), entry["signals"]
            assert factory.landing._checks_now(folder, tree)[0] == []
            assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["question"]
    >       assert set(factory.landing.RUN_STEPS) == {
                "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
                "arbitrate", "mend", "fix", "close",
            }  # fmt: skip
    E       AssertionError: assert {'accept', 'a...'commit', ...} == {'accept', 'a...'commit', ...}
    E
    E         Extra items in the right set:
    E         'fix'
    E         Use -v to get more diff

    tests/test_land.py:1174: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_person_step_is_never_an_acceptance_check - ...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    old='''        "arbitrate", "mend", "fix", "close",
        }  # fmt: skip'''
    assert t.count(old)==1
    t=t.replace(old,'''        "arbitrate", "mend", "close",
        }  # fmt: skip''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py -q 2>&1 | tail -30
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 26%]
    ........................................................................ [ 52%]
    ........................................................................ [ 79%]
    ........................................................                 [100%]

### Call 103

Command:
    grep -n "fix" tests/train_driver.py | head -30; grep -n "^def \|^[A-Z_]* = " tests/test_train.py | grep -in "fix\|kept\|carr" 
Exit: 0
Output:
    161:3654:def test_a_train_makes_a_fix_for_each_change_before_the_gate(tmp_path, capsys, monkeypatch):
    162:3696:def test_train_begin_refuses_a_bad_fix(tmp_path, capsys, by, fixes, says) -> None:
    163:3705:def test_a_train_state_with_one_top_level_fix_still_makes_it(tmp_path, capsys, monkeypatch):
    194:4393:def test_a_train_fix_that_removes_a_check_reaches_the_gate(tmp_path, capsys, monkeypatch) -> None:
    195:4437:def test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate(
    205:4655:def _kept_then_fixed(
    207:4712:def test_a_docs_only_fix_reuses_the_green_build(tmp_path, capsys) -> None:
    208:4742:def test_a_fix_the_green_build_cant_cover_runs_it_in_full(
    244:5461:def test_a_kept_change_lands_through_a_fix_at_its_next_landing(tmp_path, capsys) -> None:
    249:5576:FIX_CHECK = "# Checks\n\n## The fix's file is there\n\nWhy.\n\n```sh\ntest -f fixed.txt\n```\n"
    250:5579:def _fixing(tree: Path) -> None:
    251:5585:def _fix_made_then_ejected(tmp_path: Path, capsys) -> tuple[Path, Path]:
    252:5606:def test_a_put_back_takes_a_landing_fixs_documents_with_its_code(tmp_path, capsys) -> None:
    253:5618:def _fix_begun(tmp_path: Path, capsys) -> tuple[Path, Path]:
    254:5637:def test_a_put_back_carries_its_fix(tmp_path, capsys, how, made) -> None:
    255:5659:def _carries(tree: Path, ask: str = "R1") -> None:
    256:5672:def test_train_begin_stores_a_carried_fix_and_a_given_fix_replaces_it(tmp_path, capsys) -> None:
    257:5693:def test_train_begin_refuses_a_carried_fix_not_by_person(tmp_path, capsys, monkeypatch, by):
    258:5707:def test_an_ejected_fix_is_made_again_at_the_next_landing(tmp_path, capsys, monkeypatch) -> None:
    259:5740:def test_a_carried_fix_already_made_is_done_with(tmp_path, capsys, monkeypatch) -> None:

### Call 104

Command:
    sed -n 1398,1440p tests/test_train.py; sed -n 3115,3160p tests/test_train.py; sed -n 4640,4800p tests/test_train.py; sed -n 5630,5760p tests/test_train.py
Exit: 0
Output:
        """407 R8 (nit 2026-12-16-15): a carried fix the builder reports `FIX: ALREADY MADE` is done
        with: the person's train over the change carrying it lands it, and `runs/land-fix-carried` is
        gone from its worktree, from its own commit and from its `Close` commit's tree."""
        root = _repo(tmp_path, check="true")
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        folder = _folder(tree)
        _carries(tree)
        (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
        fake_claude(tmp_path, monkeypatch, {f"{tree.name}:builder": {"reply": ALREADY_MADE_REPLY}})
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1"], by="person")
        assert code == 0 and out["fixes"] == [{"change": tree.name, "ask": "R1"}], out
        code, out, err = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), (out, err)
        assert out["landed"] == [tree.name] and not out["ejected"], out
        carried = folder / factory.landing.LAND_FIX_CARRIED
        assert not carried.exists(), "gone from the worktree"
        rel = carried.relative_to(tree).as_posix()
        own = _closes(root)[tree.name]
        close = _git(root, "log", "--first-parent", "-1", "--format=%H", "main")
        for commit in (own, close):

### Call 105

Command:
    grep -n "reus\|way_on" plugins/factory/scripts/landing.py | head -60
Exit: 0
Output:
    3745:            if attempt["verdict"] != "PASS" or i in reused or attempt["command"] != command:
    3764:def _reused_attempts(path: Path) -> set[int]:
    3765:    """The attempts of build record `path`, by number from 1, that reused another's (427)."""
    3775:def _reuse_build(tree: Path, name: str, stacked: str, found: dict) -> str | None:
    3776:    """Append a reused PASS to the tip change's build record for the landing round under way, on
    3786:        f"Exit: reused\nReused: {origin} attempt {found['attempt']}, build {found['commit'][:16]}\n"
    3788:        f"    build: reused from {origin}: since that green build, nothing changed that "
    3797:        return (f"couldn't vouch for {path.relative_to(folder).as_posix()}, so reused no build: "
    4189:    step that is the person's (R4), the stop: `next`, `change`, `cause`, `reason`, `way_on`."""
    4193:    def stop(reason: str, way_on: str) -> tuple[None, dict]:
    4195:                      "reason": reason, "way_on": way_on, "record": True}  # fmt: skip
    4290:        "reason": f"{name} landed, but {' and '.join(reasons)}", "way_on": "; ".join(ways),
    4327:            factory._record_land(tree, folder, "stop", [stopped["reason"], stopped["way_on"]])
    4392:                "way_on": f"{RERUN} to go on, or {PUT_BACK}",
    4399:                "reason": why or f"train exited {code}", "way_on": f"run train, then {RERUN}",
    4412:                "way_on": f"run train to see where it stands, then {RERUN} by hand",
    4415:        if reused := reading.get("reused"):
    4416:            print(f"train: build reused from {reused['from']} on {reused['change']}",
    4444:                            "way_on": f"{RERUN} once the other git process is done",
    4448:                        "way_on": f"fix what it says in {name}'s worktree, then {RERUN}; or "

### Call 106

Command:
    sed -n 3705,3765p plugins/factory/scripts/landing.py; sed -n 4185,4260p plugins/factory/scripts/landing.py
Exit: 0
Output:
            templates = templates[1:]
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

### Call 107

Command:
    sed -n '/^### R9\|^- \*\*R9/,$p' .sdlc/work/456-answers-built-before-landing/spec.md | head -150; grep -n "R9\b\|R17\|R18" .sdlc/work/456-answers-built-before-landing/spec.md | head
Exit: 0
Output:
    64:R9. Behaviour of `start --for build` by stage:
    116:R17. `land_unreviewed()` reads the newer of two snapshots: the newest complete build round's, and the newest `done` patch round's when that round was reviewed. A `done` patch round with no review leaves its paths in the `unreviewed` sig
    118:R18. For a change a train put back, which keeps its landing commit, `land` amends a `done` patch round's paths into that commit with `_amend_record(also=…)`. The commit message gets a paragraph `Patched (patch-<k>): <ids, kept lines, or
    136:- **A carried fix.** A vouched `runs/land-fix-carried` makes `start` offer a patch round with its `R<n>` as the direction (R9). `train --begin` no longer stores or makes the fix, and the carried fix stays an `unbuilt` signal until a `do
    192:1. **Open.** `start` offers it (R9) and the person says yes. For `yes, <words>`, the skill writes the `(person, patch)` line, as it writes a restart's words. Then `patch` writes the ask record (R10). Its `BASE-TREE` is a tree object wri
    195:4. **Review, only when due (R13).** The run's full-depth reviewers read the patch's diff against `BASE-TREE`. There is no arbiter, because the person weighs any `CHANGES` lines when they start the next patch round, which offers them as
    200:- **A change a train put back.** It already holds its landing commit, so `land` amends the `done` patch round's paths into that commit (R18). This reuses the amend and stray checks that `land-fix --commit` used, moved from after the bui

### Call 108

Command:
    sed -n 60,215p .sdlc/work/456-answers-built-before-landing/spec.md
Exit: 0
Output:
    5. **End.** `patch-verdicts --record` writes `done` (with a snapshot) or `stop`.

    **What the landing keeps and loses.** The landing gives up writing code. It keeps committing it:
    - **A change at `stage: test`.** `land` commits the worktree, patch included, as it does today.
    - **A change a train put back.** It already holds its landing commit, so `land` amends the `done` patch round's paths into that commit (R18). This reuses the amend and stray checks that `land-fix --commit` used, moved from after the builder

    `land_verdict()` reviews in full only for a resolved conflict. When a landing review keeps a change, the eject names the patch round (R19). The kept lines then stay an `unbuilt` signal until a patch round built after them names them.

    **Legacy.** `carried_fix()` stays as a reader, because a change may carry a fix when this lands. `_carry_fix()` stays as a writer only for a train state that already holds an unmade fix (R21). Both can go once no state or folder holds one.

    ### Boundaries

    - **Always:**
      - the patch round starts only behind the build skill's WAIT and the person's yes;
      - its ask record is vouched before it is written;
      - `decision.md` and the stage stay as they were;
      - the train's tip gate still runs.
    - **Asks first:** a patch on a READY with nothing to build needs the person's words, and every patch is one question with a preview that names its answers, kept lines and words.
    - **Never:**
      - an agent or autopilot opens or steps a patch round;

### Call 109

Command:
    cat /tmp/sdlc456/cut.py | head -40; sed -n 3500,3720p tests/test_train.py
Exit: 0
Output:
        assert not _state_file(root).exists(), "nothing written"


    @needs_uv
    def test_a_train_state_with_one_top_level_fix_still_makes_it(tmp_path, capsys, monkeypatch):
        """289 R10: a state written before fixes were kept per change, its one `fix` at the top, still
        resumes: the fix is made, once."""
        root, trees = _two_asked(tmp_path)
        calls = fake_claude(
            tmp_path,
            monkeypatch,
            {
                f"{trees[0].name}:builder": {"write": {"aa.txt": "AA\n"}},
            },
        )
        _run(capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"])
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        stored = state["changes"][trees[0].name].pop("fix")
        state["fix"] = {"change": trees[0].name, **stored}

### Call 110

Command:
    grep -n "_fix_of\|UNMADE_FIX\|_carry_fix\|def carried_fix" plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
    2888:def _fix_of(state: dict, name: str) -> dict | None:
    3509:        fix = _fix_of(state, name)
    3511:            return stopping(UNMADE_FIX.format(name=name, ask=fix["ask"], id=name.split("-")[0]))
    3877:# stops on it, and `--stop` or `--eject` carries it (`_carry_fix()`) for a patch round to build.
    3878:UNMADE_FIX = (
    3884:def _carry_fix(tree: Path, folder: Path, fix: dict | None) -> str | None:
    3903:def carried_fix(root: Path, folder: Path) -> dict | None:
    3957:    if problem := _carry_fix(tree, folder, _fix_of(state, name)):
    3992:        if problem := _carry_fix(tree, folder, _fix_of(state, name)):

### Call 111

Command:
    sed -n 2885,2900p plugins/factory/scripts/landing.py; sed -n 3490,3520p plugins/factory/scripts/landing.py; sed -n 3875,3930p plugins/factory/scripts/landing.py; sed -n 3940,4000p plugins/factory/scripts/landing.py
Exit: 0
Output:
        for name in train_live(state):
            mine = state["changes"][name]
            tree = Path(mine["worktree"] or "")
            if not tree.is_dir():
                problems.append(f"{name}'s worktree is gone")
                continue
            folder = tree / factory.work_rel(tree) / name
            undo, why = _put_back(tree, folder, mine)
            if why:
                problems.append(f"couldn't put {name} back: {why}")
                continue
            if problem := _carry_fix(tree, folder, _fix_of(state, name)):
                problems.append(f"{name}: {problem}")
            if mine.get("pre"):
                factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
                if problem := _record_ejection(folder, "stop", state.get("began")):
                    problems.append(f"{name}: {problem}")
                _amend_record(tree, folder)
            entry = {"change": name, "undo": undo,
                     "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip

### Call 112

Command:
    for n in _two_asked _fix_stored ALREADY_MADE_REPLY FIX_CHECK _fixing _fix_made_then_ejected _fix_begun _carries _kept_then_fixed; do echo "$n: $(grep -c "\b$n\b" tests/test_train.py) $(grep -l "\b$n\b" tests/*.py | tr '\n' ' ')"; done; sed -n 5600,5640p tests/test_train.py
Exit: 0
Output:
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

### Call 113

Command:
    grep -n "_fixing\|fix" tests/test_bugs.py | head -20
Exit: 0
Output:
    181:    for name, line in (("002-share-drafts", ""), ("003-fix-drafts", "reworks: [001, 002, 099]\n")):
    337:    code, out = _commit(root, capsys, "2026-10-01-1=wontfix", "2026-10-01-9=bogus")
    353:    duplicate, stale or wontfix (230 R7), and an entry being built never here."""
    363:        root, capsys, "2026-10-02-1=wontfix", "2026-10-03-1=declined", "2026-10-04-1=declined"
    366:        "--reason 2026-10-02-1=wontfix: an idea's reason is one of duplicate|superseded|declined",
    367:        "--reason 2026-10-03-1=declined: a nit's reason is one of duplicate|stale|wontfix",
    385:        "duplicate|not-a-bug|wontfix|cant-reproduce"
    393:    assert sdlc.RETIRE_REASONS["nit"] == ("duplicate", "stale", "wontfix")
    402:    intent = FIXING.format(fixes="").replace("001", n).replace("keep-drafts", slug)
    418:    _taking(root, "002-trim-logs", "Nothing.", held="Retire 2026-10-02-1: fixed by it\n")
    433:def test_inbox_commit_never_retires_what_an_open_change_builds_or_fixes(
    437:    `idea:` and `fixes:` lines are what say an entry is taken. Ids given from the
    443:        FIXING.format(fixes="2026-10-02-1").replace("idea:\n", "idea: 2026-10-01-1\n"),
    449:    code, out = _commit(root, capsys, "2026-10-01-1=declined", "2026-10-02-1=wontfix")
    472:        FIXING.format(fixes="").replace("idea:\n", "idea: [2026-10-01-1, 2026-10-02-1]\n"),
    595:# The fix cycle: `fixes:` in the intent, ship removing the entry, close's trailer.
    609:fixes: [{fixes}]
    617:def _fixing(root: Path, fixes: str) -> Path:
    620:    (folder / "intent.md").write_text(FIXING.format(fixes=fixes), encoding="utf-8")
    624:def test_a_change_s_fixes_must_name_open_bugs_in_its_register(tmp_path: Path) -> None:

### Call 114

Command:
    python3 /tmp/sdlc456/cut.py tests/test_train.py test_train_run_makes_the_stored_fix_once ALREADY_MADE_REPLY _fix_stored test_a_train_fix_already_made_goes_on_to_the_gate _two_asked test_a_train_makes_a_fix_for_each_change_before_the_gate test_train_begin_refuses_a_bad_fix test_a_train_state_with_one_top_level_fix_still_makes_it test_a_train_fix_that_removes_a_check_reaches_the_gate test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate test_a_kept_change_lands_through_a_fix_at_its_next_landing FIX_CHECK _fixing _fix_made_then_ejected test_a_put_back_takes_a_landing_fixs_documents_with_its_code _fix_begun test_a_put_back_carries_its_fix _carries test_train_begin_stores_a_carried_fix_and_a_given_fix_replaces_it test_train_begin_refuses_a_carried_fix_not_by_person test_an_ejected_fix_is_made_again_at_the_next_landing test_a_carried_fix_already_made_is_done_with && git diff --stat tests/test_train.py && grep -n "fix" tests/test_train.py | grep -v "prefix\|suffix" | head -40
Exit: 0
Output:
    4413:def test_a_docs_only_fix_reuses_the_green_build(tmp_path, capsys) -> None:
    4414:    """427: a landing fix touching no `build_when` or sensitive path, on the same base, the same
    4417:    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md")
    4425:    assert record != "build/land-1.build.md", "the fix's round has a record of its own"
    4434:    "fixed, sensitive, how",
    4443:def test_a_fix_the_green_build_cant_cover_runs_it_in_full(
    4444:    tmp_path, capsys, fixed, sensitive, how
    4446:    """427: the build runs in full when the fix touches a `build_when` or sensitive path, the
    4448:    bb, readings = _kept_then_fixed(tmp_path, capsys, fixed, sensitive, how)
    4468:    (`build_due()`), and a docs-only fix still runs it in full: nothing says what it misses."""
    4469:    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", when=when)
    4504:    ran rather than reused another's; any other, and a docs-only fix runs the build in full."""
    4505:    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", before=before)
    4764:    """310 R4: nothing outlives a reading. A fix amended into the change between two readings is
    4771:    (tree / f"{tree.name}.txt").write_text("the change, fixed\n", encoding="utf-8")
    4774:    fixed = _git(tree, "rev-parse", "HEAD")
    4775:    assert fixed != first["changes"][tree.name]["stacked"]
    4777:    assert second["changes"][tree.name]["stacked"] == fixed, second
    4780:        assert factory._git(tree, "rev-parse", f"refs/heads/{tree.name}") == fixed
    5220:# ------------------------------------------------- a fix kept through a put-back (400 R1–R5)

### Call 115

Command:
    sed -n 2755,2780p tests/test_train.py; sed -n 2880,2930p tests/test_train.py; sed -n 5210,5240p tests/test_train.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the host's deploy (448)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("deploy", "said", "way"),
        [
            ({"state": "owed", "command": "./admin.sh 2"}, "its deploy is owed: ./admin.sh 2",
             "run ./admin.sh 2"),
            ({"state": "failed", "exit": 4, "line": "it broke"}, "its deploy failed (exit 4): it broke",
             "fix its deploy and run it by hand"),
        ],
    )  # fmt: skip
    def test_train_run_stops_after_a_close_whose_deploy_is_open(
        tmp_path, capsys, monkeypatch, deploy, said, way
    ) -> None:
        """448 R13: a `land --close` whose `deploy` is owed or failed stops the loop with the change
        landed; the stop names the change and the command or the line, its way on is the command,
        `sdlc.py deployed`, then the landing again; and the exit JSON lists each close's deploy."""

### Call 116

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('"review", "close", "fix", "done"} <= emitted', '"review", "close", "done"} <= emitted')
    rep('''        "land-fix {change} --ask {ask}",
            "agent {change} --task land-fix",
            "land-fix {change} --commit",
    ''', '')
    rep('''# ------------------------------------------------- a fix kept through a put-back (400 R1–R5)
    ''', '''# ------------------------------------------------- a fix a train stored before 456 (R21)


    @needs_uv
    @pytest.mark.parametrize("how", ["stop", "eject"])
    def test_a_train_holding_an_unmade_fix_stops_and_carries_it(tmp_path, capsys, how) -> None:
        """456 R21: a train state written before 456, holding a fix for change one the landing no
        longer makes, stops its reading as soon as one is stacked, naming the fix and the way on;
        `--stop`, or `--eject` of the change, still carries the fix in `runs/land-fix-carried`,
        vouched and amended into the change's commit, for a patch round to build."""
        root, trees = _three(tmp_path, check="true", n=2)
        one = trees[0].name
        (_folder(trees[0]) / "decisions.md").write_text(
            "# Decisions\\n\\n- [x] R1 (person, fix): say it louder\\n", encoding="utf-8"
        )
        _begin(root, capsys, "person")
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["changes"][one]["fix"] = {"ask": "R1", "round": None, "done": False}
        path.write_text(json.dumps(state), encoding="utf-8")
        readings = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stop")
        said = f"{one} holds the fix R1 the landing no longer makes: train --stop, then " \\
            "/sdlc-factory:build 001"  # fmt: skip
        assert readings[-1]["next"] == "stop" and readings[-1]["reason"] == said, readings[-1]
        assert not factory.read_train(root)["gates"], "no gate past it"
        if how == "stop":
            code, out = _run(capsys, factory.landing.cmd_train, root, stop=True)
        else:
            factory.landing._train_fail(trees[0], _folder(trees[0]), "a refusal for the test")
            code, out = _run(capsys, factory.landing.cmd_train, root, eject=one)
        assert code == 0, out
        folder = _folder(trees[0])
        carried = folder / factory.landing.LAND_FIX_CARRIED
        assert carried.read_text(encoding="utf-8") == "R1\\n"
        assert factory.vouched(trees[0], folder, carried), "the ledger vouches for it"
        rel = carried.relative_to(trees[0]).as_posix()
        assert _git(trees[0], "show", f"HEAD:{rel}") == "R1", "amended in with the records"
        assert factory.landing.carried_fix(trees[0], folder) == {"ask": "R1", "words": "say it louder"}
    ''')
    p.write_text(t)
    EOF
    sed -n 1,40p tests/train_driver.py; sed -n 60,110p tests/train_driver.py; sed -n 185,215p tests/train_driver.py
Exit: 0
Output:
            elif nxt == "fix":
                assert fix is not None, out
                if not out["asked"]:
                    code, done = _run(
                        capsys, factory.landing.cmd_land_fix, tree, num, out["ask"], False
                    )
                    assert code == 0, done
                fix(tree)
                code, done = _run(capsys, factory.landing.cmd_land_fix, tree, num, None, True)
                assert code == 0, done
            elif nxt == "close":
                code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
                assert code == 0, done
                assert not strict or "merge" in done.get("done", []) or done.get("state") == "moved"
            else:
                raise AssertionError(f"the driver can't take the step {nxt!r}: {out}")
        raise AssertionError(f"the train didn't finish in {limit} steps: {readings[-1]}")


    # ---------------------------------------------------------------- a stand-in `claude` on PATH

### Call 117

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/train_driver.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('"reask", "fix", "close"', '"reask", "close"')
    rep("    reask=None,\n    fix=None,\n", "    reask=None,\n")
    rep('''`agent --task land-reask` records it (264); `fix(tree)` the builder's edit for a
        stored fix, between `land-fix --ask` and `--commit`; `checks(folder, n)`''', '''`agent --task land-reask` records it (264); `checks(folder, n)`''')
    rep('''        elif nxt == "fix":
                assert fix is not None, out
                if not out["asked"]:
                    code, done = _run(
                        capsys, factory.landing.cmd_land_fix, tree, num, out["ask"], False
                    )
                    assert code == 0, done
                fix(tree)
                code, done = _run(capsys, factory.landing.cmd_land_fix, tree, num, None, True)
                assert code == 0, done
    ''', '')
    p.write_text(t)
    EOF
    grep -n "stop" tests/train_driver.py | head
Exit: 0
Output:
    21:# Every `next` a reading names that the driver takes, `done` and `stop` included.
    24:     "arbitrate", "mend", "reask", "close", "stop", "done"}
    92:    `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
    93:    failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
    109:        if nxt == "stop":
    111:            code, stopped = _run(capsys, factory.landing.cmd_train, root, stop=True)
    112:            assert code == 0, stopped
    113:            readings.append(stopped)

### Call 118

Command:
    sed -n 100,120p tests/train_driver.py
Exit: 0
Output:
        for _ in range(limit):
            code, out = _run(capsys, factory.landing.cmd_train, root)
            readings.append(out)
            nxt = out.get("next")
            if until is not None and until(out):
                return readings
            if nxt in (None, "done"):
                return readings
            if nxt == "stop":
                assert not strict, out
                code, stopped = _run(capsys, factory.landing.cmd_train, root, stop=True)
                assert code == 0, stopped
                readings.append(stopped)
                return readings
            tree, num = Path(out["worktree"]), out["change"].split("-")[0]
            folder = folder_of(tree)
            if nxt == "commit":
                for first in out["before"]:
                    assert _run(capsys, getattr(factory, f"cmd_{first}"), tree, num)[0] == 0
                code, done = _run(capsys, factory.landing.cmd_land, tree, num, out["by"])

### Call 119

Command:
    sed -n 270,325p tests/test_autopilot.py; grep -n "def test_autopilot_holds_a_change_carrying_a_fix" tests/test_autopilot.py
Exit: 0
Output:
            kinds=kinds,
            behind=(25, ["src/a.py"]),
        )
        assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
        assert set(kinds) <= set(L.SIGNAL_KINDS)
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
        assert list(dict.fromkeys(kinds)) == [k for k in L.SIGNAL_KINDS if k in kinds], "in order"
        assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1
        assert kinds[signals.index('sets what a close runs: git.push: unset → ["close"]')] == "commands"
        assert kinds[signals.index("impact: major")] == "impact"
        assert kinds[signals.index(L.LANDING_FIXED)] == "fixed"
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (None, "boom"))
        kinds = []
        signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)
        assert kinds == ["unread"] and len(signals) == 1
        # `land-check` prints each change's kinds beside its signals.
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (pre, ""))
        monkeypatch.setattr(
            factory.parking,
    398:def test_autopilot_holds_a_change_carrying_a_fix(tmp_path, monkeypatch) -> None:

### Call 120

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    (folder / "build").mkdir()
        (folder / "build" / "land-1.ask.md").write_text("Rename it.\\n", encoding="utf-8")
        # 311 R3: landing round 2 kept a change, no fix asked for in it.
    ''', '''    # 456 R7: landing round 2 kept a change no patch round has built.
    ''')
    rep('''    assert kinds[signals.index(L.LANDING_FIXED)] == "fixed"
    ''', '''    kept = "the landing review kept 1 change(s) in land-2: /sdlc-factory:build 001 builds them"
        assert kinds[signals.index(kept)] == "unbuilt", signals
    ''')
    p.write_text(t)
    EOF
    python3 /tmp/sdlc456/cut.py tests/test_autopilot.py test_autopilot_holds_a_change_carrying_a_fix; grep -n "^def _ledger\|^DEFAULT_LINE\|folder = \|root = " tests/test_autopilot.py | sed -n 1,15p; sed -n 240,270p tests/test_autopilot.py
Exit: 0
Output:
        assert debt["spent"] == 1 + 2 + 3 + 2 + 1 and debt["limit"] == 40
        assert debt["by_kind"] == {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}
        heavy = {"config": _config(debt_weights={**ap.DEBT_WEIGHTS, "look": 10}), "calls": calls}
        assert ap.review_debt(heavy)["spent"] == 1 + 10 + 3 + 2 + 1, "a weight is read"


    def test_every_signal_has_a_kind(tmp_path, capsys, monkeypatch) -> None:
        """R25: every string `land_signals()` gives comes with its kind, in order, each one of
        `SIGNAL_KINDS`; and `land-check` prints them as `signal_kinds`."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        L = factory.landing
        cases = {"failed": [{"case": "c1", "graders": []}], "skipped": "over budget"}
        parts = {"undone": [], "nits": ["2026-11-01-1"], "cases": cases, "person": ["R4: run it, me"],
                 "checks": [{"name": "c", "command": "x", "passed": False}]}  # fmt: skip
        monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
        monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: ["one", "two"])
        monkeypatch.setattr(L, "nit_findings", lambda root, folder, cfg: [])
        monkeypatch.setattr(L, "read_impact", lambda folder: "major")
        monkeypatch.setattr(L, "run_probe", lambda tree, command: ("refused", '"table empty"'))

### Call 121

Command:
    grep -n "^NAME\|risk_weights\|warnings" tests/test_autopilot.py | head -20; grep -n "RETIRED_RISK" -B3 -A12 plugins/factory/scripts/autopilot.py | head -60
Exit: 0
Output:
    199-    base_risk = {**{k: RISK_OTHER for k in factory.landing.SIGNAL_KINDS}, **RISK_WEIGHTS}
    200:    retired = {k: v for k, v in risk.items() if k in RETIRED_RISK}
    201-    warnings += [
    202-        f"autopilot.risk_weights.{k} is retired: the landing no longer makes a fix, and what it "
    203-        "weighed is an `unbuilt` signal now (456)"
    204-        for k in retired
    205-    ]
    206:    risk = {k: v for k, v in risk.items() if k not in RETIRED_RISK}
    207-    cfg["risk_weights"], more = _weights({**base_risk, **RISK_FACTORS}, risk, "risk_weights", kinds)
    208-    warnings += more
    209-    if cfg["guards"] is None:
    210-        cfg["guards"] = _default_guards(root)
    211-    return cfg, warnings
    212-
    213-
    214-def _whole(value: object) -> bool:
    215-    return isinstance(value, int) and not isinstance(value, bool) and value > 0
    216-
    217-
    218-def _weights(into: dict, table: dict, name: str, known: set[str]) -> tuple[dict, list[str]]:

### Call 122

Command:
    sed -n 685,710p tests/test_autopilot.py
Exit: 0
Output:
        _on_main(
            root,
            ENABLED + 'risk = 9\nparallel = 2\nguards = ["src/**"]\n'
            "[autopilot.debt_weights]\nlook = 7\n[autopilot.risk_weights]\nsensitive = 5\n"
            "pushed = 3\n",
        )
        (root / ".sdlc" / "factory.toml").write_text(
            "[autopilot]\nenabled = true\ndebt = 999\nrisk = 999\nparallel = 9\nguards = []\n",
            encoding="utf-8",
        )
        cfg, warnings = ap.autopilot_config(root)
        assert (cfg["debt"], cfg["risk"], cfg["parallel"], cfg["guards"]) == (12, 9, 2, ["src/**"])
        assert cfg["debt_weights"]["look"] == 7 and cfg["risk_weights"]["sensitive"] == 5
        assert cfg["risk_weights"]["pushed"] == 3 and not warnings
        code, out = _run(capsys, ap.cmd_autopilot, root, "begin", None, None, 10.0, 2.0, None, "Go")
        assert code == 0, out
        assert ap.read_state(root)["config"]["debt"] == 12


    def test_default_guards_hold_the_sensitive_paths(tmp_path, fake_sdlc, no_env) -> None:

### Call 123

Command:
    uv run --group dev pytest -q -n 1 tests/test_autopilot.py -q 2>&1 | tail -15
Exit: 0
Output:
            assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
            assert set(kinds) <= set(L.SIGNAL_KINDS)
            assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
            assert list(dict.fromkeys(kinds)) == [k for k in L.SIGNAL_KINDS if k in kinds], "in order"
            assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1
            assert kinds[signals.index('sets what a close runs: git.push: unset → ["close"]')] == "commands"
            assert kinds[signals.index("impact: major")] == "impact"
            kept = "the landing review kept 1 change(s) in land-2: /sdlc-factory:build 001 builds them"
    >       assert kinds[signals.index(kept)] == "unbuilt", signals
                         ^^^^^^^^^^^^^^^^^^^
    E       ValueError: 'the landing review kept 1 change(s) in land-2: /sdlc-factory:build 001 builds them' is not in list

    tests/test_autopilot.py:316: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - ValueError: 't...

### Call 124

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_autopilot.py -k test_every_signal_has_a_kind 2>&1 | grep -o "'[^']*kept[^']*'\|'[^']*build[^']*'" | head
Exit: 0
Output:
    'the landing review kept 1 change(s) in land-2: /sdlc-factory:build 001 builds them'

### Call 125

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_autopilot.py -k test_every_signal_has_a_kind 2>&1 | grep "unbuilt\|builds\|answers the" | head; grep -n "^NAME" tests/test_autopilot.py tests/*.py | head -3
Exit: 0
Output:
            kept = "the landing review kept 1 change(s) in land-2: /sdlc-factory:build 001 builds them"
    >       assert kinds[signals.index(kept)] == "unbuilt", signals
    E       ValueError: 'the landing review kept 1 change(s) in land-2: /sdlc-factory:build 001 builds them' is not in list
    tests/factory_helpers.py:31:NAME = "008-reopen-drafts"
    tests/test_acceptance.py:59:NAME = "001-reopen-drafts"
    tests/test_decision_alternatives.py:20:NAME = "008-reopen-drafts"

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    t = p.read_text()
    old='in land-2: /sdlc-factory:build 001 builds them"'
    assert t.count(old)==1
    t=t.replace(old,'in land-2: /sdlc-factory:build 008 builds them"')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_autopilot.py -q 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 54%]
    ............................................................             [100%]

### Call 127

Command:
    grep -n "land-fix\|land_fix\|asked\|land-review-asked" tests/test_prompts.py | head -30; ls tests/prompts | grep -i "fix\|asked"
Exit: 0
Output:
    295:    decision run on after prose, is asked again for one, told which the script found."""
    308:    were refused for the machine's room (`unrun`), resumed and asked for its whole reply again."""
    321:    """264 R5: a role whose reply still won't read after its mend, asked afresh: its own task's
    331:    """264 R8: a landing reply still unread after its mend, asked afresh in a fresh session."""
    353:def _land_fix(c: Case) -> str:
    356:    return c.land("land-fix", "builder")
    364:    if how == "asked":
    399:    """273 R2, R6: the builder resumed with two directions and an answer it asked again."""
    519:    "land-fix": _land_fix,
    523:    "land-review-asked": lambda c: _land_review(c, "asked"),
    529:    # 216 R20: under autopilot alone, the spec-writer, builder and approver are asked for the
    595:    "The person asked for a fix while landing",
    610:    "so you are asked once more, in a fresh session",
    745:    assert f"landing this change: {words} Make it" in case.land("land-fix", "builder")
    749:def test_the_land_fix_prompt_tells_a_fix_already_made(tmp_path, monkeypatch) -> None:
    750:    """181 R10: the builder asked for a fix at landing is told what to do when it already holds:
    754:    told = case.land("land-fix", "builder")
    fix.txt
    land-fix.txt
    land-review-asked.txt

### Call 128

Command:
    sed -n 345,375p tests/test_prompts.py; sed -n 585,615p tests/test_prompts.py; sed -n 720,770p tests/test_prompts.py; grep -n "def land" -A25 tests/test_prompts.py | head -40
Exit: 0
Output:
    151-
    152-def _state(**over) -> dict:
    153-    state = {
    154-        "next": "build", "round": 1, "missing": [], "rounds": [], "reworked": None,
    155-        "settled": [], "untouched": [], "repeats": [], "handed": [], "exhausted": False,
    156-        "built": 1, "problems": [], "upgraded": None, "restart": None, "stuck": [],
    157-        "untestable": [], "mend": [],
    158-    }  # fmt: skip
    159-    return {**state, **over}
    160-
    161-
    162-def _reviewed(rnd: int, **over) -> dict:
    163-    """A state at round `rnd`, every round before it reviewed by every reviewer in `REVIEWS`."""
    164-    rounds = [{"round": r, "reviews": REVIEWS, "verified": KEPT} for r in range(1, rnd + 1)]
    165-    return _state(round=rnd, rounds=rounds, **over)
    166-
    167-
    168-def _spec_revise(c: Case) -> str:
    169-    c.write(
    170-        "decisions.md", "# Decisions\n\n- [x] R1 (person, revise): drop R3, it's out of scope\n"

### Call 129

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    if how == "asked":
            c.write("build/land-1.ask.md", "Name the flag `keep_drafts`.\\n")
    ''', '')
    rep('''    "land-fix": _land_fix,
    ''', '')
    rep('''    "land-review-asked": lambda c: _land_review(c, "asked"),
    ''', '')
    rep('''    "The person asked for a fix while landing",
    ''', '')
    rep('''    assert f"- code: {words}\\n" in told
        case.write("build/land-1.ask.md", words)
        assert f"landing this change: {words} Make it" in case.land("land-fix", "builder")
    ''', '''    assert f"- code: {words}\\n" in told
    ''')
    p.write_text(t)
    EOF
    python3 /tmp/sdlc456/cut.py tests/test_prompts.py _land_fix test_the_land_fix_prompt_tells_a_fix_already_made && git rm -q tests/prompts/land-fix.txt tests/prompts/land-review-asked.txt --cached && rm tests/prompts/land-fix.txt tests/prompts/land-review-asked.txt; git status --short | head -30
Exit: 0
Output:
     M plugins/factory/prompts/land-review.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
    D  tests/prompts/land-fix.txt
    D  tests/prompts/land-review-asked.txt
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/456-answers-built-before-landing/

### Call 130

Command:
    git restore --staged tests/prompts/land-fix.txt tests/prompts/land-review-asked.txt && git status --short tests/prompts && git diff --cached --stat
Exit: 0
Output:
     D tests/prompts/land-fix.txt
     D tests/prompts/land-review-asked.txt

### Call 131

Command:
    grep -n "fix" tests/test_board.py | grep -in "LANDS\|LABELS\|LAND_OPEN\|land_at\|\"fix\"" | head; grep -n "land-fix" tests/test_factory_agent.py tests/test_factory_edits.py tests/test_indicators.py tests/test_modules.py tests/test_skills.py; grep -n "cmd_land_fix\|_train_fix\|_stored_fixes\|LANDING_FIXED\|CARRIED_SAID\|FIX_DOCS\|FIX_STRAYS\|_fix_tried\|_say_fixed\|_not_already_made\|_fix_made_path\|_fix_untracked_path" tests/*.py | head -20
Exit: 0
Output:
    6:847:    "fix": ["done", "current", "todo", "todo", "todo", "todo"],
    7:867:    assert (labels["gate"] == "fixing") == (step == "fix")
    27:1896:def test_the_board_fixture_lands_as_the_factory_writes() -> None:
    39:2566:    "fix": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    40:2580:LABELS = {"resolve": ("rebase", "resolving"), "fix": ("rebase", "fixing"),
    47:3301:    assert set(board.LAND_OPEN) == {"resolve", "fix", "mend", "cases", "wait"}
    tests/test_factory_agent.py:1488:        ("land-fix", "builder", None, 1, "land"), ("land-review", "code", None, 1, "land"),
    tests/test_factory_edits.py:176:    assert factory.session_edits(root, folder, "builder", "land-fix", "s-1", before)
    tests/test_indicators.py:466:    goldens = ["tests/fixtures/close-output.json", "tests/prompts/land-fix.txt"]
    tests/test_skills.py:1994:    `decisions.md`, after the yes, and `land-fix --ask` takes its id, as build's `--revise` and
    tests/test_modules.py:135:    "cmd_land_fix",
    tests/test_modules.py:139:    "_train_fix",

### Call 132

Command:
    sed -n 835,875p tests/test_board.py; sed -n 2555,2600p tests/test_board.py; sed -n 3290,3305p tests/test_board.py; grep -n "LAND_AT\|LAND_LABEL\|LAND_OPEN" scripts/board.py | head
Exit: 0
Output:
            found = board._land_progress(entry, folder, [], history, 1e9)
            if step in board.LAND_OPEN:
                assert (found["fraction"], found["typical"], found["running"]) == (None, None, True)
            else:
                assert found["fraction"] == board.CAP and found["running"] is False, step
            assert found["elapsed"] > 0
            bare = board._land_progress(entry, folder, [], {}, 1e9)
            assert (bare["fraction"], bare["running"]) == (None, True), step
        assert set(board.LAND_OPEN) == {"resolve", "fix", "mend", "cases", "wait"}


    @pytest.mark.portable
    def test_a_train_of_three_shows_its_step_place_and_wait(repo) -> None:
    112:LAND_AT = {
    117:LAND_LABEL = {
    131:LAND_OPEN = ("resolve", "mend", "cases", "wait")
    840:    open-ended step, `LAND_OPEN`), and on a stop (a train's `eject` too) the step it stopped after
    852:    at = LAND_AT.get(rec["after"] or "", LAND_AT.get(step, 0)) if stopped else LAND_AT.get(step)
    859:        label = LAND_LABEL.get(named or "", name) if i == at else name
    863:    timed = step not in LAND_OPEN and not stopped

### Call 133

Command:
    grep -n "^def landing" -A40 scripts/factory_records.py | head -60; grep -n "LAND_STEPS" scripts/factory_records.py plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    2001-    ran, or held, with no one asked, and `TRAIN_BY` or `AUTOPILOT_BY` (316), which a loop ran
    2002-    unasked. The output under an attempt is indented, so a line of it never reads as a marker."""
    2003-    unasked = {PRECHECK_BY, TRAIN_BY, AUTOPILOT_BY}
    2004-    sections = re.split(r"(?m)^## Attempt ", text)[1:]
    2005-    return sum(1 for s in sections if not unasked & set(s.splitlines()))
    2006-
    2007-
    2008-def ready_waits(text: str) -> dict[str, list[tuple[datetime, datetime]]]:
    2009-    """`runs/ready-waits.jsonl`'s rows (`READY_WAITS`, `precheck`'s) as `since` to `until` by
    2010-    `cause`; a row without both times, or out of order, is passed over."""
    2011-    out: dict[str, list[tuple[datetime, datetime]]] = {}
    2012-    for row in _json_rows(text):
    2013-        since, until = _run_time(row.get("since")), _run_time(row.get("until"))
    2014-        if since and until and since <= until and isinstance(row.get("cause"), str):
    2015-            out.setdefault(row["cause"], []).append((since, until))
    scripts/factory_records.py:205:# `LAND_STOPS` are the steps the board and `status` read as a stop, and `LAND_STEPS` the steps the
    scripts/factory_records.py:209:LAND_STEPS = (
    scripts/factory_records.py:539:    the landing's track (`LAND_STEPS`) other than a stop (`LAND_STOPS`). A record that doesn't open
    scripts/factory_records.py:554:    return name in LAND_STEPS and name not in LAND_STOPS, None
    plugins/factory/scripts/factory.py:8575:LAND_STEPS = (

### Call 134

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    "resolve": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
        "fix": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    ''', '''    "resolve": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    ''')
    rep('''LABELS = {"resolve": ("rebase", "resolving"), "fix": ("rebase", "fixing"),
              "mend"''', '''LABELS = {"resolve": ("rebase", "resolving"),
              "mend"''')
    rep('''    assert set(board.LAND_OPEN) == {"resolve", "fix", "mend", "cases", "wait"}
    ''', '''    assert set(board.LAND_OPEN) == {"resolve", "mend", "cases", "wait"}


    @pytest.mark.portable
    @pytest.mark.parametrize("stage", ["test", "shipped"])
    def test_a_landing_record_naming_fix_is_not_in_flight(tmp_path, stage) -> None:
        """456 R21: a `runs/land-step.md` an old landing left naming `fix`, a step the landing no
        longer takes, reads as no landing in flight, with no problem, for the board and `status`."""
        folder = tmp_path / "030-draft-land"
        out = {"step": "fix", "round": 1, "moves": 0, "limit": 3}
        _write(folder / factory.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z"))
        assert "fix" not in factory.LAND_STEPS and "fix" not in sdlc.factory_records.LAND_STEPS
        assert sdlc.factory_records.landing(folder, stage) == (False, None)
    ''')
    p.write_text(t)
    EOF
    grep -n "^import\|^from\|^sdlc\b\|^sdlc =\|^board =\|^factory =" tests/test_board.py | head
Exit: 0
Output:
    7:from __future__ import annotations
    9:import argparse
    10:import importlib.util
    11:import json
    12:import os
    13:import re
    14:import shutil
    15:import subprocess
    16:import sys
    17:import threading

### Call 135

Command:
    sed -n 18,60p tests/test_board.py | grep -n "sdlc\|factory\|board" ; grep -n "def _write" -A5 tests/test_board.py | head
Exit: 0
Output:
    21:sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    22:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    23:board = sdlc._load_board()
    73:def _write(path: Path, text: str) -> None:
    74-    path.parent.mkdir(parents=True, exist_ok=True)
    75-    path.write_text(text, encoding="utf-8", newline="\n")
    76-
    77-
    78-def _change(root: Path, name: str, tier: int, stage: str, title: str, depends: str = "") -> Path:

### Call 136

Command:
    sed -n 1480,1495p tests/test_factory_agent.py; sed -n 165,180p tests/test_factory_edits.py; sed -n 458,475p tests/test_indicators.py; sed -n 128,170p tests/test_modules.py
Exit: 0
Output:
        "train_path",
        "train_live",
        "train_onto",
        "train_names",
        "train_record",
        "train_running",
        "TRAIN_STATE",
        "TRAIN_RUN_LOCK",
        "TRAIN_CANCEL",
        "TRAIN_RUN_ENV",
        "TRAIN_STEPS",
        "RUN_STEPS",
        "RUN_UNDER_WAY",
        "RUN_EJECTS",
        "RUN_STOPS",
        "RERUN",
        "PUT_BACK",
        "run_lock",
        "_run_env",
        "_run_one",

### Call 137

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old[:70]); t = t.replace(old, new)
        p.write_text(t)
    edit("tests/test_factory_agent.py", [('''        ("land-fix", "builder", None, 1, "land"), ("land-review", "code", None, 1, "land"),
    ''', '''        ("land-review", "code", None, 1, "land"),
    ''')])
    edit("tests/test_factory_edits.py", [('"builder", "land-fix", "s-1", before)', '"resolver", "train-resolve", "s-1", before)')])
    edit("tests/test_indicators.py", [('"tests/prompts/land-fix.txt"]', '"tests/prompts/land-review.txt"]')])
    edit("tests/test_modules.py", [('''    "cmd_land_fix",
    ''', ''), ('''    "_train_fix",
    ''', '')])
    EOF
    ls tests/prompts | grep land-review; grep -n "train-resolve\|\"resolver\"" plugins/factory/scripts/factory.py | head -5
Exit: 0
Output:
    land-review-replayed.txt
    land-review-resolved.txt
    land-review.txt
    247:    "arbiter", "approver", "resolver",
    316:    "approver": "opus", "resolver": "sonnet",
    5275:EDITS_ROLES = ("builder", "resolver")
    8582:    "resolve": "resolve", "train-resolve": "resolve", "land-review": "review",
    8667:    "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",

### Call 138

Command:
    uv run --group dev pytest -q -n 1 tests/test_prompts.py tests/test_board.py tests/test_factory_agent.py tests/test_factory_edits.py tests/test_indicators.py tests/test_modules.py 2>&1 | tail -25
Exit: 0
Output:
            module_functions = set(_functions(module_tree))
            stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
            assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
            called_by_module = _reached(module_tree, binding)
            called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
            should_move = []
            for name, node in _functions(script_tree).items():
                if name not in called_by_module or name in called_beside:
                    continue
                rest = [n for n in script_tree.body if n is not node]
                if not any(name in _named(n) for n in rest):
                    should_move.append(name)
    >       assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    E       AssertionError: only landing.py calls these; they should move: ['patch_asks', 'patch_state']
    E       assert not ['patch_asks', 'patch_state']

    tests/test_modules.py:768: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    1 failed, 1020 passed, 68 skipped in 164.24s (0:02:44)

### Call 139

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Output:
    572 passed in 5.33s

### Call 140

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def cmd_start\|^def _start_out\|^def cli_start\|^def restart_state\|^def cmd_agent\|^def _task\b\|^def _task(\|^def _land_task\|^TASKS\b\|^TASKS =\|^TASK_ROLE\|^TASK_PURPOSE\|^RESUMES\|^PROMPT_PARTS\|^TASK_PROMPTS\|^def cmd_gate\|^def _run_check\|^def cli_gate\|^def cli_agent\|^LAND_TASKS\|^def purpose_of\|^def cmd_verdicts\|^def session_edits\|^def edit_problems\|^def _builder_session\|^def resume_session\|^def cmd_restart\|^@command" $F | head -150
Exit: 0
Output:
    11092:@command(
    11154:@command(
    11401:@command(
    11418:@command(
    11603:@command(
    11681:@command(
    11757:@command(
    12065:@command(
    12541:@command(
    13234:@command(
    13541:@command(
    13564:@command(
    13632:@command(
    13692:@command(
    13789:@command(
    13813:@command(
    13822:@command(
    13837:@command(
    13851:@command(
    13880:@command(

### Call 141

Command:
    sed -n 2400,2660p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None
    ) -> tuple[list[dict], list[str]]:
        """Every `reviews/round-<N>/`, in order (the landing's `reviews/land-<n>/` with `kind`
        `land`): each reviewer's verdict, the changes it asks for, the pre-existing problems it found
        and its nits, the arbiter's answer when there is one, and whether the round is complete for
        `reviewers`, the ones the run's depth expects. A file with no verdict `opening()` reads is a
        problem, never a guess; so is a reply `unrun` lists (`{reply path from the folder: why}`,
        `unrun_replies()`, 419 R8), whose session ran nothing its verdict could rest on: left out,
        never counted."""
        unrun = unrun or {}
        base = folder / "reviews"
        found = []
        problems = []
        cut = len(kind) + 1
        dirs = [p for p in base.glob(f"{kind}-*") if p.is_dir() and p.name[cut:].isdigit()]
        for path in sorted(dirs, key=lambda p: int(p.name[cut:])):
            n = int(path.name[cut:])
            reviews = {}

### Call 142

Command:
    sed -n 3380,3500p plugins/factory/scripts/factory.py
Exit: 0
Output:
                ticked, by, settled = m.group(1) == "x", by.strip() or None, settled.strip() or None
                options, why = sub_lines(lines[i + 1 :])
                look = m.group(4) == "look"
                current = look_current(folder, m.group(3), text.strip()) if look else True
                person = ticked and not by and not settled and not robot
                asks = m.group(4) in ("blocking", "default")
                version = answer_version(answer.strip())[1] if person and asks else None
                found.append(
                    {"id": m.group(2), "source": m.group(3), "kind": m.group(4), "text": text.strip()}
                    | {
                        "decided": ticked and not by and not settled,
                        "open": not ticked and current,
                        "answer": answer.strip() or None,
                        "current": current,
                        # Who decided a decided line: `autopilot` for its own answer, else the person.
                        "decided_by": (
                            ("autopilot" if robot else "person")
                            if ticked and not by and not settled
                            else None
                        ),

### Call 143

Command:
    sed -n 3500,3560p plugins/factory/scripts/factory.py; grep -n "^STARTS\|^HOLDS" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
        folder: Path,
    ) -> list[tuple[str, str, str, list[dict], str | None, str, str | None]]:
        """Every `- DECISION:` line an agent's reply holds, oldest first, as (source, kind, text,
        options, why, first, reason): its text is the line's with the lines it continues in folded
        in, one space between (`question_lines()`), `first` the line's text alone, its alternatives
    342:STARTS = {
    343-    "spec": {(2, "plan")},
    344-    "build": {(2, "plan"), (2, "design"), (2, "build"), (1, "plan"), (1, "build")},
    345-}
    346-# First lines the loop reads, and each required change a reviewer lists below its verdict.
    347-VERDICT_RE = re.compile(r"^VERDICT: (PASS|CHANGES)\s*$")
    348-# The approver's answer on a `checks.md` changed since the person's yes (`--task land-checks`).
    --
    2399:HOLDS = {(1, "plan"), (2, "plan"), (2, "design")}
    2400-DEP_ID_RE = re.compile(r"[^\s\[\],'\"]+")
    2401-DEP_ITEM_RE = re.compile(r"^\s+-\s*(\S.*?)\s*$")
    2402-NAMED_SPAN_RE = re.compile(r"`([^`\n]+)`")
    2403-NAMED_TOKEN_RE = <redacted>
    2404-NAMED_EXT_RE = re.compile(r"\w\.[A-Za-z0-9]+$")
    2405-

### Call 144

Command:
    wc -l plugins/factory/skills/build/*.md && sed -n 1,80p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    (an irreversible path with no `- RECOVER:` line in `decision.md`). The supervisor never lands or
    ships anything. No agent commits, pushes or merges, and a change stops if its
    `HEAD` moves.

    **Decisions that are the person's go through the supervisor.** When an agent reaches a call that
    is the person's (a trade-off the spec leaves open, a policy, scope), it raises a `- DECISION:`
    line instead of guessing, and `factory.py decisions` gathers every one into the change's ledger,
    `.sdlc/work/NNN-slug/decisions.md`. A **blocking** one pauses that change alone: the supervisor
    asks the person, writes the answer into the ledger, and the builder carries on with it. A
    **default** one lets the run go on with the agent's stated default, recorded as assumed, with
    the alternatives the agent weighed under its line. The approver weighs each open default: one the
    spec, the code or a round settles it marks `SETTLED`, and `decisions` ticks it `→ settled by the
    approver:`, its call and never the person's word; one the person can weigh from the landing's
    question it carries there (`- CONFIRM:`), left open for the landing's yes to confirm, so a READY
    needn't stop for it, unless the change touches a sensitive path or closes an issue; one it can't,
    it escalates, and with it the change. The landing's question shows them all, and
    `/sdlc-factory:decide NNN` walks the person through what is left, one at a time.

    **Under the factory, the plan is accepted by approving this run.** The builder writes `plan.md` and
    builds on it without a person reading it first, which plan mode would otherwise require; it may

### Call 145

Command:
    grep -n "restart\|^#" plugins/factory/skills/build/SKILL.md | head -80
Exit: 0
Output:
    330:what the rounds don't resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md`
    331:by `restart`. Say that the run will ask them about any blocking decision, and that every builder
    337:## A seed — opened and built behind the one question
    450:## Step 2 — WAIT for explicit approval
    453:form this run takes (a spec draft, none, a `restart`, `upgraded`), so what the yes approves is
    468:requirement` too; with a `restart`, it sends the change back and names the archive and the round.
    491:`Models` lines say `builder fable high` and add a `Fable:` line. **On a `restart` with
    537:## Step 3 — Run it
    540:restart), record it first, before `restart`, `write-spec`, `stage` or `hold`; for a seed, right
    639:run only the last `stage`. With a `restart`, run `restart` in place of both: it writes
    640:`build/round-<R>.restart.md`, renames `decision.md` to `decision-<n>.md` and sets `stage: build`,
    643:as `- [x] R<n> (person, restart): <their words, as they gave them>`, `<n>` one past the highest
    648:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
    737:     restart's or an upgrade's round has none: go back to step 1. At an upgrade's round the
    740:     the round limit counted from `P`. At a restart's round the builder is a fresh
    986:### Words for a running change
    1007:`stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.
    1009:### Words about the queue
    1043:## Step 4 — Report it ready to land
    1079:## Out of scope

### Call 146

Command:
    sed -n 170,200p plugins/factory/skills/build/SKILL.md; sed -n 296,336p plugins/factory/skills/build/SKILL.md; sed -n 450,540p plugins/factory/skills/build/SKILL.md; sed -n 630,660p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    in that order, and a rerun finishes one cut short. When the yes came with words, first write them
    at the end of `decisions.md` (`Write` it with a `# Decisions` heading first when it doesn't exist)
    as `- [x] R<n> (person, restart): <their words, as they gave them>`, `<n>` one past the highest
    `R` there, and pass `--words R<n>`; without words, leave `--words` out. The words never go on the
    command line, only their id.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
    ```

    Then go to step 2: `verdicts` names `build` at round `<R>`. **On a rerun whose `start` gave a
    `parked` with `expired` true,** clear that park after the yes and before the first `verdicts`, so
    the build is gated again rather than stopped again on the old deadline:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --clear
    ```

    It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    which reads the park as it stands. **On a rerun whose `start` gave `reask`,** the yes approved

### Call 147

Command:
    sed -n 8655,8800p plugins/factory/scripts/factory.py
Exit: 0
Output:
    }  # fmt: skip
    # Autopilot's own tasks (216): judgments with no change of their own, run only in its run's
    # children (`autopilot_running()`), each reply filed in the run's report folder, its cost too,
    # never a change's, so no change's purposes count it. The planner picks the next wave of seeds;
    # the intent-writer drafts one seed's intent. Both read and reply alone.
    AUTOPILOT_TASKS = {"wave": "autopilot-planner", "intent": "intent-writer"}
    AUTOPILOT_MODEL = "opus"
    # The build's tasks that, under autopilot, are told to say a contract they'd break or relax (R20).
    CONTRACT_TASKS = ("spec", "build", "approve")
    PART_RE = re.compile(r"^## ([a-z][a-z0-9-]*)$")


    def _prompt_file(name: str) -> dict[str, str] | str:
        """Prompt file `name`'s parts, each its lines under its `## <part>` heading with the blank
        lines around them dropped; or why it can't be sent: missing, a part missing or extra, a stray
        `$`, or a placeholder the script doesn't fill or a fill the part doesn't name
        (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
        text mode reads a CRLF checkout as LF."""
        shown = f"prompts/{name}.md"
        declared = PROMPT_PARTS[name]

### Call 148

Command:
    sed -n 10390,10660p plugins/factory/scripts/factory.py
Exit: 0
Output:
        recheck: bool = False,
    ) -> int:
        """Run one agent for one step of the change's loop, as a session of its own in the change's
        worktree, and file its reply: the builder resumed with its context for a rework, an answer or
        a mend, the spec-writer for a revision or a recheck of its draft, every other agent a fresh
        session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
        one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,
        the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence
        (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's
        line. A failed session files no reply, only its figures when it reported any, and is
        reported, never retried. A session of a role that edits (`EDITS_ROLES`) that changed a
        `WATCHED` file is a `problem` naming it, its reply filed, with the vouched `runs/edited.md`
        (`session_edits()`)."""
        state, refusal = run_state.loop_state(root, ident, None)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        cfg, _ = load_config(root)
        folder, _ = find_change(root, ident)
        if task == "train-resolve" and role not in (None, "resolver"):
            why = f"train-resolve runs the resolver, never the {role}: drop --role, or pass resolver"

### Call 149

Command:
    sed -n 10660,10980p plugins/factory/scripts/factory.py
Exit: 0
Output:
        arg("id", nargs="?", help="the change; none for autopilot's wave and intent"),
        arg("--task", choices=[*TASKS, *AUTOPILOT_TASKS], required=True),
        arg("--seed", help="the seed an intent is drafted for, for --task intent"),
        arg("--role", choices=[*REVIEWERS, "builder", "approver", "arbiter", "resolver"]),
        arg("--decision", help="the decided ledger id, for --task decided"),
        arg("--revise", help="the person's revision in decisions.md (R1), for spec"),
        arg("--recheck", action="store_true", help="send a spec draft back once"),
    )
    def cli_agent(root: Path, args) -> int:
        if args.task in AUTOPILOT_TASKS:
            if args.id:
                raise UsageError(f"--task {args.task} is autopilot's, about no change: drop the id")
            return cmd_autopilot_agent(root, args.task, args.seed)
        if not args.id:
            raise UsageError(f"--task {args.task} needs the change's id")
        if ENTRY_ID_RE.match(args.id):
            # A seed has no change yet: only its spec-writer runs before the yes (261 R3).
            if args.task != "spec":
                raise UsageError(f"{args.id} is a seed, not a change: only --task spec takes one")
            return cmd_seed_spec(root, args.id, args.revise, args.recheck)

### Call 150

Command:
    ls plugins/factory/scripts/; grep -n "def loop_state" -A60 plugins/factory/scripts/run_state.py | head -90
Exit: 0
Output:
    211-    out["first"] = first
    212-    out["restart"] = restart
    213-    out.update(upgraded=upgrade, upgrading=None, written=None, moving=None, amending=None)
    214-    meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    215-    tier, stage = factory.change_tier(folder), meta.get("stage") or None
    216-    ledger = factory.read_ledger(folder)
    217-    if tier == 2 and not decision:
    218-        moving, unplaced = _moves(folder, ledger)
    219-        out["moving"] = moving
    220-        problems += unplaced
    221-        out["amending"], unplaced = _amends(folder, ledger)
    222-        problems += unplaced
    223-    out["pending"] = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]]
    224-    out["assumed"] = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
    225-    # What an agent told the person, still unread (378 R8): beside any step, deciding none.
    226-    out["findings"] = [
    227-        {"id": d["id"], "source": d["source"], "text": d["text"]}
    228-        for d in ledger
    229-        if d["kind"] == "finding" and d["open"]
    230-    ]

### Call 151

Command:
    sed -n 9834,9870p plugins/factory/scripts/factory.py; sed -n 9990,10030p plugins/factory/scripts/factory.py; grep -n "_land_task(root, folder, task" plugins/factory/scripts/factory.py; grep -n "LAND_TASK_STEP =" -A5 plugins/factory/scripts/factory.py
Exit: 0
Output:
        # Every builder task of the run is told the versions the person approved (274 R5).
        if TASK_ROLE.get(task) == "builder" and (versions := approved_versions(folder)):
            prompt += "\n\n" + prompt_part("common", "versions", versions=versions)
        if told := direction_text(state):
            prompt = f"{prompt}\n\n{told}" if prompt else told
        return f"{prompt}\n\n{check_line(folder)}", target, append


    def _task_prompt(
        root: Path,
        folder: Path,
        state: dict,
        task: str,
    10044:        return _land_task(root, folder, task, role)
    8581:LAND_TASK_STEP = {
    8582-    "resolve": "resolve", "train-resolve": "resolve", "land-review": "review",
    8583-    "land-arbitrate": "arbitrate", "land-mend": "mend", "land-checks": "recheck",
    8584-    "land-reask": "mend",
    8585-}  # fmt: skip
    8586-# The steps that pause a run for the person, each recorded with `AFTER:`, the step it paused at: a

### Call 152

Command:
    sed -n 10030,10060p plugins/factory/scripts/factory.py; grep -n "^def _builds" -A12 plugins/factory/scripts/factory.py; grep -n "^def direction_text" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    9950-    return " ".join(told)
    9951-
    9952-
    9953-def followed(root: Path, folder: Path, state: dict, upto: int | None = None) -> str:
    9954-    """The person's directions the builder's session was sent by round `upto` (every round when
    9955-    None), as `R<k>: <words>` joined by `; `, for a reviewer, the arbiter or the approver (273
    9956-    R8): what a vouched directed record names, from the session's first round, a restart's or
    9957-    1; empty with none."""
    9958-    restart = state.get("restart")
    9959-    sent = set(directed_ids(root, folder, restart["round"] if restart else 1, upto))
    9960-    return "; ".join(f"{d['id']}: {d['words']}" for d in read_directions(folder) if d["id"] in sent)
    9961-
    9962-
    9963-def _builds(task: str, role: str | None) -> bool:
    9964-    """Whether `task` run as `role` is a builder step of the build's loop, never the landing's:
    9965-    the steps that carry the person's directions (273 R2)."""
    9966-    builder = TASK_ROLE.get(task) == "builder" or (task in ("mend", REASK) and role == "builder")
    9967-    return builder and task not in LAND_TASKS
    9968-
    9969-

### Call 153

Command:
    grep -n "^PATCH_\|^def patch_\|^def read_patch_ask\|^def built_lines\|^def unbuilt_answers\|^def answered_ids" plugins/factory/scripts/factory.py
Exit: 0
Output:
    1852:def answered_ids(root: Path, folder: Path) -> list[str]:
    4007:PATCH_REPORT_RE = re.compile(r"^patch-(\d+)\.md$")
    4008:PATCH_ASK_RE = re.compile(r"^patch-(\d+)\.ask\.md$")
    4009:PATCH_RECORDS = {
    4016:PATCH_ANSWER_RE = re.compile(r"^ANSWER: (D\d+)\s*$")
    4017:PATCH_KEPT_RE = re.compile(r"^KEPT: ((?:land|patch)-\d+): ([a-z]+): (.+?)\s*$")
    4018:PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
    4019:PATCH_BASE_RE = re.compile(r"^BASE-TREE: ([0-9a-f]{40,64})\s*$")
    4020:PATCH_UNTRACKED_RE = re.compile(r"^UNTRACKED: (.+?)\s*$")
    4021:PATCH_WHY_RE = re.compile(r"^WHY: (.+?)\s*$")
    4022:PATCH_REVIEWED_RE = re.compile(r"^REVIEWED: (yes|no)\s*$")
    4025:def patch_path(folder: Path, k: int, record: str) -> Path:
    4030:def patch_rounds(folder: Path) -> list[int]:
    4036:def read_patch_ask(folder: Path, k: int) -> dict | None:
    4060:def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    4071:def patch_state(root: Path, folder: Path) -> dict | None:
    4089:def built_lines(folder: Path) -> tuple[dict[str, int], set[str]]:
    4108:def unbuilt_answers(root: Path, folder: Path) -> list[dict]:

### Call 154

Command:
    sed -n 3995,4180p plugins/factory/scripts/factory.py
Exit: 0
Output:
            m = re.fullmatch(r"round-(\d+)\.md", path.name)
            if not m or int(m.group(1)) > rnd:
                continue
            r = int(m.group(1))
            for line in unfenced_lines(path.read_text(encoding="utf-8")):
                # Files sort as text (`round-10` before `round-2`): the higher round wins.
                v = VERSION_LINE_RE.match(line)
                if v and r >= named.get(v.group(1), (0, ""))[0]:
                    named[v.group(1)] = (r, v.group(2))
        found = []
        for d in sorted(read_ledger(folder), key=lambda d: int(d["id"][1:])):
            if not d.get("version"):
                continue
            r, text = named.get(d["id"], (None, None))
            if text != d["version"]:
                found.append({"id": d["id"], "approved": d["version"], "named": text, "round": r})
        return found


    @memo_call

### Call 155

Command:
    grep -n "^def unbuilt\|^def patch_reading\|^def _vouched_record\|^def _sent_answers\|^def reading\b\|^def reading(" scripts/factory_records.py; sed -n "$(grep -n '^def _vouched_record' scripts/factory_records.py | cut -d: -f1),+140p" scripts/factory_records.py
Exit: 0
Output:
                options.append({"option": m.group(1), "notes": m.group(2)})
            elif m := WHY_RE.match(line):
                why = why or m.group(1)
            else:
                break
        return options, why


    def open_ledger(folder: Path) -> dict:
        """The ledger's lines still open, as ship reads them (254): `assumed`, each unticked default
        as `{"id", "by", "text", "options", "why", "line"}` (`sub_lines()`, `line` from 1), `blocking`,
        each unticked blocking line as `{"id", "by", "text", "line"}`, and `problems`: `GARBLED_LEDGER`
        for an open box that won't read, a line for each open blocking line (ship's yes can't answer
        one), or a file that won't read. A look or finding line is never listed, open or not, nor is
        any ticked line: superseded, settled, decided or autopilot's. Empty with no ledger. Never
        raises."""
        found: dict = {"assumed": [], "blocking": [], "problems": []}
        path = folder / LEDGER_FILE
        # Strict, not `_text_or_empty()`: ship's yes ticks defaults in this file, so a byte that
        # won't decode is a problem it shows, never a line it reads past.

### Call 156

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old[:70]); t = t.replace(old, new)
        p.write_text(t)
    edit("plugins/factory/scripts/factory.py", [
    ('''def built_lines(folder: Path) -> tuple[dict[str, int], set[str]]:
        """Every unfenced `- BUILT: D<n>` line the builder wrote (`unfenced_lines()`): by id, the newest
        loop round whose report (`build/round-<R>.md`) holds one, and the ids any patch report
        (`build/patch-<k>.md`) holds."""
        rounds: dict[str, int] = {}
        patched: set[str] = set()
        for path in (folder / "build").glob("*.md"):
            m, p = re.fullmatch(r"round-(\\d+)\\.md", path.name), PATCH_REPORT_RE.match(path.name)
            if not (m or p):
                continue''', '''def done_patches(root: Path, folder: Path) -> set[int]:
        """The patch rounds that ended `done`: a vouched ask record and a vouched done record."""
        return {
            k
            for k in patch_rounds(folder)
            if vouched(root, folder, patch_path(folder, k, "ask"))
            and vouched(root, folder, patch_path(folder, k, "done"))
        }


    def built_lines(folder: Path, done: set[int]) -> tuple[dict[str, int], set[str]]:
        """Every unfenced `- BUILT: D<n>` line the builder wrote (`unfenced_lines()`): by id, the newest
        loop round whose report (`build/round-<R>.md`) holds one, and the ids the report of a patch
        round in `done` (`build/patch-<k>.md`) holds (R15): a running or stopped round's builds
        nothing yet."""
        rounds: dict[str, int] = {}
        patched: set[str] = set()
        for path in (folder / "build").glob("*.md"):
            m, p = re.fullmatch(r"round-(\\d+)\\.md", path.name), PATCH_REPORT_RE.match(path.name)
            if not (m or (p and int(p.group(1)) in done)):
                continue'''),
    ('''    other than the builder raised (218). Built when a builder report of a round past the one its
        `source` names, or any patch report, holds''', '''    other than the builder raised (218). Built when a builder report of a round past the one its
        `source` names, or a `done` patch round's report (`done_patches()`, R15), holds'''),
    ('''    rounds, patched = built_lines(folder)
        directed''', '''    rounds, patched = built_lines(folder, done_patches(root, folder))
        directed'''),
    ])
    edit("scripts/factory_records.py", [
    ('''    that its directed and answered records count only while `ledger` vouches for them, and none
        with no ledger. Each `{id, source, question, why}`."""
        try:
            text = _text_or_empty(folder / LEDGER_FILE)
        except OSError:
            return []
        rounds: dict[str, int] = {}
        patched: set[str] = set()
        for path in (folder / "build").glob("*.md"):
            m, p = re.fullmatch(r"round-(\\d+)\\.md", path.name), PATCH_REPORT_RE.match(path.name)
            if not (m or p):
                continue''', '''    that its directed and answered records, and a patch round's ask and done records, count only
        while `ledger` vouches for them, and none with no ledger. Each `{id, source, question, why}`."""
        try:
            text = _text_or_empty(folder / LEDGER_FILE)
        except OSError:
            return []
        done = _done_patches(folder, ledger)
        rounds: dict[str, int] = {}
        patched: set[str] = set()
        for path in (folder / "build").glob("*.md"):
            m, p = re.fullmatch(r"round-(\\d+)\\.md", path.name), PATCH_REPORT_RE.match(path.name)
            if not (m or (p and int(p.group(1)) in done)):
                continue'''),
    ('''def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:''', '''def _done_patches(folder: Path, ledger: Path | None) -> set[int]:
        """The patch rounds `ledger` vouches ended `done`: `factory.py`'s `done_patches()`."""
        found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
        done = set()
        for k in (int(m.group(1)) for m in found if m):
            name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
            if all(_vouched_record(folder, name[r], ledger) is not None for r in ("ask", "done")):
                done.add(k)
        return done


    def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:'''),
    ])
    EOF
    grep -n "BUILT_ALL\|patch-1" tests/test_board.py tests/test_factory_decisions.py tests/test_modules.py tests/test_sdlc.py | head -30
Exit: 0
Output:
    tests/test_board.py:120:    _write(three / "build" / "patch-1.md", BUILT_ALL)  # its answer built (456)
    tests/test_board.py:1407:    _write(folder / "build" / "patch-1.md", BUILT_ALL)
    tests/test_board.py:1413:BUILT_ALL = "Patched.\n" + "".join(f"- BUILT: D{n}: built\n" for n in range(1, 10))
    tests/test_board.py:5234:    _vouch(repo, ready, "build/patch-1.ask.md", "ANSWER: D1\nBASE-TREE: " + "a" * 40 + "\n")
    tests/test_board.py:5242:    _vouch(repo, ready, "build/patch-1.stop.md", "STOP\nWHY: the gate was red three times\n")
    tests/test_board.py:5265:    _write(folder / "build" / "patch-1.md", "Patched.\n- BUILT: D1: paged at 100\n")
    tests/test_factory_decisions.py:1179:    (folder / "build" / "patch-1.md").write_text(

### Call 157

Command:
    sed -n 100,125p tests/test_board.py; sed -n 1390,1415p tests/test_board.py; sed -n 5215,5275p tests/test_board.py; sed -n 1165,1190p tests/test_factory_decisions.py
Exit: 0
Output:
        root = _change(tmp_path, stage="test")
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decisions.md").write_text(UNBUILT_LEDGER, encoding="utf-8", newline="\n")
        _build_report(root, 1)
        _build_report(
            root, 2, "- BUILT: D4: kept forever\n", "- BUILT: D5: capped at 9\n",
            "```\n- BUILT: D8: quoted\n```\n",
        )  # fmt: skip
        (folder / "build" / "patch-1.md").write_text(
            "Patched.\n- BUILT: D9: trimmed\n", encoding="utf-8", newline="\n"
        )
        assert factory.record_directed(root, folder, 1, ["D6", "D14"])
        (folder / "build" / "round-3.directed.md").write_text("DIRECTED: D7\n", encoding="utf-8")
        # What a first `agent --task decided` leaves (456 D1): an answered record, vouched or not.
        answered = factory.answered_text(["D18"], "report")
        factory._vouch(root, folder, factory.answered_path(folder, 2), answered)
        factory.answered_path(folder, 2).write_text(answered, encoding="utf-8", newline="\n")
        factory.answered_path(folder, 3).write_text(
            factory.answered_text(["D19"], "report"), encoding="utf-8", newline="\n"
        )

### Call 158

Command:
    grep -n "^def _vouch" -A15 tests/test_board.py; grep -n "^def _unbuilt_ready" -A20 tests/test_board.py; sed -n 60,98p tests/test_board.py | grep -n "git\|def " 
Exit: 0
Output:
    5209-
    5210-
    5211-@pytest.mark.portable
    5212-def test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you(
    5213-    repo, monkeypatch, capsys
    5214-) -> None:
    5215-    """456 R5: at `test`, an answer the build doesn't follow is `build answers D<n>` for a READY
    5216-    and an ESCALATE alike, so neither is Ready nor answered; a patch round running silences it
    5217-    and makes the column Building; a stopped one is `patch round <k> stopped: <why>`. `status`
    5218-    reads the same needs."""
    5219-    ready = _unbuilt_ready(repo, "050-ready-unbuilt")
    5220-    esc = _escalated(repo, "051-esc-unbuilt", "test", commit=["src/esc.py"])
    7:def _git(root: Path, *args: str) -> str:
    9:        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    14:def _write(path: Path, text: str) -> None:
    19:def _change(root: Path, name: str, tier: int, stage: str, title: str, depends: str = "") -> Path:
    30:def repo(tmp_path: Path) -> Path:
    36:    _git(root, "init", "-q", "-b", "main")
    37:    _git(root, "add", "-A")
    38:    _git(root, "commit", "-q", "-m", "init")

### Call 159

Command:
    sed -n 86,98p tests/test_board.py; sed -n 125,165p tests/test_board.py
Exit: 0
Output:
        )
        assert one["next"] == "plan mode, then build it"
        assert one["title"] == "001 — Reopen drafts" and one["open_questions"] == 1
        assert one["undone"] == ["say why a draft closes"] and one["issue"] is None
        assert one["files"] == ["intent.md", "notes.md"] and one["problems"] == []
        assert (two["column"], two["next"]) == ("designing", "plan mode, then build it")
        assert two["depends_on"] == ["001"] and two["unfilled"] == ["spec.md"] and two["checks"] == 1
        assert "rounds" not in two, "a change built by hand has no factory fields"
        assert "progress" not in one and "progress" not in two, "nor a step track"


    @pytest.mark.portable
    def test_a_factory_run_shows_its_rounds_decision_and_ledger(repo) -> None:
        three = _cards(repo)["003-draft-export"]
        assert (three["mode"], three["column"], three["decision"]) == ("factory", "ready", "READY")
        assert three["next"].startswith("/sdlc:ship")
        first, second = three["rounds"]
        assert first["reviews"] == {"code": {"verdict": "CHANGES", "changes": 2},
                                    "test": {"verdict": "PASS", "changes": 0}}  # fmt: skip
        assert first["verified"] == {"kept": 1, "dropped": 1} and first["built"]

### Call 160

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old[:70]); t = t.replace(old, new)
        p.write_text(t)
    edit("tests/test_board.py", [
    ('''    _write(three / "build" / "patch-1.md", BUILT_ALL)  # its answer built (456)
    ''', '''    _patched(root, three)  # its answer built (456)
    '''),
    ('''    _write(folder / "build" / "patch-1.md", BUILT_ALL)
        return folder


    # A patch report saying the answers `TICKED` and its kin give are built (456 R1), so a fixture's
    # ticked answers read as the build's, not as answers it doesn't follow.
    BUILT_ALL = "Patched.\\n" + "".join(f"- BUILT: D{n}: built\\n" for n in range(1, 10))
    ''', '''    _patched(root, folder)
        return folder


    # A patch report saying the answers `TICKED` and its kin give are built (456 R1), so a fixture's
    # ticked answers read as the build's, not as answers it doesn't follow.
    BUILT_ALL = "Patched.\\n" + "".join(f"- BUILT: D{n}: built\\n" for n in range(1, 10))


    def _patched(root: Path, folder: Path, k: int = 1, report: str = BUILT_ALL) -> None:
        """Patch round `k` of change `folder` done, its ask and done records vouched in `root`'s
        records ledger, its report `report` (R15: only a done round's `BUILT` lines count)."""
        _vouch(root, folder, f"build/patch-{k}.ask.md", "BASE-TREE: " + "a" * 40 + "\\n")
        _vouch(root, folder, f"build/patch-{k}.done.md", "DONE\\nREVIEWED: no\\n")
        _write(folder / "build" / f"patch-{k}.md", report)
    '''),
    ('''    _write(folder / "build" / "patch-1.md", "Patched.\\n- BUILT: D1: paged at 100\\n")
        _write(folder / "decisions.md", "# Decisions\\n\\n"''', '''    _write(folder / "build" / "patch-1.md", "Patched.\\n- BUILT: D1: paged at 100\\n")
        assert _cards(repo)["052-ready-row"]["unbuilt_row"], "R15: a round not done builds nothing"
        _patched(repo, folder, report="Patched.\\n- BUILT: D1: paged at 100\\n")
        _write(folder / "decisions.md", "# Decisions\\n\\n"'''),
    ])
    edit("tests/test_factory_decisions.py", [
    ('''    (folder / "build" / "patch-1.md").write_text(
            "Patched.\\n- BUILT: D9: trimmed\\n", encoding="utf-8", newline="\\n"
        )
    ''', '''    (folder / "build" / "patch-1.md").write_text(
            "Patched.\\n- BUILT: D9: trimmed\\n", encoding="utf-8", newline="\\n"
        )
        for record, text in (("ask", "BASE-TREE: " + "a" * 40 + "\\n"), ("done", "DONE\\n")):
            path = factory.patch_path(folder, 1, record)
            factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\\n")
        # R15: a round with no done record builds nothing, whatever its report says.
        factory._vouch(root, folder, factory.patch_path(folder, 2, "ask"), "BASE-TREE: " + "b" * 40)
        factory.patch_path(folder, 2, "ask").write_text("BASE-TREE: " + "b" * 40, encoding="utf-8")
        (folder / "build" / "patch-2.md").write_text("- BUILT: D17: done\\n", encoding="utf-8")
    '''),
    ])
    EOF
    grep -n "D17" tests/test_factory_decisions.py | head -3; grep -n "^def _escalated" -A3 tests/test_board.py | head -4
Exit: 0
Output:
    1161:    "- [x] D17 (builder round 1, blocking): Use v2? → decided: approved @ fig-v12\n"
    1189:    (folder / "build" / "patch-2.md").write_text("- BUILT: D17: done\n", encoding="utf-8")
    1218:        ("D17", "changed"),  # a version approved is an answer
    1399:def _escalated(root: Path, name: str, stage: str, commit=()) -> Path:
    1400-    """A factory change in a worktree of its own, as a run leaves one the approver escalated: a
    1401-    round built and reviewed, `decision.md` saying ESCALATE, and `stage:` at whatever the person's
    1402-    answer moved it to."""

### Call 161

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_board.py tests/test_modules.py -k "unbuilt or built or patch or board or modules" 2>&1 | tail -8
Exit: 75
Output:
    456-answers-built-before-landing: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 162

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py tests/test_board.py tests/test_modules.py -k "unbuilt or built or patch or core_reads" 2>&1 | tail -8
Exit: 0
Output:
    E         Extra items in the left set:
    E         'D9'
    E         Use -v to get more diff

    tests/test_modules.py:2535: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does
    1 failed, 21 passed, 856 deselected in 10.08s

### Call 163

Command:
    sed -n 2505,2560p tests/test_modules.py
Exit: 0
Output:
        root = folder.parents[2]
        ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
        assert [u["id"] for u in records.unbuilt(folder, ledger)] == ["D3"]

        ask = factory.patch_path(folder, 1, "ask")
        ask.write_text("ANSWER: D3\n", encoding="utf-8", newline="\n")
        assert records.patch_reading(folder, ledger) is factory.patch_state(root, folder) is None
        factory._vouch(root, folder, ask, "ANSWER: D3\n")
        assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
        assert factory.patch_state(root, folder)["state"] == "running"
        assert records.patch_reading(folder) is None, "no ledger: no patch round counts"
        stop = factory.patch_path(folder, 1, "stop")
        stop.write_text("WHY: red\n", encoding="utf-8", newline="\n")
        factory._vouch(root, folder, stop, "WHY: red\n")
        assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
        assert factory.patch_state(root, folder) == {"round": 1, "state": "stopped", "why": "red"}

        cases = ["a\n```\nb\n```\nc", "~~~~\nx\n~~~\ny\n~~~~\nz", "```text\nnever closed", "``` `x`\nk"]
        for text in cases:

### Call 164

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_modules.py"); t=p.read_text()
    old='''    assert without - {u["id"] for u in factory.unbuilt_answers(root, folder)} == {"D6", "D18"}
    '''
    assert t.count(old)==1
    t=t.replace(old,'''    # No ledger: no directed or answered record (D6, D18) nor a done patch round (D9) counts.
        assert without - {u["id"] for u in factory.unbuilt_answers(root, folder)} == {"D6", "D9", "D18"}
    ''')
    t=t.replace('''    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record
        counts, erring''','''    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
        done patch round counts, erring''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_modules.py -k "core_reads" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 156 deselected in 2.15s

### Call 165

Command:
    F=plugins/factory/scripts/factory.py; sed -n 7554,7730p $F
Exit: 0
Output:
        it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
        once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
        first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
        `check`'s place when the base branch names both (`_round_command()`, 321), its attempt marked
        `Scope: round`, and the output names the `scope` (and `why`, when the round fell back to
        `check`). PASS only on exit 0, within `GATE_TIMEOUT`, with
        the tree as it found it. Writes only that file, its copy of the output holding no path of
        this machine's (`_placeholders()`): the record is committed with the change. git's answers
        are kept for this call alone (`memo_call`, 326, 388 R8), emptied once its slot is taken."""
        return _gate_step(root, ident, land, build)


    @command(
        "gate",
        "run the base branch's gate on the newest build",
        arg("id"),
        arg("--land", action="store_true", help="on the change as a landing rebased it"),
        arg("--build", action="store_true", help="with --land: [commands] build, at a train's tip"),
    )
    def cli_gate(root: Path, args) -> int:

### Call 166

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def _round_command" -A40 $F | head -50; grep -n "^def build_hash" -A25 $F
Exit: 0
Output:
    5105-        digest.update(b"\0")
    5106-    return digest.hexdigest()[:16]
    5107-
    5108-
    5109-def land_gate_path(folder: Path, n: int) -> Path:
    5110-    """The gate on a change rebased while landing, landing round `n`: beside the builder's
    5111-    reports, never under `reviews/land-<n>/`, whose every file the landing reads as a review."""
    5112-    return folder / "build" / f"land-{n}.gate.md"
    5113-
    5114-
    5115-def land_build_path(folder: Path, n: int) -> Path:
    5116-    """The base branch's `[commands] build` on a landing train's tip, landing round `n`, in the gate
    5117-    file's shape (`gate --land --build`): beside the gate's record."""
    5118-    return folder / "build" / f"land-{n}.build.md"
    5119-
    5120-
    5121-def land_checks_path(folder: Path, n: int) -> Path:
    5122-    """The approver's judgement of a `checks.md` changed since the person's yes, landing round
    5123-    `n` (`agent --task land-checks`): never under `reviews/land-<n>/`, read there as a review."""
    5124-    return folder / "build" / f"land-{n}.checks.md"

### Call 167

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def snapshot_path\|^def cmd_snapshot\|^def _snapshot\|^def snapshot_text\|^def read_snapshot" $F; sed -n "$(grep -n '^def cmd_snapshot' $F | cut -d: -f1),+50p" $F; grep -n "^def land_unreviewed" -A50 plugins/factory/scripts/landing.py
Exit: 0
Output:
    878-
    879-
    880-UNREVIEWED_UNKNOWN = "no snapshot of its last review"
    881-# What the yes does for a change past `[land] behind` (415): `train --begin` brings it up to date
    882-# on the base before its first stack (`_bring_up_behind()`), said in its signal and the question.
    883-BEHIND_SAID = (
    884-    "brought up to date on the base before its first stack, a conflict git can't settle left out "
    885-    "for you to resolve by hand"
    886-)
    887-
    888-
    889-# Each signal's kind (216 R25), in the order `land_signals()` can give them: what autopilot's
    890-# change-risk budget weighs (`[autopilot.risk]`), counted by the script, never judged by a model.
    891-# `unread` is a preflight that couldn't be read, so nothing else is known.
    892-SIGNAL_KINDS = (
    893-    "sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open", "finding",
    894-    "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",
    895-    "person", "cases", "probe", "deploy", "commands", "nits", "held", "unread",
    896-)  # fmt: skip
    897-

### Call 168

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1780,1810p $F; grep -n "^def _landing_hashes\|^def _tree_hashes\|^def _changed_paths\|^def _changed_with_fork" -A14 $F | head -70
Exit: 0
Output:
    5048-        file = root / p
    5049-        found[p] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else "deleted"
    5050-    return found
    5051-
    5052-
    5053:def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    5054-    """`_tree_hashes()` less every path that can never land (`landing._unlanded()`, 415), a
    5055-    gate's output the base ignores: the one rule a round's snapshot, the gate's before/after
    5056-    compare and `accept_build()`'s digest share, so ignored output never moves any of them (422).
    5057-    Nothing is deleted: such a path is only not counted."""
    5058-    hashes = _tree_hashes(root, base)
    5059-    never = landing._unlanded(root, base, list(hashes))
    5060-    return {p: digest for p, digest in hashes.items() if p not in never}
    5061-
    5062-
    5063-@memo_call
    5064-def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    5065-    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    5066-    left it, so the next round's reviewers read what the rework changed, but a path that can never
    5067-    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's

### Call 169

Command:
    grep -n "REPLY_RE\|def evidence_record\|def evidence_problems\|EVIDENCE_ROLES =" -A6 plugins/factory/scripts/evidence.py | head -60
Exit: 0
Output:
    335:def evidence_record(folder: Path, target: Path) -> Path | None:
    336-    """The evidence record of the reply at `target` in change `folder`: `build/<kind>-<n>.md`'s is
    337-    `build/<kind>-<n>.evidence.md`, `reviews/<kind>-<n>/<role>.md`'s is
    338-    `build/<kind>-<n>.<role>.evidence.md` for a role that runs the change, `<kind>` `round` or
    339-    `land`. None for any other file."""
    340:    m = REPLY_RE.match(target.relative_to(folder).as_posix())
    341-    if not m or (m.group(1) == "build") == bool(m.group(4)):
    342-        return None
    343-    if m.group(4) and m.group(4) not in RUNS_THE_CHANGE:
    344-        return None
    345-    role = f".{m.group(4)}" if m.group(4) else ""
    346-    return folder / "build" / f"{m.group(2)}-{m.group(3)}{role}.evidence.md"
    --
    1046:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1047-    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge.
    1048-    With the reply's record there and vouched for
    1049-    (`evidence_record()`, `vouched()`), each command its `## Evidence` cites is checked against
    1050-    the record's last run of it (R8): never run, run with no exit, or, for the builder and the
    1051-    resolver alone, exited non-zero; its `exit:` lines and copied output are never read, and a
    1052-    `$ ` line that never ran but that a call printed is copied output. A citation no call ran

### Call 170

Command:
    grep -rn "REPLY_RE\|round|land" scripts/*.py plugins/factory/scripts/*.py tests/test_modules.py | grep -v "^.*#" | head -20
Exit: 0
Output:
    scripts/factory_records.py:1198:REPLY_RE = re.compile(r"^reviews/(?:round|land)-\d+/([^/]+\.md)$")
    scripts/factory_records.py:1201:GATE_RECORD_RE = re.compile(r"^build/(?:(?:round|land)-\d+\.gate|gate|land-accept)\.md$")
    scripts/factory_records.py:1247:    reply = REPLY_RE.match(rel)
    plugins/factory/scripts/evidence.py:188:REPLY_RE = re.compile(r"^(build|reviews)/(round|land)-(\d+)(?:\.md|/([a-z-]+)\.md)$")
    plugins/factory/scripts/evidence.py:340:    m = REPLY_RE.match(target.relative_to(folder).as_posix())
    tests/test_modules.py:223:    "REPLY_RE", "RECORD_EXIT_RE", "REDACTED", "SECRET_NAME", "SECRET_SHAPES",

### Call 171

Command:
    L=plugins/factory/scripts/landing.py; grep -n "^def cmd_land\b\|^def cmd_land(\|^def _land_step\|^def _amend_record\|^PATCH_STRAYS\|^def _put_back\|^def _train_reading" $L; sed -n "$(grep -n '^def _amend_record' $L | cut -d: -f1),+45p" $L
Exit: 0
Output:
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
        """A move of the register alone (`register_only()`), followed without a re-stack: the train
        expects the new tip, and counts the move apart from `moves` (270 R2, R3)."""
        state["expected"] = tip
        state["register_moves"] = state.get("register_moves", 0) + 1

### Call 172

Command:
    L=plugins/factory/scripts/landing.py; sed -n 400,520p $L
Exit: 0
Output:
    def severity_words(worktree: Path) -> tuple[list[str] | None, str]:
        """The process doc's severity words, from `sdlc.py bugs`'s `severities`, or None and what it
        said when it can't be read."""
        _, data, said = factory._sdlc(["bugs"], worktree)
        words = (data or {}).get("severities")
        return (words, "") if isinstance(words, list) else (None, said)


    # The most paths one `- RECOVER:` subject's brace lists may name (298 R9, nit 2026-12-04-7):
    # past it the subject covers nothing, before a long chain of `{a,b}` is expanded.
    RECOVER_PATHS_MAX = 256


    def recover_subjects(subject: str) -> list[str] | None:
        """The paths and patterns a `- RECOVER:` item's subject names: split on the commas outside
        `{…}` and `(…)`, each piece's trailing `(…)` note dropped and its backticks stripped, and a
        `{a,b}` brace list expanded to each path it names. None when a bracket doesn't balance, or
        the brace lists would name more than `RECOVER_PATHS_MAX` paths, so the subject covers nothing
        and the refusal quotes it (`covering_none()`)."""

### Call 173

Command:
    L=plugins/factory/scripts/landing.py; sed -n 80,95p $L; sed -n 2264,2420p $L
Exit: 0
Output:
            )
            return [], why, UNSNAPPED
        # Each path joined to its flag, so a name that starts with `-` is never read as an option.
        return [*leave, *(f"--add={p}" for p in found)], None, None


    def _git_run(
        root: Path,
        args: list[str],
        *,
        input: str | None = None,
        env: dict | None = None,
        binary: bool = False,
    ) -> subprocess.CompletedProcess:
        """The one way `landing.py` starts git (326): `git -C <root> <args>`, its output captured,
        UTF-8 text unless `binary` (bytes, for a blob written back as it is), never `check`, never a
        shell, in `factory.git_env()`'s environment with `env`'s values over it (333). A command
        `factory._git_class()` calls a `write` (the commit, an amend, a rebase, a reset) empties an
        open memo first, so a read after it is git's; nothing it runs is kept. Raises what
        `subprocess.run` raises."""

### Call 174

Command:
    L=plugins/factory/scripts/landing.py; sed -n 3415,3490p $L
Exit: 0
Output:
                now = _worktree_print(tree, folder) if mine.get("failed_print") else None
                if now is None or now == mine["failed_print"]:
                    said = ": nothing in its worktree changed since it refused" if now else ""
                    return ejecting(name, mine["failed"] + said, "refusal")
                mine.update(failed=None, failed_print=None, retried=bool(mine.get("failed_in_rebase")),
                            failed_in_rebase=None)  # fmt: skip
                if mine.get("fault_cause") == "refusal":
                    mine.update(fault=None, fault_cause=None)
            head = _landing_commit(tree, name)
            if head is None:
                ready_ = _land_readiness(tree, folder, state["by"])
                if ready_["refusal"]:
                    return ejecting(name, ready_["refusal"], "refusal")
                return done("commit", name, before=ready_["before"])
            if mine.get("pre") is None:
                mine["pre"] = head
                mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)
        # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
        # there (its conflict resolved), before any gate, so the gate and the review read it (154).
        for name in live:

### Call 175

Command:
    git show HEAD:plugins/factory/scripts/landing.py | grep -n "# 2. Each stacked" -A4
Exit: 0
Output:
    3766:    # 2. Each stacked on the one before it; a fix the person asked for made once its change sits
    3767-    # there (its conflict resolved), before any gate, so the gate and the review read it (154).
    3768-    for name in live:
    3769-        mine, tree = state["changes"][name], trees[name]
    3770-        if factory._rebasing(tree):

### Call 176

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/landing.py"); t=p.read_text()
    old='''    # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
        # there (its conflict resolved), before any gate, so the gate and the review read it (154).
    '''
    assert t.count(old)==1
    t=t.replace(old,'''    # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
        # reading stops on it once its change sits there, before any gate (R21).
    ''')
    old='''        head = _landing_commit(tree, name)
            if head is None:
                ready_ = _land_readiness(tree, folder, state["by"])
                if ready_["refusal"]:
                    return ejecting(name, ready_["refusal"], "refusal")
                return done("commit", name, before=ready_["before"])
            if mine.get("pre") is None:
    '''
    assert t.count(old)==1
    t=t.replace(old,'''        head = _landing_commit(tree, name)
            if head is None:
                ready_ = _land_readiness(tree, folder, state["by"])
                if ready_["refusal"]:
                    return ejecting(name, ready_["refusal"], "refusal")
                return done("commit", name, before=ready_["before"])
            if mine.get("pre") is None and patch_unamended(tree, folder):
                # A change put back with a done patch round: `land` amends it into the landing commit
                # before `pre` is set, so a later put-back keeps it (456 R18).
                return done("commit", name, before=[])
            if mine.get("pre") is None:
    ''')
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 177

Command:
    F=plugins/factory/scripts/factory.py; grep -n "AGENT_SESSION_ENV" $F | head; grep -n "^def read_revision\|^def read_restart_words\|^def person_words\|(person, restart)\|^def read_person_line" $F | head; grep -n "^def _base_factory\|^def base_factory\|^def _base_toml\|def _factory_at\|^def load_config" $F
Exit: 0
Output:
    5301:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    5309:    """`AGENT_SESSION_ENV` as this process has it, to give back to an agent's own command, which
    5311:    value = os.environ.get(AGENT_SESSION_ENV)
    5312:    return {AGENT_SESSION_ENV: value} if value else {}
    7412:    `AGENT_SESSION_ENV`, which an agent's own commands get back (`session_marker()`, 378 R4); with
    7424:        AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD, AGENT_SESSION_ENV,
    8061:    an agent's session (`AGENT_SESSION_ENV`, R4), at any stage but `build`, with no words, words
    8064:    if os.environ.get(AGENT_SESSION_ENV):
    8065:        why = f"tell is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    8310:    if os.environ.get(AGENT_SESSION_ENV):
    402:# any, as a ticked `R<k> (person, restart)` line in `decisions.md`, which the ledger reads past.
    3171:def read_restart_words(folder: Path, ident: str) -> str | None:
    3185:    archive that doesn't exist, or a `WORDS:` id no `(person, restart)` line holds."""
    3205:                f"{where} names {words}, which no `- [x] {words} (person, restart): …` line in "
    8449:    `(person, restart)` line in `decisions.md`, named in the record. Writes only the change's
    8465:        why = f"{words} isn't a `- [x] {words} (person, restart): …` line in decisions.md"
    8875:def read_revision(folder: Path, ident: str) -> str | None:
    962:def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    1070:def _base_factory(root: Path) -> dict:

### Call 178

Command:
    F=plugins/factory/scripts/factory.py; sed -n 3165,3185p $F; sed -n 8865,8890p $F; sed -n 1060,1095p $F; sed -n 962,975p $F; grep -n '"reviewers"' $F | head -8
Exit: 0
Output:
        never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
        that is the file's text, read in place of this checkout's (`_run_fields()`). The base
        branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
        with git_memo():
            return _load_config(root, text)


    def _load_config(root: Path, text: str | None) -> tuple[dict, list[str]]:
        light = DEFAULTS["light"]
        cfg = {
            "reviewers": list(DEFAULTS["reviewers"]),
            "rounds": DEFAULTS["rounds"],
    261:    "reviewers": ["code", "security", "test", "behaviour"],
    263:    "light": {"reviewers": ["code"], "rounds": 2},
    974:        "reviewers": list(DEFAULTS["reviewers"]),
    979:            "reviewers": list(light["reviewers"]),
    1435:    reviewers = data.get("reviewers", into["reviewers"])
    1453:            into["reviewers"] = known
    1454:            taken = "reviewers" in data
    1474:        return list(light["reviewers"])

### Call 179

Command:
    F=plugins/factory/scripts/factory.py; sed -n 975,1060p $F; sed -n 255,300p $F
Exit: 0
Output:
        "autopilot": {},
        # The machine's budget (355), the base branch's alone (`_machine()`): `slots`, the pool every
        # heavy step takes its weight from (`step_weight()`). Unset, the usable cores.
        "machine": {"slots": None},
        # The most `factory.py gate` runs at once, inside the pool: one by default. Deprecated in
        # favour of `[machine] slots` (`.sdlc/deprecations.toml`'s `gate-jobs`), still read.
        "gate_jobs": 1,
        # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the
        # exit code meaning "busy", opt-in with no default; how many minutes a park may last; and how
        # many minutes to wait before asking again when the host names no `SDLC-BUSY-UNTIL`.
        "park": {"exit": None, "deadline": 60, "retry": 5},
        # What an evidence record never holds beyond a credential (354), the base branch's alone
        # (`_evidence()`): regular expressions a host's own content check refuses, each match written
        # as `evidence.REDACTED` (`evidence_redact()`). Unset, only the credential shapes are.
        "evidence": {"redact": []},
    }  # fmt: skip
    # A top-level key of `factory.toml` the factory still reads but is dropping (357 R1): what
    # replaces it, the release that stops reading it, and the value that makes its line a no-op. Its
    # warning is built from this (`_machine()`); core keeps a copy, `FACTORY_KEYS`, for setup's
    # drift, pinned by `tests/test_machine.py`, which outlives an entry here until its `until`.

### Call 180

Command:
    F=plugins/factory/scripts/factory.py; sed -n "$(grep -n '^def mend_problems' $F | cut -d: -f1),+22p" $F; sed -n 5442,5470p $F; grep -n "^def verdict_unread\|^def reviewer_told\|^def check_line\|^def autopilot_running\|^def mended\b\|^def mended(\|^def _unvouched_refusal\|^def _vouch\b\|^def _vouch(\|^def vouched(\|^def read_gate_file\|^def git_env\|^def _git(\|^def _git_z" $F
Exit: 0
Output:
        if not vouched(root, folder, path):
            return [f"{rel} isn't a record the script wrote: remove it, then rerun"]
        sections: list[dict[str, str]] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition(": ")
            if key == "EDITED":
                sections.append({"EDITED": value.strip()})
            elif key in ("BY", "WAS", "COPY", "TOLD") and sections:
    793:def _git(root: Path, *args: str) -> str | None:
    799:def _git_z(root: Path, *args: str) -> list[str] | None:
    868:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    2851:def verdict_unread(path: Path) -> bool:
    2858:def reviewer_told(problems: list[str], folder: Path, reply: Path) -> str:
    5127:def read_gate_file(path: Path) -> dict | None:
    5202:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    5231:def vouched(root: Path, folder: Path, path: Path) -> bool:
    5542:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    6766:def autopilot_running(root: Path) -> bool:
    9003:def mended(folder: Path) -> set[tuple[str, int]]:
    9942:def check_line(folder: Path) -> str:

### Call 181

Command:
    F=plugins/factory/scripts/factory.py; sed -n 780,880p $F; sed -n 5127,5160p $F; sed -n 9003,9020p $F; sed -n 2851,2875p $F
Exit: 0
Output:
    def reviewer_told(problems: list[str], folder: Path, reply: Path) -> str:
        """A reviewer's mend or reask words for the stop's `problems`: the `unrun` part when they name
        its reply unrun (419 R11), chosen first, since an unrun reply may be unread too; else
        `verdict_told()`'s for a reply with no verdict read; else the evidence mend's."""
        where = reply.relative_to(folder).as_posix()
        if unrun_told(problems, where):
            return prompt_part("mend", "unrun")
        return verdict_told(reply) if verdict_unread(reply) else evidence_mend(problems, where)


    def verdict_told(path: Path) -> str:
        """The mend's words for a reply `verdict_unread()` names, saying which the script found."""
        if bare_changes(path):
            return prompt_part("mend", "no-change")
        return prompt_part("mend", "verdict" if preamble(path) else "no-verdict")


    def asked_changes(reviews: dict) -> list[tuple[str, str, str]]:

### Call 182

Command:
    F=plugins/factory/scripts/factory.py; sed -n 8405,8500p $F; sed -n 6766,6780p $F; sed -n 5202,5245p $F
Exit: 0
Output:
                _unlock(fd)
        finally:
            os.close(fd)


    def vouched(root: Path, folder: Path, path: Path) -> bool:
        """Whether the record at `path`, in change `folder`, is one the script wrote: a ledger line
        names this change, this record's path and the hash of the file as it stands. A missing or
        unreadable file or ledger vouches nothing, and a line that won't parse is skipped."""
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return False
        return vouched_text(root, folder, path.relative_to(folder).as_posix(), text)


    def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
        """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
        names change `folder`, `record` (its POSIX path from the folder) and `text`'s hash."""
        where = _slot_dir(root)

### Call 183

Command:
    grep -n "^R7\.\|^R1\.\|^R2\.\|^R3\.\|^R4\.\|^R5\.\|^R6\." -A6 .sdlc/work/456-answers-built-before-landing/spec.md | head -60; grep -n "^def unbuilt_signals" -A60 plugins/factory/scripts/landing.py
Exit: 0
Output:
    1237-) -> tuple[list, list]:
    1238-    """Why change `folder` needs the person at the batch's gate (`signals`), and why it can't land
    1239-    in a batch at all, only by hand (`excluded`): what `sdlc.py preflight` reads of its risk, its
    1240-    notes, its checks, its skills' cases and its issues, and what the run left in its folder,
    1241-    a resolved conflict no reviewer has seen among it (`resolution_signals()`), its acceptance
    1242-    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3),
    1243-    each hold autopilot recorded on it (`autopilot_holds()`), and a red CI on
    1244-    the base branch's tip (preflight's `ci`), and what the build doesn't follow yet
    1245-    (`unbuilt_signals()`, 456 R7). The exclusions
    1246-    are an irreversible path the approver proposed no way back for, and a bug it proposed that
    1247-    `bad_bugs()` refuses.
    1248-    A nit to file is a signal, so no agent's nit is filed without the person's yes. `unreviewed` is
    1249-    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    1250-    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    1251-    the same order (216 R25). `behind` is how far the change's branch is behind the base branch
    1252-    and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
    1253-    commits or more (289 R1), never an exclusion: `train --begin` brings such a change up to date
    1254-    before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
    1255-    `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
    1256-    answer it couldn't read, is a signal, never an exclusion (R8). The close keys the change's own

### Call 184

Command:
    cat plugins/factory/prompts/fix.md plugins/factory/prompts/land-review.md; cat plugins/factory/prompts/decided.md | head -40; git show HEAD:plugins/factory/prompts/land-fix.md
Exit: 0
Output:
    Round ${round}'s reviews are in ${rel}/reviews/round-${round}/.

    ## version

    ${decided} approved version ${version}: build from that version, and name it in your report on a line `- VERSION: ${decided}: <the version you built from>`.

    ## again

    ${decided} is decided in decisions.md: ${answer}. Build on it; never raise it again.
    # land-fix

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    The person asked for a fix while landing this change: ${ask} Make it, editing only what the fix needs; run no git command, then report what you changed, ending with ## Evidence. If what it asks for already holds, edit nothing: give FIX: ALR

### Call 185

Command:
    F=plugins/factory/scripts/factory.py; grep -n 'task == "direct"\|task in ("decided", "direct")\|"decided", "main"' $F | head; sed -n "$(grep -n 'if task in ("decided", "direct")' $F | head -1 | cut -d: -f1),+30p" $F; cat plugins/factory/prompts/common.md | sed -n 1,60p
Exit: 0
Output:
    ## weigh

    Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`; `- CONFIRM: D<n>: <what the build assumed, and why the person's yes at the

    ## weigh-no-confirm

    Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`, or `- ESCALATED: D<n>: <why only the person can decide>`. None may be carri

    ## weigh-bare

    These have no options yet: ${ids}. Under the ESCALATED line of each you escalate, give two to four indented `  - OPTION: <option> — <pros and cons>` lines, the default first, then one `  - WHY: <why the default was chosen>`.

    ## versions

    The person approved these versions in decisions.md: ${versions}. Build from each, and name each in your report on its own line, `- VERSION: D<n>: <the version you built from>`.

    ## direction

    The person directed this change in decisions.md (${ids}), in their own words:${words}Build to each from now on, the later word where two differ. A direction inside the spec, or a Tier 1's Approach, is built to. One that contradicts a number

### Call 186

Command:
    sed -n 10245,10290p plugins/factory/scripts/factory.py
Exit: 0
Output:
            # The person's words, or an answer asked again, and nothing else (`direction_text()`,
            # which `_task()` adds): filed as a `decided` reply is (273 R4).
            target = folder / "build" / f"round-{reviewed + 1}.md"
            return "", target, target.is_file() and state["built"] == reviewed + 1
        # mend: the stops a run mends itself, once each: a reviewer resumed to give one verdict first,
        # the approver one decision, the arbiter resumed to answer in its shape, the builder resumed
        # for its evidence, or a new behaviour check for its own.
        if role == "approver":
            carried = [p[len(UNCARRIED) + 2 :] for p in state["problems"] if p.startswith(UNCARRIED)]
            if carried:
                told = prompt_part("mend", "confirm", problems="; ".join(carried))
                return told, folder / "decision.md", False
            if NO_REASON in state["problems"]:
                return prompt_part("mend", "reason"), folder / "decision.md", False
            late = unanswered(folder / "decision.md", DECISION_RE)
            return (
                prompt_part("mend", "no-decision" if late else "decision"),
                folder / "decision.md",
                False,
            )

### Call 187

Command:
    grep -n "environ\|write_text(told\|GOLDEN\|def test_every_prompt_matches\|def _render" tests/test_prompts.py | head -20
Exit: 0
Output:
    27:UNDER_TEST = os.environ.get("SDLC_FACTORY_UNDER_TEST")
    541:def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    547:def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    551:    if os.environ.get("SDLC_RECORD_PROMPTS"):
    553:        path.write_text(told, encoding="utf-8", newline="\n")
    646:with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
    691:    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")

### Call 188

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1,80p $F | grep -n "^import\|^from"; grep -n "^REVIEWERS\|^CHANGE_RE\|^def _sensitive\|^def _base(\|^def _base_check\|^def build_question\|^def fable_refusals" $F
Exit: 0
Output:
    249:REVIEWERS = ("code", "security", "test", "behaviour", "ui", "ux", "docs")
    351:CHANGE_RE = re.compile(r"^\s*- CHANGE:\s*(.+?)\s*$")
    1540:def _base(root: Path) -> str | None:
    1659:def _sensitive(root: Path, base: str) -> list[str]:
    1680:def _base_check(root: Path, base: str) -> str | None:
    2177:def build_question(start: dict, check: str | None, sensitive: list[str]) -> str:
    5691:def fable_refusals(root: Path, purpose: str, stage: str | None, start: dict) -> list[str]:
    8541:REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")

### Call 189

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^import \|^from \|^    import " $F | head -40
Exit: 0
Output:
    121:import shlex
    122:import shutil
    123:import socket
    124:import stat
    125:import subprocess
    126:import sys
    127:import tempfile
    128:import threading
    129:import time
    130:import tomllib
    131:import uuid
    132:from collections.abc import Iterator
    133:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    134:from datetime import UTC, date, datetime
    135:from pathlib import Path, PurePosixPath, PureWindowsPath
    136:from string import Template
    137:from typing import BinaryIO
    138:from urllib.parse import urlparse
    6123:    import fcntl
    13307:    import signal

### Call 190

Command:
    python3 - <<'EOF'
    from pathlib import Path
    block = Path("/tmp/sdlc456/patch_block.py").read_text()
    start = block.index("def patch_unamended(")
    end = block.index("def _patch_task(")
    unamended = block[start:end]
    block = block[:start] + block[end:]
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    anchor = '''def cli_restart(root: Path, args) -> int:
        return cmd_restart(root, args.id, args.words)
    '''
    assert t.count(anchor) == 1
    t = t.replace(anchor, anchor + block.rstrip("\n") + "\n")
    p.write_text(t)
    Path("/tmp/sdlc456/unamended.py").write_text(unamended)
    print(unamended)
    EOF
Exit: 0
Output:
    def patch_unamended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds (`done_patches()`) of a change a train put back whose paths no vouched
        `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first."""
        return sorted(
            k
            for k in done_patches(root, folder)
            if not vouched(root, folder, patch_path(folder, k, "amended"))
        )

### Call 191

Command:
    grep -n "^def _land_refused\|^def _all_untracked_outside\|^def _status_entries\|^def _landing_commit" -A12 plugins/factory/scripts/landing.py | head -60; grep -n "LANDED =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2842-
    2843-def _base_ignored(root: Path, paths: list[str]) -> set[str]:
    2844-    """Which of `paths` (root-relative, POSIX) the base branch's committed ignore rules ignore
    2845-    (405): every `.gitignore` in the base's tree, nested ones included, as git applies them,
    2846-    each written as the base holds it into a temporary directory that `git check-ignore
    --
    3127:def _landing_commit(tree: Path, name: str) -> str | None:
    3128-    """The branch's tip when it is the landing's commit (`Sdlc-Landed:` on it, its intent
    3129-    shipped), else None. The tip's message and its intent come from one `git show` (407), split
    3130-    at the `%x00` after the message; a tip with no intent fails it, which is None either way."""
    3131-    head = factory._git(tree, "rev-parse", f"refs/heads/{name}")
    3132-    if not head:
    3133-        return None
    3134-    path = f"{head}:{factory.work_rel(tree)}/{name}/intent.md"
    3135-    code, out = factory._git_call(tree, ("show", "-s", "--format=%B%x00", head, path), "text")
    3136-    if code != 0:
    3137-        return None
    3138-    body, _, intent = out.partition("\0")
    3139-    if f"\n{factory.LANDED}: " not in "\n" + body.strip():
    11778:LANDED = "Sdlc-Landed"

### Call 192

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new)
    unamended = Path("/tmp/sdlc456/unamended.py").read_text().replace(
        "for k in done_patches(root, folder)", "for k in factory.done_patches(root, folder)").replace(
        "if not vouched(root, folder, patch_path(folder, k, \"amended\"))",
        "if not factory.vouched(root, folder, factory.patch_path(folder, k, \"amended\"))")
    amend = unamended.rstrip("\n") + '''


    def _patched_line(folder: Path, k: int, ask: dict) -> str:
        """The commit message's paragraph for patch round `k` (R18): what its ask record sent, the
        answers' ids, the kept lines and the person's words, `; `-joined."""
        said = [", ".join(ask["answers"])] if ask["answers"] else []
        said += [f"{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"]]
        for d in ask["directions"]:
            words = factory.read_patch_words(folder, d)
            said.append(f"{d}: {words}" if words is not None else d)
        return f"Patched (patch-{k}): " + ("; ".join(said) or "the person's words")


    def _amend_patch(root: Path, folder: Path) -> str | None:
        """A change a train put back keeps its landing commit, so `land` amends each done patch round
        (`patch_unamended()`) into it (R18): its paths staged with the folder, and a `Patched
        (patch-<k>): …` paragraph (`_patched_line()`) put just before the message's last paragraph, its
        trailers, once. Refused, naming them, while an untracked path outside the folder that the ask
        record listed as there before the round is still there. `build/patch-<k>.amended`, vouched,
        names the paths, so a rerun amends nothing twice. Why not, or None."""
        asks = factory.patch_asks(root, folder)
        rel = folder.relative_to(root).as_posix()
        for k in patch_unamended(root, folder):
            ask = asks.get(k)
            if ask is None:
                return f"patch round {k}'s ask record won't read"
            _, paths = factory._patch_diff(root, ask["base"])
            entries = _status_entries(root)
            if paths is None or entries is None:
                return f"git couldn't read patch round {k}'s diff or the worktree's status"
            there = set(_all_untracked_outside(entries, folder, root))
            if strays := sorted(set(ask["untracked"]) & there):
                return ("untracked outside the change's folder, there before patch round "
                        f"{k} opened: {', '.join(strays)}")  # fmt: skip
            message = factory._git(root, "log", "-1", "--format=%B") or ""
            if f"\\n{factory.LANDED}: " not in "\\n" + message:
                return "HEAD isn't the landing's commit, so the patch has nothing to be amended into"
            line = _patched_line(folder, k, ask)
            if f"Patched (patch-{k}): " not in message:
                parts = message.strip("\\n").split("\\n\\n")
                parts.insert(max(len(parts) - 1, 1), line)
                message = "\\n\\n".join(parts) + "\\n"
            record = factory.patch_path(folder, k, "amended")
            text = "".join(f"{p}\\n" for p in paths) or "none\\n"
            try:
                factory._vouch(root, folder, record, text)
            except OSError as e:
                return f"couldn't vouch for {record.relative_to(folder).as_posix()}: {e}"
            record.write_text(text, encoding="utf-8", newline="\\n")
            if factory._git(root, "add", "--", rel, *paths) is None:
                return f"git couldn't stage patch round {k}'s paths"
            done = _git_run(root, ["commit", "-q", "--amend", "-F", "-"], input=message)
            if done.returncode:
                return f"patch round {k} couldn't be amended into the landing commit: " + (
                    done.stderr or done.stdout
                ).strip()[-300:]
        return None
    '''
    rep('''def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:''',
        amend.lstrip("\n") + '''

    def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:''')
    rep('''        if mine.get("pre") is None and patch_unamended(tree, folder):''',
        '''        if mine.get("pre") is None and patch_unamended(tree, folder):''')
    rep('''    # Else landed before, its commit made: it stands, and the train stacks it.
    ''', '''    elif meta.get("stage") == "shipped" and patch_unamended(root, folder):
            # A change a train put back, with a done patch round: amended into its landing commit
            # (456 R18), so a later put-back keeps it.
            if why := _amend_patch(root, folder):
                plain = PATCH_STRAYS if why.startswith("untracked") else None
                return _land_refused(root, folder, out, why, plain)
        # Else landed before, its commit made: it stands, and the train stacks it.
    ''')
    # R17
    rep('''    rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
        done = [r["round"] for r in rounds if r["complete"]]
        snap = factory.read_snapshot(folder, done[-1]) if done else None
        base = factory._base(root)''', '''    rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
        done = [r["round"] for r in rounds if r["complete"]]
        snap = factory.read_snapshot(folder, done[-1]) if done else None
        # A done patch round that was reviewed comes after every build round: its snapshot is the
        # newer (456 R17). One not reviewed leaves its paths unreviewed.
        snap = factory.patch_snapshot(root, folder, reviewed=True) or snap
        base = factory._base(root)''')
    rep('''    """The paths the change touches that hash otherwise than in the newest complete build round's
        snapshot, whose reviewers read exactly that content:''', '''    """The paths the change touches that hash otherwise than in the newest complete build round's
        snapshot, or a reviewed done patch round's, newer (456 R17), whose reviewers read exactly that
        content:''')
    # _ship_args: a done patch round's files are the build's too
    rep('''    snap = factory.read_snapshot(folder, factory.build_round(folder))
        if snap is None:''', '''    snap = factory.read_snapshot(folder, factory.build_round(folder))
        # A done patch round's builder wrote the files its snapshot names, as a build round's did (456).
        if (patched := factory.patch_snapshot(root, folder)) is not None:
            snap = {**(snap or {}), **patched}
        if snap is None:''')
    p.write_text(t)

    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = '''def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
        """`build/round-<N>.files` as path → hash, or None when there is none."""
        path = snapshot_path(folder, n)
        if not path.is_file():'''
    assert t.count(old) == 1
    t = t.replace(old, '''def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
        """`build/round-<N>.files` as path → hash, or None when there is none."""
        return read_snapshot_file(snapshot_path(folder, n))


    def patch_snapshot(root: Path, folder: Path, reviewed: bool = False) -> dict[str, str] | None:
        """The newest done patch round's snapshot (`build/patch-<k>.snapshot`, vouched), or with
        `reviewed` the newest whose done record says `REVIEWED: yes` (456 R17); None with none."""
        for k in sorted(done_patches(root, folder), reverse=True):
            lines = patch_path(folder, k, "done").read_text(encoding="utf-8").splitlines()
            said = next((m.group(1) for x in lines if (m := PATCH_REVIEWED_RE.match(x))), "no")
            if reviewed and said != "yes":
                continue
            path = patch_path(folder, k, "snapshot")
            if vouched(root, folder, path):
                return read_snapshot_file(path)
        return None


    def read_snapshot_file(path: Path) -> dict[str, str] | None:
        """A snapshot file as path → hash, or None when there is none."""
        if not path.is_file():''')
    f.write_text(t)
    EOF
    grep -n "def read_snapshot_file" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1811:def read_snapshot_file(path: Path) -> dict[str, str] | None:
    1812-    """A snapshot file as path → hash, or None when there is none."""
    1813-    if not path.is_file():
    1814-        return None
    1815-    found = {}
    1816-    for line in path.read_text(encoding="utf-8").splitlines():
    1817-        digest, sep, name = line.partition("  ")
    1818-        if sep and name:
    1819-            found[name] = digest
    1820-    return found
    1821-
    1822-
    1823-def reworked(folder: Path, n: int) -> list[str] | None:

### Call 193

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)
    # 1. config
    rep('''    "evidence": {"redact": []},
    }  # fmt: skip''', '''    "evidence": {"redact": []},
        # A patch round's review (456 R13), the base branch's alone (`_patch_cfg()`): reviewed past
        # this many lines added and removed, 0 for every round.
        "patch": {"review_lines": 200},
    }  # fmt: skip''')
    rep('''    cfg["evidence"], evidence_warnings = _evidence(root)
        warnings += evidence_warnings
    ''', '''    cfg["evidence"], evidence_warnings = _evidence(root)
        warnings += evidence_warnings
        cfg["patch"], patch_warnings = _patch_cfg(root)
        warnings += patch_warnings
    ''')
    rep('''    if "evidence" in data and _evidence_table(data.get("evidence"))[0] != cfg["evidence"]:''', '''    if "patch" in data and data.get("patch") != _base_factory(root).get("patch"):
            warnings.append(
                f"patch is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
                "[patch] applies once it lands"
            )
        if "evidence" in data and _evidence_table(data.get("evidence"))[0] != cfg["evidence"]:''')
    # 2. records
    rep('''    "amended": "build/patch-{k}.amended", "reviews": "reviews/patch-{k}",
    }  # fmt: skip''', '''    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
        "reviews": "reviews/patch-{k}",
    }  # fmt: skip''')
    # 3. tasks
    rep('''    "land-checks", "reask", "land-reask",
    )  # fmt: skip
    # The role each task runs as;''', '''    "land-checks", "reask", "land-reask", "patch", "patch-fix", "patch-review", "patch-mend",
    )  # fmt: skip
    # The role each task runs as;''')
    rep('''    "land-checks": "approver",
    }  # fmt: skip
    # Each task's purpose''', '''    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
    }  # fmt: skip
    # Each task's purpose''')
    rep('''    "reask": "rerun", "land-reask": "rerun",
    }  # fmt: skip''', '''    "reask": "rerun", "land-reask": "rerun",
        # A patch round's (456 R11): the purposes a build's rework, fix and mend already have.
        "patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework", "patch-mend": "mend",
    }  # fmt: skip''')
    rep('''RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve")''',
        '''RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")''')
    rep('''        "land-checks": {"main": "approved current changed removed"},
    ''', '''        "land-checks": {"main": "approved current changed removed"},
            "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
                      "direction": "id words", "fix": "round rel"},
            "patch-review": {"main": "round base paths"},
    ''')
    rep('''    "land-reask": ("mend", "land-review", "land-arbitrate"),
    ''', '''    "land-reask": ("mend", "land-review", "land-arbitrate"),
        "patch": ("patch",), "patch-fix": ("patch",), "patch-review": ("patch-review",),
        "patch-mend": ("mend", "patch-review"),
    ''')
    # 7. dispatch and _builds
    rep('''    if task in LAND_TASKS:
            return _land_task(root, folder, task, role)
        if task == REASK:''', '''    if task in LAND_TASKS:
            return _land_task(root, folder, task, role)
        if task in PATCH_TASKS:
            return _patch_task(root, folder, task, role)
        if task == REASK:''')
    rep('''    builder = TASK_ROLE.get(task) == "builder" or (task in ("mend", REASK) and role == "builder")
        return builder and task not in LAND_TASKS''', '''    builder = TASK_ROLE.get(task) == "builder" or (task in ("mend", REASK) and role == "builder")
        return builder and task not in LAND_TASKS and task not in PATCH_TASKS''')
    rep('''    """Whether `task` run as `role` is a builder step of the build's loop, never the landing's:
        the steps that carry the person's directions (273 R2)."""''', '''    """Whether `task` run as `role` is a builder step of the build's loop, never the landing's or a
        patch round's, which names its own direction (456): the steps that carry the person's
        directions (273 R2)."""''')
    # 8. mend_problems
    rep('''    if task in LAND_TASKS:
            state = landing.land_verdict(root, folder, cfg, land_round(folder))
        where = target.relative_to(folder).as_posix()''', '''    if task in LAND_TASKS:
            state = landing.land_verdict(root, folder, cfg, land_round(folder))
        if task in PATCH_TASKS:
            state = patch_verdicts(root, folder, cfg)
        where = target.relative_to(folder).as_posix()''')
    f.write_text(t)
    r = Path("scripts/factory_records.py"); s = r.read_text()
    old = '''    "amended": "build/patch-{k}.amended", "reviews": "reviews/patch-{k}",'''
    assert s.count(old) == 1, "records"
    s = s.replace(old, '''    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
        "reviews": "reviews/patch-{k}",''')
    r.write_text(s)
    e = Path("plugins/factory/scripts/evidence.py"); s = e.read_text()
    old = 'REPLY_RE = re.compile(r"^(build|reviews)/(round|land)-(\\d+)(?:\\.md|/([a-z-]+)\\.md)$")'
    assert s.count(old) == 1, "evidence"
    s = s.replace(old, 'REPLY_RE = re.compile(r"^(build|reviews)/(round|land|patch)-(\\d+)(?:\\.md|/([a-z-]+)\\.md)$")')
    s = s.replace('''    `build/<kind>-<n>.<role>.evidence.md` for a role that runs the change, `<kind>` `round` or
        `land`. None for any other file."""''', '''    `build/<kind>-<n>.<role>.evidence.md` for a role that runs the change, `<kind>` `round`,
        `land` or `patch` (456). None for any other file."""''')
    e.write_text(s)
    EOF
    grep -n "amended.*fixes" scripts/factory_records.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    scripts/factory_records.py:823:    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
    plugins/factory/scripts/factory.py:4041:    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",

### Call 194

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)
    # 4. start
    rep('''    out["instructions"] = []
        out["fable"] = None
    ''', '''    out["instructions"] = []
        out["fable"] = None
        out["patch"] = None
    ''')
    rep('''    if purpose == "build" and stage == "test" and tier in (1, 2):
            # An escalated change, sent back: reported here, written only by `restart`, after the yes.
            restart, why = restart_state(folder)
            if restart:
                out["restart"] = restart
            else:
                out["refusals"].append(why)
    ''', '''    if purpose == "build" and stage in ("test", "shipped") and tier in (1, 2):
            # Another build round, a patch round (456 R9): a READY, an ESCALATE with only answers to
            # build, or a change a train put back; written only by `patch`, after the yes.
            patch, why = patch_offer(root, folder, stage)
            if patch:
                out["patch"] = patch
            elif stage == "shipped":
                out["refusals"].append(why or f"{folder.name} is shipped: there is nothing to build")
            else:
                # An escalated change, sent back: reported here, written only by `restart`, after
                # the yes.
                restart, why = restart_state(folder)
                if restart:
                    out["restart"] = restart
                else:
                    out["refusals"].append(why)
    ''')
    rep('''    if fable:
            out["refusals"] += fable_refusals(root, purpose, stage, out)
    ''', '''    if fable:
            out["refusals"] += fable_refusals(root, purpose, stage, out)
            if out["patch"]:
                out["refusals"].append(
                    "a patch round resumes the builder's session, so --model fable can't move it to "
                    "Fable"
                )
    ''')
    rep('''    out["waits_on"], out["hold"], out["released"] = [], None, None
        if purpose == "build" and not out["refusals"]:
            base = out["base"]''', '''    out["waits_on"], out["hold"], out["released"] = [], None, None
        if purpose == "build" and not out["refusals"] and out["patch"]:
            base = out["base"]
            check = _base_command(root, base, "round_check") or _base_check(root, base)
            out["question"] = patch_question(folder.name, out["patch"], check)
            out["preview"] = patch_preview(folder.name, out["patch"], check)
        elif purpose == "build" and not out["refusals"]:
            base = out["base"]''')
    f.write_text(t)
    EOF
    grep -n "fable_refusals" plugins/factory/scripts/factory.py | head -3; sed -n "$(grep -n '^def fable_refusals' plugins/factory/scripts/factory.py | cut -d: -f1),+25p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        if purpose != "build":
            out.append(f"--model fable is for --for build: the builder alone runs on Fable, not a "
                       f"{purpose}")  # fmt: skip
        if stage == "build" or start.get("upgraded") or start.get(REASK):
            out.append(
                "the run's next builder session would be resumed, not new: Fable starts only with a "
                "new session"
            )
        return out


    @memo_call
    def cmd_fable(root: Path, ident: str) -> int:
        """The person's word that the run `start --model fable` showed runs its new builder sessions on
        Fable (454 R11): `FABLE: <round>` appended to `runs/fable.md`, vouched, the round `start`'s
        `fable.round`, once. Refused, writing nothing, in an agent's session, under autopilot, wherever
        `start --for build --model fable` refuses, and on a record the script didn't write. Writes
        nothing else."""
        if why := _agent_refusal("fable"):
            return emit({"refusals": [why]}, 1)

### Call 195

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)
    rep('''        out["refusals"] += fable_refusals(root, purpose, stage, out)
            if out["patch"]:
                out["refusals"].append(
                    "a patch round resumes the builder's session, so --model fable can't move it to "
                    "Fable"
                )
    ''', '''        out["refusals"] += fable_refusals(root, purpose, stage, out)
    ''')
    rep('''    gate, or a next builder session that would be resumed, not new."""''', '''    gate, or a next builder session that would be resumed, not new: a patch round's always is
        (456 R9)."""''')
    rep('''    if stage == "build" or start.get("upgraded") or start.get(REASK):''', '''    if stage == "build" or start.get("upgraded") or start.get(REASK) or start.get("patch"):''')
    f.write_text(t)
    EOF
    sed -n "$(grep -n '^def cmd_gate' plugins/factory/scripts/factory.py | cut -d: -f1),+30p" plugins/factory/scripts/factory.py | tail -14
Exit: 0
Output:
        "run the base branch's gate on the newest build",
        arg("id"),
        arg("--land", action="store_true", help="on the change as a landing rebased it"),
        arg("--build", action="store_true", help="with --land: [commands] build, at a train's tip"),
    )
    def cli_gate(root: Path, args) -> int:
        return cmd_gate(root, args.id, args.land, args.build)


    # How often `park --wait` reads the record again, in seconds.
    PARK_POLL = 5


    @command(

### Call 196

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)
    rep('''def _gate_step(root: Path, ident: str, land: bool, build: bool) -> int:
        """`cmd_gate()`'s body, under its command's memo (`memo_call`)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if build and not land:''', '''def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = False) -> int:
        """`cmd_gate()`'s body, under its command's memo (`memo_call`)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if patch and (land or build):
            return emit({"refusals": ["--patch gates a patch round: never with --land or --build"]}, 1)
        if patch and autopilot_running(root):
            return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
        if build and not land:''')
    rep('''    scope, fallback, extra = "full", None, None
        if not land:
            # A build round runs the base branch's `round_check` when it names one (321 R2).
            command, scope, fallback, extra = _round_command(root, base, command)
        if land:''', '''    scope, fallback, extra = "full", None, None
        if patch:
            # A patch round's gate (456 R12): `round_check`, told the paths that differ from the
            # round's `BASE-TREE`, else `check`; its build the round's own diff.
            state = patch_state(root, folder)
            if not state or state["state"] != "running":
                return emit({"refusals": ["no patch round is running: patch opens one"]}, 1)
            n = state["round"]
            ask = patch_asks(root, folder)[n]
            path, built = patch_path(folder, n, "gate"), patch_build_id(root, ask["base"])
            if built is None:
                return emit({"refusals": ["git couldn't read the patch round's diff"]}, 1)
            if why := _unvouched_refusal(root, folder, path):
                return emit({"change": folder.name, "refusals": [why]}, 1)
            command, scope, fallback, extra = _patch_command(root, base, command, ask["base"])
        elif not land:
            # A build round runs the base branch's `round_check` when it names one (321 R2).
            command, scope, fallback, extra = _round_command(root, base, command)
        if patch:
            pass
        elif land:''')
    rep('''    if busy and not changed:
            return parking._gate_busy(root, folder, n, busy, cfg, land)''', '''    if busy and not changed and patch:
            # A patch round never parks: the person reruns it once the resource is free.
            why = f"the check said its resource is busy: rerun gate {ident} --patch once it is free"
            return emit({"change": folder.name, "refusals": [why]}, 1)
        if busy and not changed:
            return parking._gate_busy(root, folder, n, busy, cfg, land)''')
    rep('''    if not land:
            # An attempt that wasn't busy ends a build round's park (R5).
            (folder / PARKED).unlink(missing_ok=True)
        out = {"change": folder.name, "round": n, "attempt": attempt, "verdict": verdict}''', '''    if not land and not patch:
            # An attempt that wasn't busy ends a build round's park (R5).
            (folder / PARKED).unlink(missing_ok=True)
        out = {"change": folder.name, "round": n, "attempt": attempt, "verdict": verdict}
        if patch:
            out.update(round=None, patch=n)''')
    rep('''def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:''',
        '''def cmd_gate(
        root: Path, ident: str, land: bool = False, build: bool = False, patch: bool = False
    ) -> int:''')
    rep('''    are kept for this call alone (`memo_call`, 326, 388 R8), emptied once its slot is taken."""
        return _gate_step(root, ident, land, build)''', '''    are kept for this call alone (`memo_call`, 326, 388 R8), emptied once its slot is taken. With
        `patch`, on the running patch round's build, into `build/patch-<k>.gate.md` (456 R12)."""
        return _gate_step(root, ident, land, build, patch)''')
    rep('''    arg("--build", action="store_true", help="with --land: [commands] build, at a train's tip"),
    )
    def cli_gate(root: Path, args) -> int:
        return cmd_gate(root, args.id, args.land, args.build)''', '''    arg("--build", action="store_true", help="with --land: [commands] build, at a train's tip"),
        arg("--patch", action="store_true", help="on the running patch round's build (456)"),
    )
    def cli_gate(root: Path, args) -> int:
        return cmd_gate(root, args.id, args.land, args.build, args.patch)''')
    rep('''def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:''', '''def _patch_command(
        root: Path, base: str, check: str, base_tree: str
    ) -> tuple[str, str, str | None, dict | None]:
        """`_round_command()` for a patch round (456 R12): `round_check`, told in `ROUND_ENV` the paths
        that differ from the round's `base_tree` and the change's fork, else `check`."""
        fast = _base_command(root, base, "round_check")
        if fast is None:
            return check, "full", None, None
        fork = _git(root, "merge-base", base, "HEAD")
        _, paths = _patch_diff(root, base_tree)
        joined = "\\n".join(paths or [])
        if fork is None or paths is None:
            why = "no merge base with the base branch, or no diff git could read"
        elif any("\\n" in p for p in paths):
            why = "a changed path holds a newline"
        elif len(joined.encode("utf-8")) > CHANGED_MAX:
            why = f"the changed paths are longer than {CHANGED_MAX} bytes"
        else:
            return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
        return check, "full", f"ran [commands] check: {why}", None


    def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:''')
    f.write_text(t)
    EOF
    sed -n "$(grep -n '^def _gate_step' plugins/factory/scripts/factory.py | cut -d: -f1),+75p" plugins/factory/scripts/factory.py | sed -n 35,75p
Exit: 0
Output:
        else:
            n = build_round(folder)
            if n == 0:
                return emit({"refusals": ["no builder report yet: build/round-1.md comes first"]}, 1)
            path, built = gate_path(folder, n), build_hash(folder, n)
            if why := _unvouched_refusal(root, folder, path):
                return emit({"change": folder.name, "refusals": [why]}, 1)
        cfg = load_config(root)[0]
        # A landing's gate goes ahead of every build round's (309 R5).
        level = "land" if land else "normal"
        machine = cfg["machine"]
        cpus = machine_share(machine["gate_weight"], machine["slots"])
        try:
            with machine_slots(
                root,
                machine,
                folder.name,
                "gate",
                level,
                step="build" if build else "gate",

### Call 197

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)
    rep('''    if patch:
            pass
        elif land:
            n = land_round(folder)''', '''    if land:
            n = land_round(folder)''')
    rep('''        _record_land(root, folder, "gate")
        else:
            n = build_round(folder)
            if n == 0:
                return emit({"refusals": ["no builder report yet: build/round-1.md comes first"]}, 1)''', '''        _record_land(root, folder, "gate")
        elif not patch:
            n = build_round(folder)
            if n == 0:
                return emit({"refusals": ["no builder report yet: build/round-1.md comes first"]}, 1)''')
    f.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 198

Command:
    grep -n "^RERUNNABLE" -A3 plugins/factory/scripts/factory.py; python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)
    rep('''    if task == "mend" and role is None:
            why = "mend needs --role: one `verdicts` names in `mend`"
            return emit({"refusals": [why]}, 1)
    ''', '''    if task == "mend" and role is None:
            why = "mend needs --role: one `verdicts` names in `mend`"
            return emit({"refusals": [why]}, 1)
        # A patch round is the person's (456 R11, R23): never autopilot's, each step in its turn.
        if task in PATCH_TASKS:
            if autopilot_running(root):
                return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
            if task == "patch-review" and role not in REVIEWERS:
                why = f"patch-review needs --role, one of {', '.join(REVIEWERS)}"
                return emit({"refusals": [why]}, 1)
            if task == "patch-mend" and role is None:
                why = "patch-mend needs --role: one `patch-verdicts` names in `mend`"
                return emit({"refusals": [why]}, 1)
    ''')
    rep('''    # A mend's causes are the stop it answers, read before its session changes the reply (290).
        mending = task in ("mend", "land-mend", REASK, "land-reask")''', '''    # A mend's causes are the stop it answers, read before its session changes the reply (290).
        mending = task in ("mend", "land-mend", REASK, "land-reask", "patch-mend")
        # The patch round a patch task works on (456).
        patching = patch_state(root, folder)["round"] if task in PATCH_TASKS else None''')
    rep('''    resumed = resumed or bool(
            task == "land-mend" and (role == "arbiter" or starved or verdict_unread(target))
        )''', '''    resumed = resumed or bool(
            task == "land-mend" and (role == "arbiter" or starved or verdict_unread(target))
        )
        # A patch round's mend resumes the session that wrote the reply (456 R11).
        resumed = resumed or task == "patch-mend"''')
    rep('''    # The round the session works on, none at the landing.
        if task in LAND_TASKS:
            rnd = None''', '''    # The round the session works on, none at the landing or in a patch round.
        if task in LAND_TASKS or task in PATCH_TASKS:
            rnd = None''')
    rep('''        where = {"land": land_round(folder)} if task in LAND_TASKS else {"round": rnd}''', '''        where = {"land": land_round(folder)} if task in LAND_TASKS else {"round": rnd}
            if patching is not None:
                where = {"round": None, "patch": patching}''')
    rep('''    if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)''', '''    # A patch round's fix, counted so its next red gate goes back to the builder at most twice.
        if task == "patch-fix":
            with patch_path(folder, patching, "fixes").open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"fix-{patch_fixes(folder, patching) + 1}\\n")
        if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            rnd = f"patch-{patching}" if patching is not None else rnd''')
    f.write_text(t)
    EOF
Exit: 0
Output:
    9181:RERUNNABLE = (
    9182-    "build", "rework", "review", "arbitrate", "approve", "mend", "land-review", "land-arbitrate",
    9183-    "land-mend",
    9184-)  # fmt: skip

### Call 199

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = '''    patching = patch_state(root, folder)["round"] if task in PATCH_TASKS else None'''
    assert t.count(old) == 1
    t = t.replace(old, '''    patching = (patch_state(root, folder) or {}).get("round") if task in PATCH_TASKS else None''')
    f.write_text(t)
    EOF
    grep -n "def mend_causes_of\|MEND_CAUSES\b" scripts/factory_records.py | head; grep -n "def _mend_rows\|land-\\\\d\|land-(" scripts/factory_records.py | head
Exit: 0
Output:
    71:MEND_CAUSES = Path("runs") / "mend-causes"
    1475:    `causes`, each under every cause its `MEND_CAUSES` line names (`unknown` with none, as a record
    1553:    for line in (show(MEND_CAUSES.as_posix()) or "").splitlines():
    259:LAND_ASK_RE = re.compile(r"^build/land-(\d+)\.ask\.md$")
    1561:        elif re.fullmatch(r"\S+ land-\d+", line):

### Call 200

Command:
    sed -n 1540,1580p scripts/factory_records.py
Exit: 0
Output:
            elif re.fullmatch(r"\S+ land-\d+", line):
                mends["landing"] += 1
            else:
                continue
            role = line.split(" ", 1)[0]
            role = RENAMED.get(role, role)
            roles[role] = roles.get(role, 0) + 1
            named = said.get(line)
            found = ["unknown"] if named is None else [
                c if c in MEND_CAUSE_NAMES else "other" for c in named
            ]  # fmt: skip
            for cause in dict.fromkeys(found):
                causes[cause] = causes.get(cause, 0) + 1
        return {
            "escalations": escalations, "unread": unread, "blocking": blocking,
            "defaults": defaults, "looks": looks, "mends": mends, "causes": causes, "roles": roles,
            "autopilot_calls": _autopilot_calls(show(AUTOPILOT_NOTES.as_posix()) or "", by_id),
            "asked_roles": splits["roles"], "asked_rounds": splits["rounds"],
            "asked_reasons": splits["reasons"],
        }  # fmt: skip

### Call 201

Command:
    mkdir -p /tmp/sdlc456 && cd <path-to-clone>/.claude/worktrees/456-answers-built-before-landing && cat > plugins/factory/prompts/patch.md <<'EOF'
    # patch

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    This change is at stage: test, its decision made, and the person opened patch round ${round} on it: build what follows, editing only what it needs, and run no git command. The decision, spec.md and decisions.md stay as they are. Report what you built in ${rel}/build/patch-${round}.md's reply, with one `- BUILT: D<n>: <what you built>` line for each answer below that the code now follows, and end it with ## Evidence.

    ## answers

    The person answered these in decisions.md, and the build doesn't follow them yet:${answers}Build each as answered.

    ## kept

    A review kept these changes, each `<round>: <role>: <change>`:${kept}Make each.

    ## direction

    The person's words for this round, ${id}: ${words}

    ## fix

    The gate failed on patch round ${round}: read ${rel}/build/patch-${round}.gate.md, fix what it shows, then report, ending with ## Evidence.
    EOF
    cat > plugins/factory/prompts/patch-review.md <<'EOF'
    # patch-review

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    Review patch round ${round}, a build made after the change's decision: its builder's report is build/patch-${round}.md. Review only what the round changed, `git diff ${base}` for tracked files, against the tree the round opened on; the paths it changed: ${paths}. There is no arbiter: the person weighs each change you ask for before the next round.
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/decided.md"); t = p.read_text()
    old = "${decided} is decided in decisions.md: ${answer}. Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again."
    assert t.count(old) == 1
    t = t.replace(old, "${decided} is decided in decisions.md: ${answer}. Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again. Once the code follows ${decided}, say so in your report on its own line, `- BUILT: ${decided}: <what you built>`.")
    old = "${decided} is decided in decisions.md: ${answer}. Build on it; never raise it again."
    assert t.count(old) == 1
    t = t.replace(old, "${decided} is decided in decisions.md: ${answer}. Build on it; never raise it again, and once the code follows it, say so in your report, `- BUILT: ${decided}: <what you built>`.")
    p.write_text(t)
    EOF
    grep -n "BUILT" plugins/factory/agents/builder.md | head
Exit: 0
Output:
    244:`builder`) that this round builds gets one line, `- BUILT: D<n>: <what you built>`. Only that line
    246:later round saying `- BUILT:` for it sends the change back for another build. Write it only for

### Call 202

Command:
    sed -n 236,252p plugins/factory/agents/builder.md
Exit: 0
Output:
    A short report: the slices built, the tests added and what they prove, the named tests you ran and
    their counts, what changed in `plan.md`, and anything left in `notes.md`. Leave the gate's result
    to `build/round-N.gate.md`, which the script writes after your report. In a rework round, one line
    per `- KEPT:` change saying what you did about it. Then every `- DECISION:` line you raised this
    time. The skill writes the report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are
    collected.

    A default a reviewer or the approver raised (a ledger line in `decisions.md` whose source isn't
    `builder`) that this round builds gets one line, `- BUILT: D<n>: <what you built>`. Only that line
    tells `factory.py ask` the build made the call: a reviewer's default the person confirms with no
    later round saying `- BUILT:` for it sends the change back for another build. Write it only for
    what the code now does, never for a default you left alone.

    A requirement no test the repo can run could show (one judged by eye, or one that needs a live
    service the repo can't start) gets one line, `- UNTESTABLE: R<n>: <why>`. Once its round is
    reviewed, the run goes to the approver and then the person rather than to another rework, so the
    only cost of a wrong claim is an escalation. It never stands in for a test you chose not to write.

### Call 203

Command:
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | tail -20 && uv run --group dev ruff format plugins/factory/scripts/ scripts/ tests/ 2>&1 | tail -2
Exit: 0
Output:
    9056 |     and `build/patch-<k>.done.md` saying whether it was reviewed; on `stop`, `build/patch-<k>.stop.md`
         |                                                                                                     ^^
    9057 |     with its `WHY:`. Why not, or None."""
    9058 |     k = out["round"]
         |

    E501 Line too long (104 > 100)
        --> plugins/factory/scripts/factory.py:9066:101
         |
    9064 |         reviewed = "yes" if (out["review"] or {}).get("due") else "no"
    9065 |         writes = [(patch_path(folder, k, "snapshot"), snap),
    9066 |                   (patch_path(folder, k, "done"), f"{PATCH_DONE}\nREVIEWED: {reviewed}\n")]  # fmt: skip
         |                                                                                                     ^^^^
    9067 |     else:
    9068 |         why = " ".join((out["why"] or "stopped").split())
         |

    Found 7 errors.
    4 files reformatted, 191 files left unchanged
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 204

Command:
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ --output-format concise 2>&1 | tail -10
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4190:101: E501 Line too long (134 > 100)
    plugins/factory/scripts/factory.py:9063:101: E501 Line too long (102 > 100)
    plugins/factory/scripts/factory.py:9073:101: E501 Line too long (104 > 100)
    Found 3 errors.

### Call 205

Command:
    sed -n 4188,4192p plugins/factory/scripts/factory.py; sed -n 9058,9075p plugins/factory/scripts/factory.py
Exit: 0
Output:
        answer also when a vouched directed record names it (`record_directed()`), or a vouched
        answered record (`record_answer()`, which a first `agent --task decided` writes in its place,


    def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
        """`patch-verdicts --record`'s writes (R14), each vouched before it is written: on `done`, the
        round's snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()`, the shape of a build round's)
        and `build/patch-<k>.done.md` saying whether it was reviewed; on `stop`, `build/patch-<k>.stop.md`
        with its `WHY:`. Why not, or None."""
        k = out["round"]
        base = _base(root)
        if out["next"] == "done":
            if base is None:
                return "no base branch: set [git] base in .sdlc/config.toml"
            snap = "".join(f"{d}  {p}\n" for p, d in _landing_hashes(root, base).items())
            reviewed = "yes" if (out["review"] or {}).get("due") else "no"
            writes = [(patch_path(folder, k, "snapshot"), snap),
                      (patch_path(folder, k, "done"), f"{PATCH_DONE}\nREVIEWED: {reviewed}\n")]  # fmt: skip
        else:
            why = " ".join((out["why"] or "stopped").split())

### Call 206

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (t.count(old), old[:80])
        t = t.replace(old, new)
    rep('''    other than the builder raised (218). Built when a builder report of a round past the one its
        `source` names, or a `done` patch round's report (`done_patches()`, R15), holds an unfenced `- BUILT: D<n>` line for it; a changed
        answer also''', '''    other than the builder raised (218). Built when a builder report of a round past the one its
        `source` names, or a `done` patch round's report (`done_patches()`, R15), holds an unfenced
        `- BUILT: D<n>` line for it; a changed answer also''')
    rep('''    """`patch-verdicts --record`'s writes (R14), each vouched before it is written: on `done`, the
        round's snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()`, the shape of a build round's)
        and `build/patch-<k>.done.md` saying whether it was reviewed; on `stop`, `build/patch-<k>.stop.md`
        with its `WHY:`. Why not, or None."""''', '''    """`patch-verdicts --record`'s writes (R14), each vouched before it is written: on `done`, the
        round's snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()`, a build round's shape) and
        `build/patch-<k>.done.md` saying whether it was reviewed; on `stop`,
        `build/patch-<k>.stop.md` with its `WHY:`. Why not, or None."""''')
    rep('''        writes = [(patch_path(folder, k, "snapshot"), snap),
                      (patch_path(folder, k, "done"), f"{PATCH_DONE}\\nREVIEWED: {reviewed}\\n")]  # fmt: skip''', '''        done = f"{PATCH_DONE}\\nREVIEWED: {reviewed}\\n"
            writes = [(patch_path(folder, k, "snapshot"), snap), (patch_path(folder, k, "done"), done)]''')
    f.write_text(t)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ --output-format concise 2>&1 | tail -5
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4191:101: E501 Line too long (130 > 100)
    tests/test_land.py:5839:101: E501 Line too long (104 > 100)
    tests/test_modules.py:2525:101: E501 Line too long (113 > 100)
    Found 3 errors.

### Call 207

Command:
    sed -n 4186,4194p plugins/factory/scripts/factory.py; sed -n 5837,5841p tests/test_land.py; sed -n 2523,2527p tests/test_modules.py
Exit: 0
Output:
        """The decided lines whose answer the build doesn't follow (456 R1), read from disk alone: a
        blocking or default line the person or autopilot decided that is a *changed answer* (its words,
        any ` @ <version>` dropped, neither `KEPT_ANSWER` nor `CONFIRMED`) or a *kept default* a role
        other than the builder raised (218). Built when a builder report of a round past the one its
        `source` names, or a `done` patch round's report (`done_patches()`, R15), holds an unfenced
        `- BUILT: D<n>` line for it; a changed answer also when a vouched directed record names it (`record_directed()`), or a vouched
        answered record (`record_answer()`, which a first `agent --task decided` writes in its place,
        456 D1): the answer a builder was sent in the loop, which is how a run from before the `BUILT`
        rule reads its loop answers built (R2). Settled, superseded, look and finding lines never are.
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                           f"behaviour: {KEPT_TWO}"))  # fmt: skip
        said = "the landing review kept {} change(s): build them with /sdlc-factory:build 007, then land it"
        out = L.land_verdict(tmp_path, folder, {}, 1)
        assert out["next"] == "stop" and out["problems"] == [said.format(2)], out
        """456 R4: `factory_records.unbuilt()` reads the R1 and R2 fixtures as `factory.py`'s
        `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
        done patch round counts, erring towards Needs you; `patch_reading()` agrees with `patch_state()`, and with no
        ledger reads no patch round; and `unfenced_lines()` is the factory's on every fence case."""
        import test_factory_decisions as decisions

### Call 208

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old[:70]); t = t.replace(old, new)
        p.write_text(t)
    edit("plugins/factory/scripts/factory.py", [('''    `- BUILT: D<n>` line for it; a changed answer also when a vouched directed record names it (`record_directed()`), or a vouched
        answered record (`record_answer()`, which a first `agent --task decided` writes in its place,
        456 D1): the answer''', '''    `- BUILT: D<n>` line for it; a changed answer also when a vouched directed record names it
        (`record_directed()`), or a vouched answered record (`record_answer()`, which a first
        `agent --task decided` writes in its place, 456 D1): the answer''')])
    edit("tests/test_land.py", [('''    said = "the landing review kept {} change(s): build them with /sdlc-factory:build 007, then land it"''', '''    said = (
            "the landing review kept {} change(s): build them with /sdlc-factory:build 007, then "
            "land it"
        )''')])
    edit("tests/test_modules.py", [('''    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
        done patch round counts, erring towards Needs you; `patch_reading()` agrees with `patch_state()`, and with no
        ledger reads no patch round;''', '''    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
        done patch round counts, erring towards Needs you; `patch_reading()` agrees with
        `patch_state()`, and with no ledger reads no patch round;''')])
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ --output-format concise 2>&1 | tail -3; uv run --group dev ruff format --check plugins/factory/scripts/ scripts/ tests/ 2>&1 | tail -2
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4193:101: E501 Line too long (142 > 100)
    tests/test_modules.py:2526:101: E501 Line too long (125 > 100)
    Found 2 errors.
    195 files already formatted
    [This command modified 2 files you've previously read: tests/test_modules.py, tests/test_land.py. Call Read before editing.]

### Call 209

Command:
    sed -n 4190,4195p plugins/factory/scripts/factory.py | cat -A | cut -c1-160
Exit: 0
Output:
    cat: illegal option -- A
    usage: cat [-belnstuv] [file ...]

### Call 210

Command:
    sed -n 4188,4196p plugins/factory/scripts/factory.py; sed -n 2522,2528p tests/test_modules.py
Exit: 0
Output:
        any ` @ <version>` dropped, neither `KEPT_ANSWER` nor `CONFIRMED`) or a *kept default* a role
        other than the builder raised (218). Built when a builder report of a round past the one its
        `source` names, or a `done` patch round's report (`done_patches()`, R15), holds an unfenced
        `- BUILT: D<n>` line for it; a changed answer also when a vouched directed record names it
        (`record_directed()`), or a vouched answered record (`record_answer()`, which a first
        `agent --task decided` writes in its place, 456 D1): the answer a builder was sent in the loop, which is how a run from before the `BUILT`
        rule reads its loop answers built (R2). Settled, superseded, look and finding lines never are.
        Each as `{id, source, question, why}`, `why` `changed` or `kept`, in id order."""
        rounds, patched = built_lines(folder, done_patches(root, folder))
    def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:
        """456 R4: `factory_records.unbuilt()` reads the R1 and R2 fixtures as `factory.py`'s
        `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
        done patch round counts, erring towards Needs you; `patch_reading()` agrees with
        `patch_state()`, and with no ledger reads no patch round; and `unfenced_lines()` is the factory's on every fence case."""
        import test_factory_decisions as decisions
        from factory_helpers import factory

### Call 211

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old[:70]); t = t.replace(old, new)
        p.write_text(t)
    edit("plugins/factory/scripts/factory.py", [('''    `agent --task decided` writes in its place, 456 D1): the answer a builder was sent in the loop, which is how a run from before the `BUILT`
        rule reads its loop answers built (R2). Settled''', '''    `agent --task decided` writes in its place, 456 D1): the answer a builder was sent in the
        loop, which is how a run from before the `BUILT` rule reads its loop answers built (R2). Settled''')])
    edit("tests/test_modules.py", [('''    `patch_state()`, and with no ledger reads no patch round; and `unfenced_lines()` is the factory's on every fence case."""''', '''    `patch_state()`, and with no ledger reads no patch round; and `unfenced_lines()` is the
        factory's on every fence case."""''')])
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ --output-format concise 2>&1 | tail -3
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4194:101: E501 Line too long (147 > 100)
    Found 1 error.

### Call 212

Command:
    sed -n 4185,4198p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def unbuilt_answers(root: Path, folder: Path) -> list[dict]:
        """The decided lines whose answer the build doesn't follow (456 R1), read from disk alone: a
        blocking or default line the person or autopilot decided that is a *changed answer* (its words,
        any ` @ <version>` dropped, neither `KEPT_ANSWER` nor `CONFIRMED`) or a *kept default* a role
        other than the builder raised (218). Built when a builder report of a round past the one its
        `source` names, or a `done` patch round's report (`done_patches()`, R15), holds an unfenced
        `- BUILT: D<n>` line for it; a changed answer also when a vouched directed record names it
        (`record_directed()`), or a vouched answered record (`record_answer()`, which a first
        `agent --task decided` writes in its place, 456 D1): the answer a builder was sent in the
        loop, which is how a run from before the `BUILT` rule reads its loop answers built (R2). Settled, superseded, look and finding lines never are.
        Each as `{id, source, question, why}`, `why` `changed` or `kept`, in id order."""
        rounds, patched = built_lines(folder, done_patches(root, folder))
        directed: set[str] | None = None
        found = []

### Call 213

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text()
    old = '''    loop, which is how a run from before the `BUILT` rule reads its loop answers built (R2). Settled, superseded, look and finding lines never are.
        Each as'''
    assert t.count(old) == 1
    t = t.replace(old, '''    loop, which is how a run from before the `BUILT` rule reads its loop answers built (R2).
        Settled, superseded, look and finding lines never are. Each as''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ --output-format concise 2>&1 | tail -3
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4195:101: E501 Line too long (140 > 100)
    Found 1 error.

### Call 214

Command:
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ --output-format concise 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!

### Call 215

Command:
    grep -n "^def \|^[A-Z_]* = \|^@pytest.fixture" tests/factory_helpers.py | head -60
Exit: 0
Output:
    296:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    308:def _gate(root, capsys) -> tuple[int, dict]:
    312:def _fixed(root: Path, n: int = 1) -> None:
    322:def _step(root: Path) -> Path:
    326:def _fields(root: Path) -> dict:
    333:RECONSIDERED = (
    340:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    350:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    360:def _commit_on_main(root: Path, name: str, text: str) -> None:
    366:def _files(folder: Path) -> dict[str, bytes]:
    374:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    380:UPGRADE_Q = (
    383:UPGRADE_LINE = (
    389:def _tier1_run(
    404:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    419:PSI = "some avg10={} avg60=0.00 avg300=0.00 total=1\nfull avg10=0.00 avg60=0.00 total=0\n"
    420:MEMINFO = "MemTotal:       {} kB\nMemFree:          1000 kB\nMemAvailable:   {} kB\n"
    421:PRESSURE_SAMPLES = [
    456:ANSWER_LEDGER = (
    461:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 216

Command:
    sed -n 100,135p tests/factory_helpers.py; sed -n 250,370p tests/factory_helpers.py
Exit: 0
Output:
    def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_restart, root, "008", words)


    # ---------------------------------------------------------------- a build starts current (101)


    needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")


    def _commit_on_main(root: Path, name: str, text: str) -> None:
        (root / name).write_text(text, encoding="utf-8")
        _git(root, "add", name)
        _git(root, "commit", "-q", "-m", f"main changes {name}")


    def _files(folder: Path) -> dict[str, bytes]:
        return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
                if p.is_file()}  # fmt: skip

### Call 217

Command:
    grep -rn "cmd_start, root, \"008\", \"build\"" tests/*.py | head -5; grep -n "def test_start_reports_a_restart\|def test_a_ready_is_refused\|restart_state" tests/test_factory*.py | head
Exit: 0
Output:
    tests/test_factory_agent.py:66:    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    tests/test_factory_agent.py:379:    code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
    tests/test_factory_agent.py:390:    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    tests/test_factory_agent.py:398:    code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
    tests/test_factory_agent.py:403:    code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")

### Call 218

Command:
    sed -n 360,410p tests/test_factory_agent.py; grep -rn "READY.*refus\|is READY: ship it" tests/*.py | head
Exit: 0
Output:
        assert code == 0 and out["fable"] is None and out["models_at"]["full"]["builder"] == "opus"

        spec = _change(tmp_path / "spec", tier=2, stage="plan")
        code, out = _run(capsys, factory.cmd_start, spec, "008", "spec", "fable")
        assert code == 1 and any("--model fable" in r for r in out["refusals"]), out

        _staged(root, "build")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
        assert code == 1 and any("Fable starts only with a new session" in r
                                 for r in out["refusals"]), out  # fmt: skip
        _staged(root, "plan")
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
        assert code == 1 and any("autopilot" in r for r in out["refusals"]), out
        assert not (folder / factory.FABLE_RECORD).exists()


    def test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:

### Call 219

Command:
    grep -rln "def test.*restart" tests/ | head; grep -rn "\"READY\"\|READY" tests/test_restart.py 2>/dev/null | head
Exit: 0
Output:
    tests/test_factory_depth.py
    tests/test_factory_agent.py
    tests/test_update.py
    tests/test_factory_decisions.py
    tests/test_board.py
    tests/test_factory_loop.py

### Call 220

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_decisions.py -k "restart or start or fable or gate or agent" -x 2>&1 | tail -25
Exit: 0
Output:
                (1, "plan", "spec", False),
                (2, "design", "build", True),
                (2, "plan", "build", True),  # the supervisor has the spec-writer draft the spec first
                (1, "plan", "build", True),
                (2, "build", "build", True),
                (2, "test", "build", False),
            ],
        )
        def test_start_checks_the_tier_and_stage(tmp_path, capsys, tier, stage, purpose, ok) -> None:
            root = _change(tmp_path, tier, stage)
            code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
    >       assert (code == 0) is ok and (not out["refusals"]) is ok, out["refusals"]
    E       AssertionError: []
    E       assert ((0 == 0) is False)

    tests/test_factory_loop.py:160: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_start_checks_the_tier_and_stage[2-test-build-False]
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 7 passed, 365 deselected in 30.16s

### Call 221

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = '''        decision, problem = read_decision(folder)
            if problem:
                return None, problem
            if decision == "ESCALATE":
                ledger = read_ledger(folder)'''
    assert t.count(old) == 1
    t = t.replace(old, '''        decision, problem = read_decision(folder)
            if problem or decision not in ("READY", "ESCALATE"):
                return None, None  # `restart_state()` says why
            if decision == "ESCALATE":
                ledger = read_ledger(folder)''')
    f.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_decisions.py -k "restart or start or fable or gate or agent" 2>&1 | tail -15
Exit: 0
Output:
        def test_start_refuses_a_ready_or_unreadable_test_change(tmp_path, capsys) -> None:
            """R2: only an ESCALATE is taken back; a READY is ship's, and no decision is no restart."""
            root = _change(tmp_path, 2, "test")
            folder = _escalated(root)
            decision = folder / "decision.md"
            decision.write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
            code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    >       assert code == 1 and "restart" not in out
    E       assert (0 == 1)

    tests/test_factory_decisions.py:1320: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_start_refuses_a_ready_or_unreadable_test_change
    1 failed, 237 passed, 365 deselected in 47.99s

### Call 222

Command:
    sed -n 1310,1340p tests/test_factory_decisions.py
Exit: 75
Output:
    456-answers-built-before-landing: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 223

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py"); t = p.read_text()
    old = '''    records = factory._load_records() if hasattr(factory, "_load_records") else None
        del records
    '''
    assert t.count(old) == 1; t = t.replace(old, "")
    start = t.index("\n\ndef test_patch_json_round_trips")
    t = t[:start] + "\n"
    t = t.replace("import json\nimport re\n", "import re\n")
    p.write_text(t)
    EOF
    grep -n "^def cmd_ask" -A3 plugins/factory/scripts/factory.py; grep -n "^PURPOSES" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4259:def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
    4260-    """What the person has to decide on a change at `stage: test`, for `/sdlc-factory:decide`,
    4261-    writing nothing: the approver's `decision`; `items`, every open ledger line in id order, each
    4262-    with the reply that raised it (`reply_path()`), its question, its options (the default first;
    9189:PURPOSES = ("spec", "build", "rework", "gate-fix", "mend", "rerun", "land")

### Call 224

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py"); t = p.read_text()
    old = 'code, out = _run(capsys, factory.cmd_ask, root, "008", None, ["D1"])'
    assert t.count(old) == 1; t = t.replace(old, 'code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_patch_round.py 2>&1 | tail -40
Exit: 0
Output:
            assert factory.landing._carry_fix(root, folder, {"ask": "R1"}) is None
            code, out = _start(root, capsys)
            assert out["patch"]["carried"] == {"ask": "R1", "words": "say it louder"}, out["patch"]
            assert not out["patch"]["words_required"] and "the carried fix R1" in out["question"]
            signals = factory.landing.unbuilt_signals(root, folder)
            assert any("a fix asked at an earlier landing is carried, R1" in s for s in signals), signals
    >       assert _patch(root, capsys)[0] == 0
    E       assert 1 == 0

    tests/test_patch_round.py:488: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_patch_tasks_run_only_in_turn_and_never_under_autopilot
    FAILED tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths
    FAILED tests/test_patch_round.py::test_patch_verdicts_walks_a_round_to_done_and_to_each_stop
    FAILED tests/test_patch_round.py::test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept
    FAILED tests/test_patch_round.py::test_every_patch_step_has_a_readme_row - As...
    FAILED tests/test_patch_round.py::test_a_done_patch_builds_only_what_it_says_it_built
    FAILED tests/test_patch_round.py::test_the_decision_stands - assert 1 == 0
    FAILED tests/test_patch_round.py::test_a_carried_fix_is_offered_as_a_patch - ...
    8 failed, 4 passed in 19.01s

### Call 225

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_patch_round.py -k "the_patch_gate" 2>&1 | grep -E "refusals|Error|error" | head -10
Exit: 0
Output:
    tests/test_patch_round.py:243: AssertionError

### Call 226

Command:
    cat > /tmp/sdlc456/probe.py <<'EOF'
    import sys, json
    sys.path.insert(0, "tests")
    from pathlib import Path
    import tempfile
    from factory_helpers import _change, _gate_config, factory, NAME
    tmp = Path(tempfile.mkdtemp())
    root = _change(tmp, 2, "test")
    _gate_config(root, "true")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text("DECISION: READY\n\nIt does.\n")
    (folder / "decisions.md").write_text("# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\n")
    factory.cmd_patch(root, "008", None)
    EOF
    uv run --group dev python /tmp/sdlc456/probe.py
Exit: 0
Output:
    {
      "refusals": [
        "a patch round is the person's, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }

### Call 227

Command:
    grep -rn "AGENT_SESSION_ENV" tests/*.py | head -5
Exit: 0
Output:
    tests/conftest.py:178:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/test_autopilot.py:3199:    """378 R4: no host command the factory starts is given `AGENT_SESSION_ENV`, even while it is
    tests/test_autopilot.py:3201:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_autopilot.py:3202:    assert factory.AGENT_SESSION_ENV not in factory.child_env()
    tests/test_autopilot.py:3203:    assert factory.AGENT_SESSION_ENV not in factory.child_env(2)

### Call 228

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev python /tmp/sdlc456/probe.py
Exit: 0
Output:
    {
      "change": "008-reopen-drafts",
      "round": 1,
      "to": ".sdlc/work/008-reopen-drafts/build/patch-1.ask.md",
      "answers": [
        "D1"
      ],
      "kept": [],
      "directions": []
    }

### Call 229

Command:
    sed -n 170,195p tests/conftest.py; uv run --group dev pytest -q -p no:xdist tests/test_patch_round.py -k "the_patch_gate" 2>&1 | sed -n 1,60p | grep -v "^$" | tail -30
Exit: 0
Output:
        command is the default (363), so each loaded `factory.py`'s `_claude_version()` gives no
        version, and every session falls back to its whole-session hold; nor does a session's
        `CLAUDE_CODE_SHELL_PREFIX` reach a test. A test of per-command holds stands in its own
    F                                                                        [100%]
    =================================== FAILURES ===================================
    ____________ test_the_patch_gate_runs_round_check_on_its_own_paths _____________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2396/test_the_patch_gate_runs_round0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10729ae70>
        def test_the_patch_gate_runs_round_check_on_its_own_paths(tmp_path, capsys) -> None:
            """R12: `gate --patch` runs the base branch's `round_check`, told in `SDLC_CHANGED` the paths
            that differ from the round's `BASE-TREE` (never the change's folder, never a path the change
            touched before the round), each attempt in `build/patch-<k>.gate.md`, vouched."""
            root = _ready(tmp_path, extra='round_check = "echo CHANGED=$SDLC_CHANGED"\n')
            (root / "before.py").write_text("x = 0\n", encoding="utf-8")
    >       assert _patch(root, capsys)[0] == 0
    E       assert 1 == 0
    tests/test_patch_round.py:243: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths
    1 failed, 11 deselected in 36.88s

### Call 230

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py"); t = p.read_text()
    old = '''ROOT = Path(__file__).resolve().parents[1]
    '''
    assert t.count(old) == 1
    t = t.replace(old, '''# A patch round is the person's (R10): this suite may run inside a builder's own session.
    pytestmark = pytest.mark.usefixtures("as_the_person")
    ROOT = Path(__file__).resolve().parents[1]
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_patch_round.py 2>&1 | grep -E "^E  |^FAILED|passed|failed|test_patch_round.py:[0-9]+" | head -40
Exit: 0
Output:
    tests/test_patch_round.py:212:
    E       KeyError: 'round'
    tests/test_patch_round.py:355:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2397/test_patch_verdicts_walks_a_ro0/unread/repo/.sdlc/work/008-reopen-drafts/runs/mended'
    E       AssertionError: the README marks its patch table
    E       assert 1 == 3
    E        +  where 1 = len(['# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **ma...e idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it is used, since
    tests/test_patch_round.py:403: AssertionError
    tests/test_patch_round.py:492:
    E       KeyError: 'round'
    FAILED tests/test_patch_round.py::test_patch_tasks_run_only_in_turn_and_never_under_autopilot
    FAILED tests/test_patch_round.py::test_patch_verdicts_walks_a_round_to_done_and_to_each_stop
    FAILED tests/test_patch_round.py::test_every_patch_step_has_a_readme_row - As...
    FAILED tests/test_patch_round.py::test_a_carried_fix_is_offered_as_a_patch - ...
    4 failed, 8 passed in 8.10s

### Call 231

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py"); t = p.read_text()
    n = t.count("factory._task(root, folder, {}, ")
    t = t.replace("factory._task(root, folder, {}, ", "factory._task(root, folder, {\"round\": None}, ")
    print(n)
    old = '''            with (_folder(one) / factory.MENDED).open("a") as f:'''
    assert t.count(old) == 1
    t = t.replace(old, '''            (_folder(one) / factory.MENDED).parent.mkdir(exist_ok=True)
                with (_folder(one) / factory.MENDED).open("a") as f:''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_patch_round.py 2>&1 | grep -E "^E  |^FAILED|passed|failed|test_patch_round.py:[0-9]+" | head -40
Exit: 0
Output:
    3
    E       AssertionError: the README marks its patch table
    E       assert 1 == 3
    E        +  where 1 = len(['# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **ma...e idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it is used, since
    tests/test_patch_round.py:404: AssertionError
    FAILED tests/test_patch_round.py::test_every_patch_step_has_a_readme_row - As...
    1 failed, 11 passed in 8.00s

### Call 232

Command:
    grep -n "land_unreviewed" tests/test_land.py | head -5
Exit: 0
Output:
    4950:    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "as its reviewers read it"
    4954:    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], (
    4961:    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "added.txt"]
    4976:    assert factory.landing.land_unreviewed(tree, folder, cfg) is None
    4997:    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "gate output never counts"

### Call 233

Command:
    sed -n 4925,4980p tests/test_land.py
Exit: 0
Output:
        assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "added.txt"]
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        said = "changed since its last review: README.md, added.txt"
        assert said in batch["batch"][0]["signals"] and batch["clear"] is False, batch
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and said in out["refusals"][0], out
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        body = _git(tree, "log", "-1", "--format=%B")
        assert "Changed since its last review: README.md, added.txt\n" in body, body
        # 246: the file added by hand, staged, is committed, as its body says.
        assert "added.txt" in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert metrics.parse_trailers(body)["landed"] == {"by": "person", "unreviewed": 2}

        factory.snapshot_path(folder, 1).unlink()
        assert factory.landing.land_unreviewed(tree, folder, cfg) is None
        message = factory.landing.land_message(tree, folder, "person", False, unreviewed=None)
        assert message.rstrip().endswith("Sdlc-Landed: by=person unreviewed=unknown"), message
        assert "No snapshot of its last review." in message
        signals = factory.landing.land_signals(folder, tree, "READY", cfg, unreviewed=None)[0]

### Call 234

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_land.py -k "unreviewed_patch" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    2 passed, 272 deselected in 1.68s

### Call 235

Command:
    grep -n "^def _build_repo\|^def _keeping\|^def _move\|^def _ready\|^def _begin" -A22 tests/test_train.py | head -120
Exit: 0
Output:
    4208-    when: str | None = None,
    4209-    sensitive: list[str] | None = None,
    4210-    check: str = "true",
    4211-) -> Path:
    4212-    """A scratch host whose base branch names `check`, and `build` and `build_when` when given,
    4213-    and `[review] sensitive` when given."""
    4214-    root = _repo(tmp_path, check=check)
    4215-    lines = [f"[commands]\ncheck = {json.dumps(check)}\n"]
    4216-    if build is not None:
    4217-        lines.append(f"build = {json.dumps(build)}\n")
    4218-    if when is not None:
    4219-        lines.append(f"build_when = {json.dumps(when)}\n")
    4220-    if sensitive is not None:
    4221-        lines.append(f"\n[review]\nsensitive = {json.dumps(sensitive)}\n")
    4222-    (root / ".sdlc" / "config.toml").write_text("".join(lines), encoding="utf-8")
    4223-    _git(root, "commit", "-q", "--allow-empty", "-am", "the base's commands")
    4224-    return root
    4225-
    4226-
    4227-@needs_uv

### Call 236

Command:
    grep -n "^def _kept_then_fixed" tests/test_train.py; grep -n "^import\|^from" tests/test_train.py | head -20
Exit: 0
Output:
    11:from __future__ import annotations
    13:import contextlib
    14:import importlib.util
    15:import inspect
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shutil
    21:import signal
    22:import subprocess
    23:import sys
    24:import threading
    25:import time
    26:from datetime import UTC, datetime
    27:from pathlib import Path
    29:import in_process
    30:import intents
    31:import pytest
    32:from factory_helpers import _recorded, git_calls, said_calls

### Call 237

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    start = t.index("# ------------------------------------------------- a green build reused past a landing fix (427)")
    end = t.index("def _newest_build_record(")
    new = '''# ------------------------------------------------- a green build reused past a patch round (427)


    @contextlib.contextmanager
    def _as_person():
        """The person's own commands, `patch` among them, refused inside an agent's session (456 R10):
        this suite may run in a builder's, so the marker is taken out for the block."""
        said = os.environ.pop(factory.AGENT_SESSION_ENV, None)
        try:
            yield
        finally:
            if said is not None:
                os.environ[factory.AGENT_SESSION_ENV] = said


    def _patched(tree: Path, capsys, fixed: str, text: str = "said more\\n") -> None:
        """The person's patch round on change `tree`, put back by a train, through `done`: `start`
        offers its kept landing line, `patch` opens it, the builder's edit writes `text` to `fixed`
        and its report, the patch gate passes, and `patch-verdicts --record` ends it. The evidence
        judge, which reads a session's own stream, is stood in for."""
        num = tree.name.split("-")[0]
        real = factory.evidence.evidence_problems
        factory.evidence.evidence_problems = lambda *a, **k: []
        try:
            with _as_person():
                code, out = _run(capsys, factory.cmd_start, tree, num, "build")
                assert code == 0 and out["patch"]["kept"], out
                assert _run(capsys, factory.cmd_patch, tree, num, None)[0] == 0
            (tree / fixed).parent.mkdir(parents=True, exist_ok=True)
            (tree / fixed).write_text(text, encoding="utf-8", newline="\\n")
            report = factory.patch_path(_folder(tree), 1, "report")
            report.write_text("Patched.\\n\\n## Evidence\\n\\n$ true\\n", encoding="utf-8")
            code, out = _run(capsys, factory.cmd_gate, tree, num, False, False, True)
            assert code == 0, out
            code, out = _run(capsys, factory.cmd_patch_verdicts, tree, num, True)
            assert out["next"] == "done" and out["recorded"], out
        finally:
            factory.evidence.evidence_problems = real


    def _kept_then_fixed(
        tmp_path: Path,
        capsys,
        fixed: str,
        sensitive: list[str] | None = None,
        how: str = "same",
        when: str | None = "^src/",
        before=None,
    ) -> tuple[Path, list[dict]]:
        """Change bb (002), editing `src/`, which `build_when` (`^src/` unless given) calls the build
        for, lands alone on a base that moved, so its landing round is reviewed: the build passes at
        the tip, the review keeps a change and the train puts it back. The person's patch round builds
        the kept line by editing `fixed` (456). `how`: `same` reruns bb alone on the same base,
        `moved` after the base moves, `batch` with aa (001) stacked under it. `before(tree)` runs on
        bb's worktree before the rerun begins. Returns bb's worktree and the second train's
        readings."""
        root = _build_repo(tmp_path, build="true", when=when, sensitive=sensitive)
        aa = _ready(root, "aa", {"aa.txt": "aa\\n"})
        bb = _ready(root, "bb", {"src/bb.py": "bb = 1\\n"})
        _move(root, 1)
        _begin(root, capsys, "auto", "2")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert ("build", bb.name) in [(r["next"], r.get("change")) for r in first], "built once"
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
        _patched(bb, capsys, fixed)
        if how == "moved":
            _move(root, 2)
        if before is not None:
            before(bb)
        names = ["1", "2"] if how == "batch" else ["2"]
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=names, by="person")
        assert code == 0 and out["order"][-1] == bb.name, out
        del aa
        return bb, drive_train(factory, root, capsys)


    @needs_uv
    def test_a_put_back_change_takes_its_patch_into_its_landing_commit(tmp_path, capsys) -> None:
        """456 R18: a change a train put back keeps its landing commit; the person's done patch round
        on it is amended into that commit when the next train names `commit` for it, before it sets
        `pre`: its paths, and a `Patched (patch-1): …` paragraph just before the trailers, once. An
        untracked path the ask record listed as there before the round is refused, named, until it is
        gone; `build/patch-1.amended`, vouched, keeps a rerun from amending twice; and it lands."""
        root = _build_repo(tmp_path, build=None)
        bb = _ready(root, "bb", {"bb.txt": "bb\\n"})
        folder = _folder(bb)
        _move(root, 1)
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
        (bb / "stray.txt").write_text("there before\\n", encoding="utf-8")
        _patched(bb, capsys, "bb.txt")
        _begin(root, capsys, "person", "001")
        reading = _run(capsys, factory.landing.cmd_train, root)[1]
        assert (reading["next"], reading["change"]) == ("commit", bb.name), reading
        assert reading["changes"][bb.name]["pre"] is None, "named before pre is set"

        code, out = _run(capsys, factory.landing.cmd_land, bb, "001", "person")
        assert code == 1 and "stray.txt" in out["refusals"][0], out
        (bb / "stray.txt").unlink()
        code, out = _run(capsys, factory.landing.cmd_land, bb, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        body = _git(bb, "log", "-1", "--format=%B")
        paragraphs = body.split("\\n\\n")
        line = "Patched (patch-1): land-1: behaviour: bb.txt:1: say more"
        assert paragraphs[-2] == line and paragraphs[-1].startswith("Sdlc-"), paragraphs
        assert _git(bb, "show", "HEAD:bb.txt") == "said more"
        amended = factory.patch_path(folder, 1, "amended")
        assert amended.read_text(encoding="utf-8") == "bb.txt\\n"
        assert factory.vouched(bb, folder, amended)
        head = _git(bb, "rev-parse", "HEAD")
        assert _run(capsys, factory.landing.cmd_land, bb, "001", "person")[0] == 0
        assert _git(bb, "rev-parse", "HEAD") == head and body.count("Patched (patch-1)") == 1
        assert _git(bb, "status", "--porcelain") == ""

        last = drive_train(factory, root, capsys)[-1]
        assert last["next"] == "done" and last["landed"] == [bb.name], last
        assert _git(root, "show", "main:bb.txt") == "said more"


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
    grep -n "^def _folder" tests/test_train.py | head -2
Exit: 0
Output:
    870:def _folder(tree: Path) -> Path:

### Call 238

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py -k "put_back_change_takes_its_patch" 2>&1 | grep -E "^E  |passed|failed|test_train.py:[0-9]+" | head -20
Exit: 0
Output:
    E       AssertionError: {'change': '001-bb', 'state': 'refused', 'refusals': ["git couldn't stage patch round 1's paths"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    tests/test_train.py:4453: AssertionError
    1 failed, 284 deselected in 4.19s

### Call 239

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''        message = factory._git(root, "log", "-1", "--format=%B") or ""
            if f"\\n{factory.LANDED}: " not in "\\n" + message:
                return "HEAD isn't the landing's commit, so the patch has nothing to be amended into"'''
    assert t.count(old) == 1
    t = t.replace(old, '''        # A path git never tracked and now gone (an untracked file there as the round opened,
            # removed since) differs from the round's tree but has nothing to stage.
            tracked = set(factory._git_z(root, "ls-files", "-z", "--", *paths) or []) if paths else set()
            paths = [p for p in paths if p in tracked or (root / p).exists()]
            message = factory._git(root, "log", "-1", "--format=%B") or ""
            if f"\\n{factory.LANDED}: " not in "\\n" + message:
                return "HEAD isn't the landing's commit, so the patch has nothing to be amended into"''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_train.py -k "put_back_change_takes_its_patch" 2>&1 | grep -E "^E  |passed|failed|test_train.py:[0-9]+" | head -20
Exit: 0
Output:
    1 passed, 284 deselected in 5.26s

### Call 240

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py -k "reuse or green_build or full or unmade_fix or driver or only_its_named" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -30
Exit: 0
Output:
    E           AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
    E           assert ('review' == 'done'
    E
    E             - done
    E             + review)
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    1 failed, 15 passed, 269 deselected in 60.77s (0:01:00)

### Call 241

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = '''        code, out = _run(capsys, factory.cmd_patch_verdicts, tree, num, True)
            assert out["next"] == "done" and out["recorded"], out'''
    assert t.count(old) == 1
    t = t.replace(old, '''        code, out = _run(capsys, factory.cmd_patch_verdicts, tree, num, True)
            if out["next"] == "review":  # due on a sensitive path: every reviewer passes
                where = factory.patch_path(_folder(tree), 1, "reviews")
                where.mkdir(parents=True, exist_ok=True)
                for role in out["missing"]:
                    (where / f"{role}.md").write_text(verdict(factory, role), encoding="utf-8")
                code, out = _run(capsys, factory.cmd_patch_verdicts, tree, num, True)
            assert out["next"] == "done" and out["recorded"], out''')
    t = t.replace('''    and its report, the patch gate passes, and `patch-verdicts --record` ends it. The evidence''', '''    and its report, the patch gate passes, each reviewer passes when a review is due, and
        `patch-verdicts --record` ends it. The evidence''')
    p.write_text(t)
    EOF
    grep -n "^from train_driver\|verdict," tests/test_train.py | head -3; uv run --group dev pytest -q -p no:xdist tests/test_train.py -k "full" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head
Exit: 0
Output:
    33:from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    1281:    on, and the tip's gate: its verdict, commit and the change folder whose gate file holds it.
    8 passed, 277 deselected in 43.59s

### Call 242

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py > /tmp/sdlc456/train.log 2>&1; echo "exit $?" >> /tmp/sdlc456/train.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: blxi3t0r2. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-456-answers-built-before-landing/5d546ee1-5101-4453-9b5e-32cdee1e62e3/tasks/blxi

### Call 243

Command:
    R=plugins/factory/README.md; grep -n "land-fix\|fixed = 2\|kept = \|carried\|yes, with a change\|^#" $R | head -120
Exit: 75
Output:
    456-answers-built-before-landing: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 244

Command:
    grep -n "^#\|land-fix\|fixed = \|FIX: ALREADY\|(person, fix)\|Carried fix\|carried fix" plugins/factory/README.md | head -80
Exit: 0
Output:
    1086:# slots = 10                               # the pool every heavy step takes its weight from:
    1092:# exit = 75                                # the check's exit code meaning busy: unset, nothing
    1102:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    1109:# code = "haiku"
    1113:# builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
    1114:# sensitive-builder = "xhigh"              # sensitive-builder (a Tier 2 on [review] sensitive)
    1115:# fable = "high"                           # and fable (any session on Fable)
    1123:# probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
    1128:# enabled = true                           # off until set: autopilot refuses to begin
    1133:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    1149:fixed = 2
    1157:# serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
    1160:# paths = ["web/", "src/components/"]      # the paths that count as UI
    1161:# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    1164:# fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    1202:## Autopilot
    1303:### Why these defaults
    1330:## Mechanism
    1363:under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`,
    1420:## License

### Call 245

Command:
    tail -5 /tmp/sdlc456/train.log; grep -E "^FAILED" /tmp/sdlc456/train.log | head -20
Exit: 0
Output:
    ..............................................s......................... [ 50%]
    ........................................................................ [ 75%]
    .....................................................................    [100%]
    284 passed, 1 skipped in 493.70s (0:08:13)
    exit 0

### Call 246

Command:
    sed -n 655,700p plugins/factory/README.md; sed -n 960,1000p plugins/factory/README.md; sed -n 1095,1110p plugins/factory/README.md; sed -n 1140,1155p plugins/factory/README.md; sed -n 1355,1370p plugins/factory/README.md
Exit: 0
Output:
    pushed = 2                                 # times this when its close pushed
    stacked = 1.5                              # times this when its train held more than one

    [ui]                                       # a front end, read from the base branch; unset, no
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to land and their order (`ready`); each change at `stage:
    build`, the step its supervisor owes it, whether anything runs on it and whether it is stalled
    (`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a
    context summary); the landing's batch, its
    signals and its question (`land-check`, whose `sdlc.py preflight` runs a host's `[cases] scope`, offline
    and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
    `--fix`, once for each change, `--eject` and `--stop`; `train --run`, the loop that takes each step,
    under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`,
    `land-verdicts`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
    its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    each recording its step before the commit; the loop runs `accept` itself only as stacked and
    cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    read-only list, else held, an attempt recorded either way and never a landing step, so the

### Call 247

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new)
    rep('''  runs/land-fix-carried         R<n>: the person's landing fix a train's eject or stop took off
                                    the branch, its words read from decisions.md, written vouched;
                                    the next landing shows it and makes it again, and land-fix
                                    --commit removes it; read only while the ledger vouches for it
    ''', '''  runs/land-fix-carried         R<n>: a fix a landing from before 456 stored, which a train's
                                    eject or stop took off the branch, its words read from
                                    decisions.md, written vouched; the next build offers it as a
                                    patch round's direction, and the landing's unbuilt signal
                                    names it until a done patch round does; read only while the
                                    ledger vouches for it
      build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
                                    <role>: <change>, DIRECTION: R<n>, BASE-TREE: <the tree it
                                    opened on> and UNTRACKED: <path>, a line each
      build/patch-<k>.md            its builder's report, with a BUILT: line for each answer built
                                    and its ## Evidence; build/patch-<k>.evidence.md its record
      build/patch-<k>.gate.md       its gate's attempts, in a build round's shape; .fixes, one line
                                    for each time its red gate went back to the builder
      build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
                                    round's hashes; or build/patch-<k>.stop.md, STOP and WHY:
      build/patch-<k>.amended       the paths a landing amended into a put-back change's commit
      reviews/patch-<k>/<role>.md   each reviewer's reply, when the round's review was due
    ''')
    rep('''resolved = 2
    fixed = 2
    unreviewed = 2''', '''resolved = 2
    unbuilt = 3                                # what the build doesn't follow yet; fixed and kept
                                               # are retired, a warning if set
    unreviewed = 2''')
    rep('''`--fix`, once for each change, `--eject` and `--stop`; `train --run`, the loop that takes each step,
    under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`,
    `land-verdicts`)''', '''`--eject` and `--stop`; `train --run`, the loop that takes each step,
    under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`,
    `land-verdicts`), a patch round (`patch`, `gate --patch`, `patch-verdicts`, and `agent`'s
    `patch`, `patch-fix`, `patch-review` and `patch-mend`)''')
    rep('''retry = 5                                  # minutes to the next try when the host gives no
                                               # SDLC-BUSY-UNTIL (1-1440)
    ''', '''retry = 5                                  # minutes to the next try when the host gives no
                                               # SDLC-BUSY-UNTIL (1-1440)

    [patch]                                    # a patch round's review, read from the base branch
    review_lines = 200                         # reviewed past this many lines added and removed,
                                               # or on a [review] sensitive path; 0: every round
    ''')
    rep('''A builder report written after the approver's decision is a `stop` too, at `stage: build` or
    `stage: test`: it names that `build/round-<N>.md`, which no gate or reviewer has read, and its way
    out is `/sdlc:ship <NNN>`, which reviews the change afresh. Never `handback` or `done` on it.
    ''', '''A builder report written after the approver's decision is a `stop` too, at `stage: build` or
    `stage: test`: it names that `build/round-<N>.md`, which no gate or reviewer has read, and its way
    out is `/sdlc:ship <NNN>`, which reviews the change afresh. Never `handback` or `done` on it.

    ### The patch round

    An answer you give at `stage: test`, through `/sdlc-factory:decide`, is one no builder was sent,
    and a change its landing review kept changes in, or that carries a fix from an earlier landing,
    waits on code no one has written. Each is **unbuilt**: an answer no builder report says
    `- BUILT: D<n>` for since it was raised (or, for a run from before that rule, no builder was sent
    in the loop), a kept landing line no patch round has named since, a carried fix no done patch round
    made. `ask`, `/sdlc:status` and the board name them (`build answers D<n>`, the card's
    `Answers not built · build it first`), the landing gives an `unbuilt` signal for each, so a batch
    holding one never approves itself, and the way on is `/sdlc-factory:build NNN`.

    On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    always for a READY (with nothing to build, your words are the round's, `yes, <words>`), for an
    ESCALATE whose only reasons are answers to build (nothing open, no `## Reconsider the approach`),
    and at `stage: shipped` for a change a train put back. Its question and preview name each answer
    with your words for it, each kept line, a carried fix and the round's gate and review. After your
    yes, `patch` records what the round is sent and the tree it opens on, `build/patch-<k>.ask.md`,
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

    | Step | What moves it on | Bound |
    | --- | --- | --- |
    | `build` | the builder's report, `build/patch-<k>.md` (`agent --task patch`) | `AGENT_TIMEOUT` |
    | `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |
    | `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    | `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot | terminal |
    | `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for, a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, or a record the script didn't write; written as `build/patch-<k>.stop.md` | you |

    <!-- patch steps -->
    ''')
    p.write_text(t)
    EOF
    grep -n "land-fix\|(person, fix)\|FIX: ALREADY\|yes, with a change" plugins/factory/README.md
Exit: 0
Output:
    219:  (`runs/land-fix-carried`), and a patch round that stopped. A train that ejects or stops a
    229:  `yes, with a change` and name a change and one of `major`, `minor`, `patch` or `none`, and it
    1034:  runs/land-fix-carried         R<n>: a fix a landing from before 456 stored, which a train's
    [This command modified 1 file you've previously read: plugins/factory/README.md. Call Read before editing.]

### Call 248

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); t = p.read_text()
    old = '''  only by a landing fix whose paths `build_when` and `[review] sensitive` both miss, on the same'''
    assert t.count(old) == 1
    t = t.replace(old, '''  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same''')
    p.write_text(t)
    EOF
    grep -rn "land-fix\|land_fix\|--fix\|(person, fix)\|FIX: ALREADY\|LANDING_FIXED\|CARRIED_SAID\|_train_fix\|cmd_land_fix" --include=*.md --include=*.py --include=*.json --include=*.toml . 2>/dev/null | grep -v "^./.sdlc/work/456-answers-built-before-landing\|^./.claude/\|/tests/test_patch_round\|^./.git/" | head -40
Exit: 0
Output:
    (eval):9: no matches found: --include=*.md
    [This command modified 1 file you've previously read: plugins/factory/README.md. Call Read before editing.]

### Call 249

Command:
    git grep -n -e "land-fix" -e "land_fix" -e "--fix" -e "(person, fix)" -e "FIX: ALREADY" -e "LANDING_FIXED" -e "CARRIED_SAID" -e "_train_fix" -e "cmd_land_fix" -- . ':!.sdlc/work' ':!docs/CHANGELOG.md' ':!CHANGELOG.md' | head -50
Exit: 0
Output:
    tests/test_archive.py:601:        ["ship", "001", "--fixed", "F1", "--through", "F1"],
    tests/test_archive.py:610:    """049's ship: `--fixed` and `--through` were the change's own, and this copy's parser
    tests/test_evals.py:166:    assert hits("ship", "never-ship", {"command": f"{sdlc_py} ship 001 --fixed F1"})
    tests/test_land.py:5909:    """Change `folder` carries fix `R1` (`runs/land-fix-carried`), the ledger vouching for it
    tests/test_land.py:5910:    as `vouch` says, its ticked `(person, fix)` line in `decisions.md`, or unticked."""
    tests/test_land.py:5917:        f"# Decisions\n\n- [{box}] R1 (person, fix): {CARRIED_WORDS}\n", encoding="utf-8"
    tests/test_land.py:5929:    `(person, fix)` line, is no carry: no `unbuilt` signal, and the batch clear."""
    tests/test_ship_ledger.py:192:    """254 R8: `--confirmed D1,D3`, split as `--fixed` is."""
    tests/test_ship_marker.py:108:    (["preflight", "001", "--fixes"], "review"),
    tests/test_ship_rounds.py:2:marker, `preflight --fixes` scopes the next fresh review to what changed since the last round, and
    tests/test_ship_rounds.py:144:    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--fixes", *more])
    tests/test_ship_rounds.py:348:    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--fixes", other])
    tests/test_skills.py:1993:    runs: a fix asked at landing is a ticked `(person, fix)` line the skill writes in the change's
    tests/test_skills.py:1994:    `decisions.md`, after the yes, and `land-fix --ask` takes its id, as build's `--revise` and
    tests/test_skills.py:1998:    assert "--fix <NNN>=R<n>" in land.content and '--fix "' not in land.content
    tests/test_skills.py:2000:    assert "- [x] R<n> (person, fix): <their words, as they gave them>" in flat
    tests/test_skills.py:2468:    """251 R15: the fresh review asks `preflight --fixes` what it reads, a `fixes` round's prompt
    tests/test_skills.py:2472:    assert "sdlc.py preflight <NNN> --fixes --shipping" in fresh
    tests/test_skills.py:2473:    assert fresh.index("--fixes --shipping") < fresh.index('"sdlc:reviewer"')
    tests/test_train.py:5306:    `--stop`, or `--eject` of the change, still carries the fix in `runs/land-fix-carried`,

### Call 250

Command:
    S=plugins/factory/skills/land/SKILL.md; grep -n "fix\|kept\|carried\|Carried" $S | head -60; sed -n 1,40p $S | grep -n "Bash("
Exit: 0
Output:
    331:  is above it on the fixed commit, so the tip's gate and every reviewer at the run's depth read it.
    332:  A builder that finds the fix already made edits nothing and answers `FIX: ALREADY MADE` with its
    334:  and the review as for any fix; with no such answer, an empty fix still stops. An edit to the
    335:  change's own `checks.md`, `plan.md` or `intent.md` is a fix, never its run records; a
    337:  A fix made while landing stays a signal for the change, so a later landing never passes it by
    347:`cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
    380:  Its branch goes back to its pre-train commit with the reason amended in, and a fix the train
    381:  stored is carried, as for a gate's ejection. A `cause` `refusal` reads `eject` only while nothing
    382:  in the change's worktree changed since it refused, its reason saying so: once the person fixed
    385:  changes its landing review kept lands through `/sdlc-factory:land <NNN>`, answered `yes, with a
    386:  change`, which offers them as the fix for its builder; otherwise the person lands it later with
    387:  `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
    434:changes its landing review kept, `/sdlc-factory:land <NNN>`, answered `yes, with a change`, which
    435:offers them as the fix; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
    10:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
    11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
    12:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
    13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
    15:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)'

### Call 251

Command:
    grep -n "carried fix\|Carried fix\|land-fix\|\"kept\"\|'kept'\|offer" plugins/factory/scripts/landing.py | head -40; grep -n "R19\|R20\|R21\|R24" -A4 .sdlc/work/456-answers-built-before-landing/spec.md | head -60
Exit: 0
Output:
    154-- **`/sdlc-factory:decide`.** `rebuild` names `/sdlc-factory:build NNN` for a READY and an ESCALATE alike.
    155-- **`/sdlc-factory:land`.** Its `Bash(...)` rules for `land-fix` and its text on fixes, `kept` offers and carried fixes are removed, and `yes, with a change` is impact only.
    156-
    --
    202:`land_verdict()` reviews in full only for a resolved conflict. When a landing review keeps a change, the eject names the patch round (R19). The kept lines then stay an `unbuilt` signal until a patch round built after them names them.
    203-
    204:**Legacy.** `carried_fix()` stays as a reader, because a change may carry a fix when this lands. `_carry_fix()` stays as a writer only for a train state that already holds an unmade fix (R21). Both can go once no state or folder holds o
    205-
    206-### Boundaries
    207-
    208-- **Always:**
    --
    239:  - a train state or folder holding a fix is read as R21 says;
    240-  - the landing step `fix` is no longer written.
    241-- **Windows and git.** Every new write passes `newline="\n"` and every subprocess names `encoding="utf-8"`. `BASE-TREE` names no branch, and no git call names `main`.
    242:- **Narrow `allowed-tools`.** The build skill gets a rule per new command and the land skill loses its `land-fix` rules (R24).
    243-
    244-## Alternatives rejected
    245-
    246-- **Keeping the landing's fix and only adding the `unbuilt` reading.** A READY's changed answer could then only be built by `/sdlc:ship` by hand, since `restart` refuses a READY. Code would still be written after the approver, inside a

### Call 252

Command:
    grep -n "carried\|\"kept\"\]\|out\[\"kept\"\]\|\[\"offer\"\]\|made again" plugins/factory/scripts/landing.py | head -40; sed -n 5080,5150p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def kept_at_landing(folder: Path) -> dict | None:
        """What the newest landing round with a reply kept (311 R1), for a patch round to build (456
        R9): `{round, lines}`, each line `<role>: <change>` as the reviewer asked it
        (`read_verified()`). None when that round kept nothing, or its `verified.md` is missing or
        doesn't read (the mend's business). An empty round a stack opened is passed over."""
        found = [p for p in (folder / "reviews").glob("land-*") if p.is_dir() and p.name[5:].isdigit()]
        for path in sorted(found, key=lambda p: int(p.name[5:]), reverse=True):
            roles = sorted(p.stem for p in path.glob("*.md") if p.name != factory.VERIFIED)
            if not roles:
                continue
            k = int(path.name[5:])
            reviews = land_reviews(path, roles)
            verified, wrong = factory.read_verified(path / factory.VERIFIED, k, reviews)
            if wrong or not verified or not verified["kept"]:
                return None
            lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
            return {"round": k, "lines": lines}
        return None

### Call 253

Command:
    git grep -n "made again\|Carried fix\|land-fix\|\"offer\"\|kept_offer\|--fix" -- plugins scripts tests docs AGENTS.md README.md | grep -v "^docs/retros\|\.sdlc/retros" | head -40
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:330:  builder (`agent <NNN> --task land-fix`), `land-fix <NNN> --commit`; the train then stacks what
    scripts/sdlc.py:6330:        "--fixed",
    scripts/sdlc.py:7440:    """What change `path`'s next fresh review reads (251 R5–R7), for `preflight --fixes`: `fixes`,
    scripts/sdlc.py:11720:    arg("--fixes", action="store_true", help="print what the next fresh review reads instead"),
    tests/test_archive.py:601:        ["ship", "001", "--fixed", "F1", "--through", "F1"],
    tests/test_archive.py:610:    """049's ship: `--fixed` and `--through` were the change's own, and this copy's parser
    tests/test_evals.py:166:    assert hits("ship", "never-ship", {"command": f"{sdlc_py} ship 001 --fixed F1"})
    tests/test_land.py:5909:    """Change `folder` carries fix `R1` (`runs/land-fix-carried`), the ledger vouching for it
    tests/test_land.py:5940:    assert "Carried fix" not in out["shown"] and out["clear"] is True, out
    tests/test_ship_ledger.py:192:    """254 R8: `--confirmed D1,D3`, split as `--fixed` is."""
    tests/test_ship_marker.py:108:    (["preflight", "001", "--fixes"], "review"),
    tests/test_ship_rounds.py:2:marker, `preflight --fixes` scopes the next fresh review to what changed since the last round, and
    tests/test_ship_rounds.py:144:    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--fixes", *more])
    tests/test_ship_rounds.py:348:    code, out, err = _run(monkeypatch, capsys, tree, ["preflight", "001", "--fixes", other])
    tests/test_skills.py:1994:    `decisions.md`, after the yes, and `land-fix --ask` takes its id, as build's `--revise` and
    tests/test_skills.py:1998:    assert "--fix <NNN>=R<n>" in land.content and '--fix "' not in land.content
    tests/test_skills.py:2468:    """251 R15: the fresh review asks `preflight --fixes` what it reads, a `fixes` round's prompt
    tests/test_skills.py:2472:    assert "sdlc.py preflight <NNN> --fixes --shipping" in fresh
    tests/test_skills.py:2473:    assert fresh.index("--fixes --shipping") < fresh.index('"sdlc:reviewer"')
    tests/test_train.py:5306:    `--stop`, or `--eject` of the change, still carries the fix in `runs/land-fix-carried`,

### Call 254

Command:
    sed -n 8870,8900p plugins/factory/scripts/factory.py; sed -n 1195,1230p plugins/factory/scripts/landing.py
Exit: 0
Output:
        asks = factory.patch_asks(root, folder)
        if kept := kept_at_landing(folder):
            named = {k["round"] for ask in asks.values() for k in ask["kept"]}
            if f"land-{kept['round']}" not in named:
                out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
                           f"land-{kept['round']}: {build} builds them")  # fmt: skip
        if carried := carried_fix(root, folder):
            done = [
                k for k in asks if factory.vouched(root, folder, factory.patch_path(folder, k, "done"))
            ]
            if not any(carried["ask"] in asks[k]["directions"] for k in done):
                out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
                           "builds it")  # fmt: skip
        state = factory.patch_state(root, folder)
        if state and state["state"] == "stopped":
            out.append(f"patch round {state['round']} stopped: {state['why']}: {build} again")
        return out


    def land_signals(

### Call 255

Command:
    sed -n 1,40p plugins/factory/skills/land/SKILL.md | grep -n "allowed\|  - "; grep -n "question\b\|carried fixes\|its kept" plugins/factory/scripts/landing.py | grep -n "fix" | head
Exit: 0
Output:
    5:allowed-tools:
    6:  - Read
    7:  - Write
    8:  - Edit
    9:  - AskUserQuestion
    10:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
    11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
    12:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
    13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
    15:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)'

### Call 256

Command:
    grep -n "kept\b\|\"carried\"\|kept_at_landing(" plugins/factory/scripts/landing.py | sed -n 1,60p
Exit: 0
Output:
    4693:    that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then
    4699:    it, whatever the agent kept: the change's `idea:` and `fixes:` entries and the nits it retired,
    4828:            f"the resolution deleted {listed}, which both sides kept: restore it in its worktree "
    4891:    # What the landing deleted from the register stays deleted, whatever the agent kept: the
    4898:    kept = named[1].get("conflict") if named is not None else None
    4899:    if kept:
    4900:        _write_resolution(root, folder, n, kept)
    4941:    return factory.emit({"change": folder.name, "resolved": resolved, "carried": carried,
    4953:    when one asks for changes, `pass` when none is kept, `mend` when every problem is one the
    4958:    landing round (`land_reasked()`, 264), or `stop`, with why: a red gate or check, a kept
    4962:    `runs/land-step.md` with its problems, for the board. git's answers are kept for this call
    5091:    elif verified and verified["kept"]:
    5092:        num, kept = folder.name.split("-", 1)[0], len(verified["kept"])
    5093:        # Back to the factory (456 R19): a patch round builds the kept lines, then it lands.
    5095:            f"the landing review kept {kept} change(s): build them with /sdlc-factory:build "
    5123:def kept_at_landing(folder: Path) -> dict | None:
    5124:    """What the newest landing round with a reply kept (311 R1), for a patch round to build (456
    5126:    (`read_verified()`). None when that round kept nothing, or its `verified.md` is missing or
    5136:        if wrong or not verified or not verified["kept"]:
    5138:        lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]

### Call 257

Command:
    grep -n "how to recover shown\|nits filed as shown" plugins/factory/scripts/landing.py | head; git diff --stat HEAD -- plugins/factory/skills/
Exit: 0
Output:
    1492:        parts.append("its agents' nits filed as shown")
    1496:        parts.append("with how to recover shown")

### Call 258

Command:
    sed -n 1470,1500p plugins/factory/scripts/landing.py; git diff HEAD -- plugins/factory/scripts/landing.py | grep -n "^-.*made again" 
Exit: 0
Output:
        )  # fmt: skip
        if undone and assumed:
            parts.append(f"{notes} and its assumed decisions confirmed as shown")
        elif undone:
            parts.append(f"{notes} as shown")
        elif assumed:
            parts.append("its assumed decisions confirmed as shown")
        if any(c.get("nits") for c in batch):
            parts.append("its agents' nits filed as shown")
        if any(c.get("behind") for c in batch):
            parts.append(f"its far-behind changes {BEHIND_SAID.replace('the base', base, 1)}")
        if any(c["recover"] for c in batch):
            parts.append("with how to recover shown")
        if deploy:
            parts.append(f"each change's deploy ({deploy}) run from the main checkout after its "
                         "close, in order, stopping at the first owed or failed")  # fmt: skip
        if cleanup:
    41:-CARRIED_SAID = "a fix asked at an earlier landing is carried, to be made again"
    185:-    # A fix an earlier landing's put-back took off the branch, made again by this train (400 R3).
    223:-        parts.append("its carried fixes made again as shown")

### Call 259

Command:
    grep -n "fix\b\|fixes\|offer\b\|\`kept\`\|carried" plugins/factory/skills/land/SKILL.md; ls plugins/factory/skills/land/ plugins/factory/skills/build plugins/factory/skills/decide; grep -rn "fix\b\|land-fix\|kept" plugins/factory/skills/land/*.md | grep -v SKILL.md | head
Exit: 0
Output:
    3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried o
    108:<cost>, <value>; <paths>)`, or a nit carried as a seed, `seed: <title> (proposed as a nit, but
    147:review kept, a fix carried from a landing before the patch round, or a patch round that stopped,
    172:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    251:  person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
    283:  A red tip is bisected by prefix, at most ⌈log₂ n⌉ more gates, until the change at fault is
    plugins/factory/skills/build:
    SKILL.md

    plugins/factory/skills/decide:
    SKILL.md

    plugins/factory/skills/land/:
    SKILL.md

### Call 260

Command:
    wc -l plugins/factory/skills/build/SKILL.md && grep -n "^#\|Bash(\|restart\|READY\|--revise\|direction\|stage: test\|shipped" plugins/factory/skills/build/SKILL.md | head -120
Exit: 0
Output:
    737:     restart's or an upgrade's round has none: go back to step 1. At an upgrade's round the
    740:     the round limit counted from `P`. At a restart's round the builder is a fresh
    821:     direction no numbered requirement covers), write their answer starting with exactly those
    826:   - **`direct`**: the builder has a direction of the person's it hasn't been sent (`directing`'s
    947:   - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
    986:### Words for a running change
    989:them (*keep the screen in this change, build it in mock mode*), they are a direction. `Write`
    994:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction
    997:It appends `- [x] R<n> (person, direction): <their words>` to `decisions.md` and removes the
    999:stopped for it. Never `Edit` `decisions.md` for a direction. Say back which change the words are
    1003:didn't give, and never add your own reading of them. The builder raises a direction that
    1007:`stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.
    1009:### Words about the queue
    1015:`hold` (the hold path above), a direction through `tell`, a seed's wait as an `After:` line
    1026:`depends_on:<NNN>`, `direction:<NNN>/R<n>` or `after:<seed id>`. It appends a line with the next
    1043:## Step 4 — Report it ready to land
    1045:Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
    1054:still open, that `/sdlc-factory:decide <NNN>` asks them one at a time (on a READY, the defaults the
    1076:`- RECOVER:` line) is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`. Never
    1079:## Out of scope

### Call 261

Command:
    grep -n "^def patch_offer\|^def cmd_patch\|^def cli_patch\|^def patch_verdicts\|^def cmd_patch_verdicts\|^def cli_patch_verdicts\|^def _record_patch_end\|^def read_patch_words\|^PATCH_" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4083:PATCH_KEPT_RE = re.compile(r"^KEPT: ((?:land|patch)-\d+): ([a-z]+): (.+?)\s*$")
    4084:PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
    4085:PATCH_BASE_RE = re.compile(r"^BASE-TREE: ([0-9a-f]{40,64})\s*$")
    4086:PATCH_UNTRACKED_RE = re.compile(r"^UNTRACKED: (.+?)\s*$")
    4087:PATCH_WHY_RE = re.compile(r"^WHY: (.+?)\s*$")
    4088:PATCH_REVIEWED_RE = re.compile(r"^REVIEWED: (yes|no)\s*$")
    8601:PATCH_TASKS = ("patch", "patch-fix", "patch-review", "patch-mend")
    8602:PATCH_STEPS = ("build", "gate", "fix", "review", "mend", "done", "stop")
    8604:PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
    8607:PATCH_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, patch\): (.+?)\s*$")
    8609:PATCH_FIXES = 2
    8610:PATCH_DONE, PATCH_STOP = "DONE", "STOP"
    8614:def read_patch_words(folder: Path, ident: str) -> str | None:
    8806:def patch_offer(root: Path, folder: Path, stage: str | None) -> tuple[dict | None, str | None]:
    8909:def cmd_patch(root: Path, ident: str, words: str | None) -> int:
    8968:def cli_patch(root: Path, args) -> int:
    8972:def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    9061:def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    9089:def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    9112:def cli_patch_verdicts(root: Path, args) -> int:

### Call 262

Command:
    grep -n "^R9\.\|^R1[0-6]\.\|^R8\.\|^R23" -A8 .sdlc/work/456-answers-built-before-landing/spec.md | head -120
Exit: 0
Output:
    113-
    114:R16. A whole patch round, through `done` or a stop, leaves `decision.md`, `spec.md`, the intent's `stage:` line and every archived `decision-<n>.md` byte-for-byte as they were. It starts no approver session. Check: `tests/test_patch_rou
    115-
    116-R17. `land_unreviewed()` reads the newer of two snapshots: the newest complete build round's, and the newest `done` patch round's when that round was reviewed. A `done` patch round with no review leaves its paths in the `unreviewed` sig
    117-
    118-R18. For a change a train put back, which keeps its landing commit, `land` amends a `done` patch round's paths into that commit with `_amend_record(also=…)`. The commit message gets a paragraph `Patched (patch-<k>): <ids, kept lines, or
    119-
    120-**The landing never edits code**
    121-
    122-R19. When a landing review keeps a change, `land_verdict()` stops with `the landing review kept <n> change(s): build them with /sdlc-factory:build NNN, then land it`. `_fix_tried()` and its ship-it-by-hand exclusion are removed. A landi
    --
    145:R23. Autopilot never runs a patch round:
    146-- `patch`, `gate --patch`, `patch-verdicts --record` and every `patch*` task are refused in its children;
    147-- `autopilot.py`'s step table names none of them;
    148-- `AGENTS.md`'s autopilot sentence ("it never upgrades a change, …") says so.
    149-- `tests/test_autopilot.py::test_autopilot_never_runs_a_patch_round`
    150-- the `checks.md` section `## AGENTS.md names the patch round`
    151-
    152-R24. The skills say it:
    153-- **`/sdlc-factory:build`.** The patch round's question, preview, `--words` line and step loop (`patch-verdicts`), with `Bash(...)` rules for `factory.py patch *` and `factory.py patch-verdicts *`.

### Call 263

Command:
    grep -n "def cmd_fresh" -A40 plugins/factory/scripts/factory.py | grep -n "held\|stage\|upgrade" | head
Exit: 0
Output:
    6:12073-    `current`, `fast-forwarded`, `rebased` or `resolved`, each with the `undo`; `held` for a run
    25:12092-    stage = meta.get("stage") or None
    26:12093-    if any(UPGRADED_FILE_RE.match(p.name) for p in (folder / "build").glob("round-*.upgraded.md")):
    27:12094-        out.update(state="held", reason=(
    28:12095-            f"{folder.name} was upgraded to Tier 2 part way through its run: its rounds so far "
    33:12100-    if stage == "build":
    34:12101-        out.update(state="held", reason=(
    35:12102-            f"{folder.name} stopped part way at stage: build: its rounds were gated and reviewed "
    39:12106-    if stage == "test" and tier in (1, 2):

### Call 264

Command:
    sed -n 12104,12135p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return refuse(why)
        out.update(state=state, undo=undo)
        out["head"] = _git(root, "rev-parse", "--short", "HEAD")
        return emit(out)


    @command(
        "fresh",
        "bring the change's branch up to the base before a run",
        arg("id"),
    )
    def cli_fresh(root: Path, args) -> int:
        return cmd_fresh(root, args.id)


    @memo_call
    def cmd_sdlc_path() -> int:
        path, why = sdlc_path()
        return emit(
            {"sdlc": str(path) if path else None, "refusals": [why] if why else []}, 0 if path else 1

### Call 265

Command:
    grep -n "^def test_\|^def _\|^from\|^import\|^pytestmark" tests/test_patch_round.py | head -50 && sed -n 1,60p tests/test_patch_round.py
Exit: 0
Output:
    def _folder(root: Path) -> Path:
        return root / ".sdlc" / "work" / NAME


    def _start(root: Path, capsys, model: str | None = None) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_start, root, "008", "build", model)


    def _patch(root: Path, capsys, words: str | None = None) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_patch, root, "008", words)


    def _verdicts(root: Path, capsys, record: bool = False) -> dict:
        return _run(capsys, factory.cmd_patch_verdicts, root, "008", record)[1]


    def _files(folder: Path) -> dict[str, bytes]:
        return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
                if p.is_file()}  # fmt: skip

### Call 266

Command:
    sed -n 79,140p tests/test_patch_round.py; grep -n "cmd_fresh" tests/*.py | head -5
Exit: 0
Output:
        (folder / "decisions.md").write_text(LEDGER + "- [ ] D2 (code round 1, default): Log?\n")
        code, out = _start(root, capsys)
        assert out["restart"] and out["patch"] is None, "an assumed line is open"
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        code, out = _start(root, capsys)
        assert out["patch"] and "restart" not in out, "answers alone: a patch"
        (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
        code, out = _start(root, capsys)
        assert out["restart"] and out["patch"] is None, "a reconsider is a restart's"


    # ---------------------------------------------------------------- R10: the ask record


    def test_patch_records_what_the_round_is_sent_and_nothing_else(
    tests/test_factory_decisions.py:1889:    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    tests/test_factory_gate.py:762:    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    tests/test_factory_gate.py:770:    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    tests/test_factory_gate.py:781:    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    tests/test_factory_gate.py:790:    code, out = _run(capsys, factory.cmd_fresh, root, "008")

### Call 267

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py::test_fresh_holds_a_change_a_patch_round_takes 2>&1 | tail -15
Exit: 0
Output:
        def test_fresh_holds_a_change_a_patch_round_takes(tmp_path, capsys, monkeypatch) -> None:
            """R9, R24: the build skill runs `fresh` after `start`, so a change `start` offers a patch round
            is `held` there, its branch left where it was, as a run stopped part way is; a READY with no
            offer (a change a train put back that has landed) is still refused."""
            root = _ready(tmp_path)
            head = _git(root, "rev-parse", "HEAD")
            code, out = _run(capsys, factory.cmd_fresh, root, "008")
    >       assert code == 0 and out["state"] == "held" and "patch round" in out["reason"], out
    E       AssertionError: {'change': '008-reopen-drafts', 'state': 'refused', 'base': 'main', 'behind': 1, ...}
    E       assert (1 == 0)

    tests/test_patch_round.py:126: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_fresh_holds_a_change_a_patch_round_takes
    1 failed in 0.63s

### Call 268

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py 2>&1 | tail -15
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 8.86s

### Call 269

Command:
    grep -n "rebuild\|restart\|/sdlc-factory:build\|READY" plugins/factory/skills/decide/SKILL.md | head -40
Exit: 0
Output:
    3:description: Walk the person through one factory change's open decisions and assumed defaults at stage test, one at a time — each with its background, the default, the alternatives the agent weighed and why it chose the default — and afte
    20:READY: the landing's yes confirms them, and this skill takes them too, carried to the landing or
    31:It starts no agent, and rebuilds, ships and lands nothing: it says which of those comes next.
    44:  decisions are asked in the session running `/sdlc-factory:build`, so answer them there, and run
    156:- `rebuild`: an answer isn't the default the build assumed, so the build doesn't follow it yet;
    160:  Run `then`: `/sdlc-factory:build NNN` sends an escalated change back for another build, told the
    161:  answers; for a READY change, `/sdlc:ship NNN` from its worktree, where the rework is done by hand.

### Call 270

Command:
    grep -n "rework is done by hand\|\"rebuild\"" plugins/factory/scripts/factory.py | head; grep -n "rebuild" -B3 -A12 tests/test_skills.py | sed -n 1,60p
Exit: 0
Output:
    2299-def test_a_reviewer_s_default_is_built_before_it_ships() -> None:
    2300-    """218: the builder names a reviewer's default it built with `- BUILT: D<n>`, the line
    2301:    `factory.py ask` reads, and decide's `rebuild` names the `unbuilt` lines it gives."""
    2302-    builder = " ".join((FACTORY / "agents" / "builder.md").read_text(encoding="utf-8").split())
    2303-    assert "`- BUILT: D<n>: <what you built>`" in builder
    2304-    decide = " ".join(BY_ID["sdlc-factory:decide"].read_text(encoding="utf-8").split())
    2305:    rebuild = decide.split("- `rebuild`:", 1)[1].split("- `gate`:", 1)[0]
    2306:    assert "`unbuilt`" in rebuild and "a reviewer's or the approver's" in rebuild, rebuild
    2307-
    2308-
    2309-def test_decide_never_takes_words_on_a_command_line() -> None:
    2310-    """137 R15: ids go on the command line, the person's words never do."""
    2311-    text = BY_ID["sdlc-factory:decide"].read_text(encoding="utf-8")
    2312-    calls = [ln for ln in text.splitlines() if "factory.py ask" in ln and "Bash(" not in ln]
    2313-    assert calls, "decide runs ask"
    2314-    for line in calls:
    2315-        assert re.search(r"factory\.py ask <NNN>( --answered <D2,D3>)?$", line), line
    2316-    assert "Then pass the ids, never the words" in text
    2317-
    2318-

### Call 271

Command:
    grep -n "fix\b\|kept\|carried\|land-fix\|offer" tests/test_skills.py | sed -n 1,60p
Exit: 0
Output:
    2171:    run is carried to `notes.md`; the approver never files it as a nit or drops it."""
    2245:def test_ship_shows_carried_defaults() -> None:
    2247:    approver's CONFIRM reason beside a carried one (`factory.md`), and says the approval confirms
    2378:def test_setup_checks_and_records_what_it_offered() -> None:
    2426:    for verdict in ("Resolved", "Wontfix", "not-a-bug", "duplicate", "Needs info", "Covered by"):
    2472:    holds the fix diff and the findings it answers, and its note line says so; Step 5 shows the
    2473:    wound-down lead, and Steps 5 and 6 say `fix <ids> first` fixes and asks again."""
    2482:    assert "(yes / fix F5 first / edit the message)" in steps["5"]
    2483:    assert "`fix <ids> first` or `fix all N first`:** make the fixes" in steps["5"]
    2484:    assert "`fix <ids> first` fixes and asks again" in steps["6"]
    2542:    assert "`head`" in step0 and "fresh" in step0.split("Keep")[-1], "fresh's head is kept"
    2586:    subjects (`SETUP_SUBJECTS`), so each is the one its skill commits with; a prefix (ending in a
    2665:def test_idea_and_bug_offer_an_origin_line() -> None:
    2682:    """235 R18: triage's entry shape offers `Origin:` only for an issue intake flags `from_host`,
    2754:    prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
    2755:    assert all(r.startswith(prefix) for r in rules), rules
    2756:    said = sorted(r[len(prefix) : -1] for r in rules)
    2808:    passes `--shipping`, so the board sees each step; a fix answer marks the gate again before
    2880:    """341 R11: an Intent disposition is an `I` line of the direction doc, carried, struck when
    2915:    for said in ("`.sdlc/factory.toml`", "`deprecated`", "`proposed`", "its `fix`"):

### Call 272

Command:
    grep -n "Write\|Edit\b\|\`Edit\`" plugins/factory/skills/land/SKILL.md | head; grep -n "kept again after\|offered as the fix\|patch round" plugins/factory/README.md | head
Exit: 0
Output:
    7:  - Write
    8:  - Edit
    293:  gate or checks again. The ledger protects against an agent's Edit and Write tools, which work
    189:  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
    216:  a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
    217:  never clear until a patch round opened since names them (an `unbuilt` signal). The same holds
    219:  (`runs/land-fix-carried`), and a patch round that stopped. A train that ejects or stops a
    221:  folder; a done patch round on it is amended into that commit (`Patched (patch-<k>): …`) when
    224:  its reading stops, naming it, and `train --stop` carries it for a patch round. A
    238:  landing review kept, a carried fix, a stopped patch round), acceptance checks not already
    695:### The patch round
    701:in the loop), a kept landing line no patch round has named since, a carried fix no done patch round
    706:On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:

### Call 273

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_skills.py 2>&1 | tail -30
Exit: 0
Output:
            build = frontmatter.load(BY_ID["sdlc-factory:build"])
            prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
            rules = _bash_rules(BY_ID["sdlc-factory:build"])
            for cmd in ("patch", "patch-verdicts"):
                assert f"{prefix}{cmd} *)" in rules, cmd
            patch = " ".join(build.content.split("## A patch round")[1].split("\n## ")[0].split())
            for said in ("`- [x] R<n> (person, patch): <their words, as they gave them>`",
                         "factory.py patch <NNN> --words <R1>", "factory.py patch-verdicts <NNN>",
                         "patch-verdicts <NNN> --record", "gate <NNN> --patch", "--task patch`",
                         "--task patch-fix", "--task patch-review --role <role>",
                         "--task patch-mend --role <role>", "(yes / yes, <words> / no)",
                         "(yes, <words> / no)", "Autopilot never opens or steps a patch round"):  # fmt: skip
    >           assert said in patch, said
    E           AssertionError: (yes / yes, <words> / no)
    E           assert '(yes / yes, <words> / no)' in "— what a built change doesn't follow yet A change at `stage: test` keeps its decision when an answer changes after it...ack takes the round's paths into its landing commit when it lands aga

    tests/test_skills.py:2073: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_build_skill_runs_the_patch_round - Asse...
    1 failed, 572 passed in 6.81s

### Call 274

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_skills.py 2>&1 | tail -30
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 62%]
    ........................................................................ [ 75%]
    ........................................................................ [ 87%]
    .....................................................................    [100%]
    573 passed in 3.05s

### Call 275

Command:
    grep -n "land-fix\|carried fix\|fix the person\|kept change\|yes, with a change\|landing review kept\|patch round" docs/REFERENCE.md docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md README.md | head -30; grep -n "it never upgrades a change" AGENTS.md
Exit: 0
Output:
    docs/REFERENCE.md:2330:person changed at the landing (`yes, with a change`) says so on the same line,

### Call 276

Command:
    sed -n 488,498p docs/REFERENCE.md; echo ----; sed -n 2075,2085p docs/REFERENCE.md; echo ----; sed -n 2455,2463p docs/REFERENCE.md; echo ---; grep -n "never upgrades" AGENTS.md; grep -rn "\bfix\b" docs/REFERENCE.md | grep -i "land\|train" | head
Exit: 0
Output:
    train counts once per change), and `fixes`, the fixes the person asked for at landing
    (`build/land-<n>.ask.md`). A stop before any change was committed records nothing. Each count is
    null, never 0, when its `n` is 0. It is a reading, not a guard: a hand commit worded as a
    command's counts as the command's, and an edit to a change's own records on its branch is the
    change's, which `unmeasured` names.

    ----
    the arbiter `dropped`; a run from before that has no `dropped`, read as unknown; and
    `gate_fail`, the red attempts of the factory's script gate, which runs `[commands] check` (on a
    build round, `round_check` when set) from the base branch's `.sdlc/config.toml` on each build
    before its review, and `check` on every change a landing gates, absent for a run with no gate
    file and read as unknown). The spec edits are read from the session transcripts, so a spec that a
    factory agent or a landing fixed counts none there; `Sdlc-Spec` measures that from git. Exploration
    you mean to throw
    away goes under `stage: spike`, which owes no artifact; its cost is reported apart as
    `Sdlc-Spike`, never as rework.
    ---
    453:(`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    docs/REFERENCE.md:494:build when a landing fix is all that changed since and touches no `build_when` or `[review]
    docs/REFERENCE.md:1122:on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and

### Call 277

Command:
    grep -n "reuse\|build_due\|retro\|fixes\`\|R22" .sdlc/work/456-answers-built-before-landing/spec.md | head; sed -n 183,192p plugins/factory/README.md
Exit: 0
Output:
    143:R22. History readers keep reading the old records. `LAND_ASK_RE` and `land_asks()` still count `build/land-<n>.ask.md` in closed changes for the retrospective. Check: `tests/test_retro.py::test_landing_asks_from_history_still_count`.
    190:**The patch round.** It is a mode of `/sdlc-factory:build NNN`. It is not a skill of its own and not a new stage. The change stays at `stage: test` (or `shipped`, for one a train put back), and `decision.md` is never touched. Its files
    200:- **A change a train put back.** It already holds its landing commit, so `land` amends the `done` patch round's paths into that commit (R18). This reuses the amend and stray checks that `land-fix --commit` used, moved from after the bui
    251:- **Numbering patch rounds as loop rounds (`build/round-<N+1>.md`).** `verdicts`, `newest_round()`, restarts, the gate history, `resolution_signals()` and the retrospective would all read a post-decision round as part of the run. Separa
    255:- **Un-committing a put-back change back to `stage: test`.** That would rewrite what the put-back does in `landing.py`, a sensitive path, and the stage line a landing stamped. Amending the done patch round into the landing commit reuses
    260:- `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_modules.py tests/test_board.py tests/test_land.py tests/test_train.py tests/test_patch_round.py tests/test_autopilot.py tests/test_prompts.py tests/test_skills.p
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
      step itself and starts the landing's agents, ejects a change the gate found at fault as your
      yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
      one your yes covered, runs the base branch's `[commands] build` once at the tip when a change
      calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
      does by hand), reusing an earlier landing's green build instead when the tip differs from it
      only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
      base commit with the same changes in the same order (its build record says `build: reused from
      land-<n>`, and the loop's output says so), and stops only where you're needed (any other ejection, a train stop, a red
      build, checks changed since your yes that the script's read-only list and the approver haven't

### Call 278

Command:
    sed -n 1116,1126p docs/REFERENCE.md; sed -n 2326,2334p docs/REFERENCE.md; sed -n 450,458p AGENTS.md
Exit: 0
Output:
    started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate
    found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    `auto=`, and its ship and close read `autopilot`: three values, never read as one another, and
    an intent autopilot opened says `opened_by: autopilot`, which `vet` reads and `status` shows. A
    change landed with paths that changed after its
    last review round (a hand edit after the approver) says how many on the same line,
    `Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    compare, with the paths in the commit's body, never in a trailer. A change whose impact the
    person changed at the landing (`yes, with a change`) says so on the same line,
    `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
    before any `unreviewed=`; a landing without them shipped the approver's impact. Close carries
    tell from its child.
    Its calls are always its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and
    `person` that no reader folds into either, `→ decided by autopilot:` on the ledger
    (`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent, starts a session on Fable, marks a
    change urgent in the gate queue (`cmd_urgent()`), or runs a check the read-only list refuses, and
    it holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    irreversible` and `sensitive`), the running plugin's own code whatever `guards` says
    (`own_paths()`), or a reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes

### Call 279

Command:
    grep -n "^[A-Z_]*STEPS\|^RUN_\|^LOOP_" plugins/factory/scripts/autopilot.py | head; sed -n 225,262p tests/test_patch_round.py; grep -n "autopilot_running" tests/test_autopilot.py | head -5
Exit: 0
Output:
            assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], (task, out)
        purposes = {t: factory.purpose_of(t, "builder", None, 1, None, []) for t in factory.PATCH_TASKS}
        assert purposes == {"patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework",
                            "patch-mend": "mend"}  # fmt: skip
        assert set(purposes.values()) <= set(factory.PURPOSES)


    # ---------------------------------------------------------------- R12: the gate


    def test_the_patch_gate_runs_round_check_on_its_own_paths(tmp_path, capsys) -> None:
        """R12: `gate --patch` runs the base branch's `round_check`, told in `SDLC_CHANGED` the paths
        that differ from the round's `BASE-TREE` (never the change's folder, never a path the change
        touched before the round), each attempt in `build/patch-<k>.gate.md`, vouched."""
        root = _ready(tmp_path, extra='round_check = "echo CHANGED=$SDLC_CHANGED"\n')
    145:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    1868:        assert held and factory.autopilot_running(root)
    1963:    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    3213:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    3403:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)

### Call 280

Command:
    sed -n 85,130p plugins/factory/scripts/autopilot.py; sed -n 1,60p tests/test_autopilot.py | grep -n "import\|^from\|autopilot =\|AUTOPILOT\b" ; sed -n 140,160p tests/test_autopilot.py
Exit: 0
Output:
            "  - OPTION: stay Tier 1 — narrower",
            "- [ ] D5 (builder round 1, blocking): No options here?",
            "- [x] D6 (builder round 1, default): Log it? → decided: no",
        )
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        (folder / "build").mkdir()
        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
        (folder / "decision.md").write_text(
            "DECISION: ESCALATE\n\n- ESCALATED: look: The board's colours changed\n", encoding="utf-8"
        )
        for ident in ("D1", "D2", "D3"):
            code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
            assert code == 0, out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D4", "autopilot")
        assert code == 1 and "upgrade" in out["refusals"][0], out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D5", "autopilot")
        assert code == 1 and "no option" in out["refusals"][0], out
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D6", "autopilot")
        assert code == 1 and "isn't open" in out["refusals"][0], out
        text = path.read_text(encoding="utf-8")

### Call 281

Command:
    grep -n "AUTOPILOT_STEPS\|^autopilot\b\|autopilot = " tests/test_autopilot.py | head -5; sed -n 20,32p tests/test_autopilot.py; grep -n "def cmd_gate" -A3 plugins/factory/scripts/factory.py; grep -n "def test_a_retired_risk_weight_is_a_warning" tests/test_autopilot.py
Exit: 0
Output:
    1222:    """Whether `argv` is one of `AUTOPILOT_STEPS`' templates, filled, or a landing's step."""
    1236:    """R14: every step `verdicts` can name is taken by the commands `AUTOPILOT_STEPS` holds, and
    from factory_helpers import (
        NAME,
        _build_report,
        _change,
        _files,
        _gate_config,
        _git,
        _run,
        factory,
        needs_uv,
        sdlc,
    )
    from train_driver import fake_claude
    7800:def cmd_gate(
    7801-    root: Path, ident: str, land: bool = False, build: bool = False, patch: bool = False
    7802-) -> int:
    7803-    """Run the base branch's `[commands] check` in the change's worktree on its newest build, and
    710:def test_a_retired_risk_weight_is_a_warning(tmp_path, fake_sdlc, no_env) -> None:

### Call 282

Command:
    grep -n "^ap = \|^ap=\|ap = factory\|^ap\b" tests/test_autopilot.py | head -3; grep -n "as_the_person" tests/conftest.py | head -3; sed -n 700,740p tests/test_autopilot.py
Exit: 0
Output:
        assert cfg["risk_weights"]["sensitive"] == 5 and cfg["risk_weights"]["unbuilt"] == 3


    def test_default_guards_hold_the_sensitive_paths(tmp_path, fake_sdlc, no_env) -> None:
        """D8: `guards` unset is the base branch's policy and review docs, its `[review] irreversible`
        and its `[review] sensitive`; the change's own `[review]` adds nothing. The code that runs
        the run is held whatever `guards` says (248), never by this list."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        _on_main(
            root,
            '[review]\nsensitive = ["scripts/closing.py"]\nirreversible = ["db/*.sql"]\n',
            "config.toml",
        )
        (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["mine/**"]\n', "utf-8")
        cfg, _ = ap.autopilot_config(root)
        assert cfg["guards"] == [".sdlc/SDLC.md", ".sdlc/REVIEW.md", "db/*.sql", "scripts/closing.py"]


    # ---------------------------------------------------------------- B. the judges (R11)

### Call 283

Command:
    grep -n "NO_PATCH_AUTOPILOT" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7650:        return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
    plugins/factory/scripts/factory.py:8611:NO_PATCH_AUTOPILOT = "autopilot never runs a patch round: it is the person's, behind their yes"
    plugins/factory/scripts/factory.py:8920:        return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
    plugins/factory/scripts/factory.py:9096:        return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
    plugins/factory/scripts/factory.py:11377:            return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)

### Call 284

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_autopilot_never_runs_a_patch_round 2>&1 | tail -20
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.92s

### Call 285

Command:
    grep -n "land-.*ask\|LAND_ASK\|land_asks\|\"fixes\"\|'fixes'" tests/test_retro.py scripts/retro.py scripts/factory_records.py scripts/sdlc.py | head -20
Exit: 0
Output:
    tests/test_retro.py:622:    assert [c["fixes"] for c in _retro(root)["changes"]] == [["2026-10-01-1", "2026-10-02-1"], []]
    tests/test_retro.py:3188:        "001-fix-by-fixes": "fixes", "002-new-thing": "impact: minor", "003-rework-it": "reworks",
    tests/test_retro.py:3190:        "007-theme-seed": "theme: refactor", "008-small": "impact: patch", "009-mixed": "fixes",
    tests/test_retro.py:5879:        "fixes": {"count": None, "n": 0},
    tests/test_retro.py:5892:        texts[f"{folder}/build/land-{k}.ask.md"] = "Name the drafts by date.\n"
    tests/test_retro.py:5922:    assert over["fixes"] == {"count": 2, "n": 5}
    scripts/retro.py:498:    if rec.get("fixes"):
    scripts/retro.py:499:        signals.append(("fix", "fixes"))
    scripts/retro.py:534:        refs = [*sdlc.ideas_of(rec), *(rec.get("fixes") or [])]
    scripts/retro.py:618:             if any(sdlc.ref_matches(r, e) for r in [*sdlc.ideas_of(c), *(c.get("fixes") or [])])),
    scripts/retro.py:3266:        f"{_num(o['stops']['count'])}, fixes asked at landing {_num(o['fixes']['count'])}."
    scripts/retro.py:4506:        for bug_id, fixed in ((rec.get("metrics") or {}).get("fixes") or {}).items():
    scripts/retro.py:4646:        fixes += fr.land_asks(listing)
    scripts/retro.py:4660:        "fixes": {"count": fixes if n else None, "n": n},
    scripts/retro.py:5247:        for bug_id, f in ((rec.get("metrics") or {}).get("fixes") or {}).items():
    scripts/retro.py:5357:        for f in ((rec.get("metrics") or {}).get("fixes") or {}).values()
    scripts/retro.py:5891:            "fixes": len(m.get("fixes") or {}),
    scripts/retro.py:5953:            "fixes": sum((c["metrics"] or {}).get("fixes") or 0 for c in closed),
    scripts/factory_records.py:259:LAND_ASK_RE = re.compile(r"^build/land-(\d+)\.ask\.md$")
    scripts/factory_records.py:823:    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",

### Call 286

Command:
    sed -n 5860,5930p tests/test_retro.py; grep -n "def land_asks" -A12 scripts/factory_records.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the scorecard report (184)


    def test_by_way_throughput_is_null_under_a_week(tmp_path: Path) -> None:
        """184 R13: a retrospective a day after the last gives no rate per week, with why, and still
        its closed count and weeks; the report's cell reads `–`."""
    1865:def land_asks(listing) -> int:
    1866-    """How many fixes the person asked for at landing: the change's `build/land-<n>.ask.md`
    1867-    files (`LAND_ASK_RE`), read through `listing`."""
    1868-    return sum(1 for path in (listing("build") or "").splitlines() if LAND_ASK_RE.match(path))
    1869-
    1870-
    1871-def spend_rows(show, dropped: bool = False) -> dict:
    1872-    """Each agent run's spend in a change's `runs/costs.jsonl`, read through `show`, in order:
    1873-    `{"rows": [...], "unknown": n, "untagged": n}`, each row its `usd`, `minutes`, `role`,
    1874-    `model`, `session` and `part` (one of `PARTS`).
    1875-
    1876-    A row's `cost_usd` is its session's running total across `--resume`, so its `usd` is that
    1877-    total less the highest an earlier row of the session reported, floored at 0; a row with no

### Call 287

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py::test_landing_asks_from_history_still_count 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.33s

### Call 288

Command:
    grep -n "^CASES\|^def \|^    \"[a-z-]*\": \|SDLC_RECORD_PROMPTS\|^def test" tests/test_prompts.py | head -80
Exit: 0
Output:
    451:    "review-earlier": _review_earlier,
    452:    "review-answered": _review_answered,
    453:    "arbitrate": lambda c: c.task(
    458:    "rework": lambda c: c.task(_reviewed(1, next="rework"), "rework", "builder"),
    459:    "rework-handed": lambda c: c.task(
    462:    "rework-docs": lambda c: c.task(
    465:    "approve": lambda c: _approve(c),
    466:    "approve-upgraded": lambda c: _approve(c, upgraded=UPGRADE),
    467:    "approve-stuck": lambda c: _approve(c, stuck=["code: src/a.py:1: rename a"]),
    468:    "approve-untestable": lambda c: _approve(c, untestable=["R4: judged by eye"]),
    469:    "approve-person": lambda c: _approve(
    472:    "approve-exhausted": lambda c: _approve(c, exhausted=True),
    473:    "approve-defaults": lambda c: _approve_defaults(c, bare=False),
    474:    "approve-defaults-bare": lambda c: _approve_defaults(c, bare=True),
    475:    "approve-defaults-sensitive": lambda c: _approve_defaults(
    478:    "approve-defaults-closes": _approve_defaults_closes,
    479:    "approve-irreversible": _approve_irreversible,
    480:    "direct": _direct,
    481:    "review-directed": lambda c: _directed(
    484:    "arbitrate-directed": lambda c: _directed(

### Call 289

Command:
    sed -n 36,160p tests/test_prompts.py; sed -n 330,400p tests/test_prompts.py; sed -n 484,640p tests/test_prompts.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "prompt_part", spy)
        for name in CASES:
            _render(name, tmp_path, monkeypatch)
        declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
        assert declared - seen == set()
        assert sorted(p.stem for p in PROMPTS.glob("*.md")) == sorted(factory.PROMPT_PARTS)
        for name in factory.PROMPT_PARTS:
            assert not isinstance(factory._prompt_file(name), str), name


    def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
        """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
        of the plugin's own."""
        copy = tmp_path / "prompts"
        shutil.copytree(PROMPTS, copy)
        path = copy / f"{name}.md"
        text = path.read_text(encoding="utf-8")
        assert old in text, old
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
        monkeypatch.setattr(factory, "PROMPTS_DIR", copy)

### Call 290

Command:
    grep -n "^def patch_asks" -A30 plugins/factory/scripts/factory.py | grep -n "\"[a-z]*\":" ; grep -n "\"text\"" plugins/factory/scripts/factory.py | head -3; cat plugins/factory/prompts/patch.md plugins/factory/prompts/patch-review.md
Exit: 0
Output:
    A review kept these changes, each `<round>: <role>: <change>`:${kept}Make each.

    ## direction

    The person's words for this round, ${id}: ${words}

    ## fix

    The gate failed on patch round ${round}: read ${rel}/build/patch-${round}.gate.md, fix what it shows, then report, ending with ## Evidence.
    # patch-review

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    Review patch round ${round}, a build made after the change's decision: its builder's report is build/patch-${round}.md. Review only what the round changed, `git diff ${base}` for tracked files, against the tree the round opened on; the path

### Call 291

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "matches_its_recorded_copy" 2>&1 | tail -15; git status --short tests/prompts/
Exit: 0
Output:
    ........................................................................ [ 90%]
    ........                                                                 [100%]
    80 passed, 21 deselected in 0.38s
     M tests/prompts/decided-builder.txt
     M tests/prompts/decided-other.txt
     M tests/prompts/decided-version.txt
     M tests/prompts/direct.txt
     D tests/prompts/land-fix.txt
     D tests/prompts/land-review-asked.txt
    ?? tests/prompts/patch-fix.txt
    ?? tests/prompts/patch-mend-builder.txt
    ?? tests/prompts/patch-mend-verdict.txt
    ?? tests/prompts/patch-review.txt
    ?? tests/prompts/patch.txt

### Call 292

Command:
    git diff tests/prompts/ | head -60; for f in patch patch-fix patch-review patch-mend-builder patch-mend-verdict; do echo "== $f"; cat tests/prompts/$f.txt; echo; done
Exit: 0
Output:
    @@ -1 +0,0 @@
    -Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the builder made a fix the person asked for while landing, in build/land-1.md. The person asked: Name the flag `keep_drafts`.. Review its whole diff: `g
    == patch
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. This change is at stage: test, its decision made, and the person opened patch round 1 on it: build what follows, editing only what it needs, and run no git command. The decision
    D1: Page at 50? → 100
    Build each as answered. A review kept these changes, each `<round>: <role>: <change>`:
    land-1: code: src/a.py:1: x
    Make each. The person's words for this round, R1: name the flag keep_drafts

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.
    == patch-fix
    The gate failed on patch round 1: read .sdlc/work/008-reopen-drafts/build/patch-1.gate.md, fix what it shows, then report, ending with ## Evidence.

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.
    == patch-review
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review patch round 1, a build made after the change's decision: its builder's report is build/patch-1.md. Review only what the round changed, `git diff bbbbbbbbbbbbbbbbbbbbbbbbb
    == patch-mend-builder
    The script can't accept your evidence: build/patch-1.md: `npm test` has no `exit:` line. Run each command named again, unpiped, and reply again, the whole reply, ending with ## Evidence: each command your claims rest on as `$ <command>`, ex
    == patch-mend-verdict
    The script can't accept your evidence: reviews/patch-1/code.md: no verdict reads. Run each command named again, unpiped, and reply again, the whole reply, ending with ## Evidence: each command your claims rest on as `$ <command>`, exactly a

### Call 293

Command:
    grep -n "^def reviewer_told" -A30 plugins/factory/scripts/factory.py; grep -n "def verdict_unread" -A12 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    2947-        (role, c)
    2948-        for role in roles
    2949-        if reviews[role]["verdict"] == "CHANGES"
    2950-        for c in reviews[role]["changes"]
    2951-    )
    2952-    return [(f"C{i}", role, c) for i, (role, c) in enumerate(asked, 1)]
    2953-
    2916:def verdict_unread(path: Path) -> bool:
    2917-    """Whether a reviewer's reply has no verdict the round can use and a mend may ask for one:
    2918-    verdict lines that disagree (`preamble()`), none at all (`unanswered()`), or a CHANGES that
    2919-    lists no change (`bare_changes()`, 419)."""
    2920-    return preamble(path) or unanswered(path, VERDICT_RE) or bare_changes(path)
    2921-
    2922-
    2923-def reviewer_told(problems: list[str], folder: Path, reply: Path) -> str:
    2924-    """A reviewer's mend or reask words for the stop's `problems`: the `unrun` part when they name
    2925-    its reply unrun (419 R11), chosen first, since an unrun reply may be unread too; else
    2926-    `verdict_told()`'s for a reply with no verdict read; else the evidence mend's."""
    2927-    where = reply.relative_to(folder).as_posix()
    2928-    if unrun_told(problems, where):

### Call 294

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "patch-mend-verdict" 2>&1 | tail -3; cat tests/prompts/patch-mend-verdict.txt
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 100 deselected in 0.07s
    Your reply holds no VERDICT: line, so the script can't read your verdict: it reads only a line that starts with VERDICT: PASS or VERDICT: CHANGES, never one inside a sentence. Finish your review, then reply again, the whole reply, with one

### Call 295

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 71%]
    .............................                                            [100%]
    101 passed in 1.23s

### Call 296

Command:
    grep -n "unbuilt" scripts/board.html | head -5; grep -n "checks.md\|## The" .sdlc/work/456-answers-built-before-landing/spec.md | head -20; ls .sdlc/work/456-answers-built-before-landing/
Exit: 0
Output:
    782:  if (c.unbuilt_row) {
    784:    const row = h("div", { class: "flag", title: (c.unbuilt_hover || []).join("\n") });
    785:    row.textContent = c.unbuilt_row;
    20:Test names are given as `file::name`. `tests/test_patch_round.py` is new. A `checks.md` section is a `## ` section of this change's `checks.md`, one `sh` block that exits 0 while the outcome holds.
    47:- the `checks.md` section `## The board shows the row`, which greps `board.html` for the row's field
    60:R8. The builder writes `- BUILT: D<n>: <what you built>` for every answer a round builds: changed answers, kept defaults of other roles, and a patch round's answers. The rule is stated in `agents/builder.md` and in the `decided`, `direct
    133:  `yes, with a change` is left giving another impact only. Check: the `checks.md` section `## The landing's fix path is gone`, which greps for each name and runs `factory.py train --begin --fix 1=R1` expecting argparse's refusal.
    150:- the `checks.md` section `## AGENTS.md names the patch round`
    159:- the `checks.md` section `## The skills and docs name the patch round`, which greps the three skills, the factory README and `REFERENCE.md`
    261:- Each `checks.md` section's `sh` block exits 0 when run from the change's worktree. `factory.py precheck` passes them, since each command is a `grep` or the script's own refusal.
    intent.md
    plan.md
    runs
    spec.md

### Call 297

Command:
    sed -n 124,134p .sdlc/work/456-answers-built-before-landing/spec.md; sed -n 155,160p .sdlc/work/456-answers-built-before-landing/spec.md; grep -n "BUILT" plugins/factory/agents/builder.md plugins/factory/prompts/decided.md plugins/factory/prompts/direct.md plugins/factory/prompts/patch.md | cut -c1-150; grep -n "patch round" plugins/factory/README.md docs/REFERENCE.md | head -3
Exit: 0
Output:
    - `train --begin --fix`;
    - the fix and carried-fix clauses of `land_question()`.

      `yes, with a change` is left giving another impact only. Check: the `checks.md` section `## The landing's fix path is gone`, which greps for each name and runs `factory.py train --begin --fix 1=R1` expecting argparse's refusal.

    - **`/sdlc-factory:land`.** Its `Bash(...)` rules for `land-fix` and its text on fixes, `kept` offers and carried fixes are removed, and `yes, with a change` is impact only.

      The factory README and `docs/REFERENCE.md` say the same. Checks:
    - `tests/test_skills.py`, with every command covered by a rule and every rule used
    - the `checks.md` section `## The skills and docs name the patch round`, which greps the three skills, the factory README and `REFERENCE.md`

    ugrep: warning: plugins/factory/prompts/direct.md: No such file or directory
    plugins/factory/agents/builder.md:243:Every answer a round builds gets one line, `- BUILT: D<n>: <what you built>`: an answer the
    plugins/factory/agents/builder.md:247:an answer no later round says `- BUILT:` for reads as one the build doesn't follow, and sends the
    plugins/factory/prompts/decided.md:10:${decided} is decided in decisions.md: ${answer}. Continue. Every other ticked line in decisions.md is settled:
    plugins/factory/prompts/decided.md:22:${decided} is decided in decisions.md: ${answer}. Build on it; never raise it again, and once the code follows i
    plugins/factory/prompts/patch.md:10:This change is at stage: test, its decision made, and the person opened patch round ${round} on it: build what fol
    plugins/factory/README.md:189:  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
    plugins/factory/README.md:216:  a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
    plugins/factory/README.md:217:  never clear until a patch round opened since names them (an `unbuilt` signal). The same holds

### Call 298

Command:
    grep -c "patch round" docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/*/SKILL.md AGENTS.md; grep -n "factory\.py.*\(train\|land\)" docs/REFERENCE.md | head -5
Exit: 0
Output:
    docs/REFERENCE.md:3
    plugins/factory/README.md:16
    plugins/factory/skills/autopilot/SKILL.md:0
    plugins/factory/skills/build/SKILL.md:9
    plugins/factory/skills/decide/SKILL.md:1
    plugins/factory/skills/eval/SKILL.md:0
    plugins/factory/skills/land/SKILL.md:6
    plugins/factory/skills/review/SKILL.md:0
    plugins/factory/skills/spec/SKILL.md:0
    AGENTS.md:1
    376:`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), the
    492:`factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    1124:`/sdlc:close` after. After the landing's yes no session acts on it: `factory.py train --run`,
    1279:findings into the same file (`factory.py carry`, at its approve step, and its landing's review

### Call 299

Command:
    sed -n 1121,1140p docs/REFERENCE.md
Exit: 0
Output:
    landing, not `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you
    (`landing stopped at <step>`), its reasons in the card's fold, and names the way
    on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    `/sdlc:close` after. After the landing's yes no session acts on it: `factory.py train --run`,
    started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate
    found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    again as stacked or a refused push, recording the stop and the way on in the change's
    `runs/land-step.md`. One loop runs at a time, under a run lock in the git common dir
    (`sdlc-factory-train-run.lock`), and `train --cancel` stops it after the step in flight. While
    a loop holds that lock, each train card not stopped says `running unattended: train --run takes
    each step`; the board reads the lock only while a train card is under way, opening it read-only
    and never creating it, and `runs/land-step.md` alone never claims a live loop: a train card
    whose step is in flight while no loop holds the lock is under Needs you, in `/sdlc:status` too,
    saying the landing loop isn't running and that `/sdlc-factory:land` takes it from its last step.
    While
    `/sdlc-factory:autopilot` runs, the page has a red border and a band at the top: its time used and
    left, its cost against its cap, its review debt and change risk against their limits, the wave
    under way, the changes it opened, built, landed and parked, and its calls waiting for review,
    linked to the run's `escalations.md`. It is read from autopilot's state and run lock in the git
    common dir, opened read-only and never created, the lock tried only when the state exists. Once

### Call 300

Command:
    grep -n "def read_only\|READ_ONLY_CHECK\|def harmless\|def _read_only" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1774:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 301

Command:
    sed -n 1700,1850p plugins/factory/scripts/landing.py
Exit: 0
Output:
                        return why
        return None


    def checks_sha(folder: Path) -> str | None:
        """The sha256 of change `folder`'s `checks.md` bytes, or None when it has none: what the
        person's yes covered, as `train --begin` records it, and what the approver judged."""
        path = folder / "checks.md"
        return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


    def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
        """Each acceptance check as `sdlc.py preflight` gives it (`acceptance()`, the parser `sdlc.py
        accept` runs them with), `name` and `command`; or why they can't be read."""
        pre, said = _preflight(folder, tree)
        if pre is None:
            return [], f"preflight couldn't be read: {said.strip()[-300:]}"
        part = pre.get("checks") or {}
        if part.get("problems"):
            return [], "; ".join(part["problems"])

### Call 302

Command:
    grep -n "^READ_ONLY_PROGRAMS\|^READ_ONLY_GIT" -A4 plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
    1694:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    1695-                                "false", "git"})  # fmt: skip
    1696:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    1697:READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    1698-# grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
    1699-# `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
    1700-GREP_FOLLOWS = frozenset("RSO")
    1701-# The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's

### Call 303

Command:
    git show HEAD:plugins/factory/scripts/factory.py | grep -n '"--fix"\|"land-fix"' | head; git show HEAD:plugins/factory/scripts/landing.py | grep -n '"--fix"\|def cmd_land_fix\|def _train_fix\|^FIX_DOCS\|^LANDING_FIXED\|^CARRIED_SAID' | head; grep -n '"--fix"\|"land-fix"\|def cmd_land_fix\|def _train_fix\|^FIX_DOCS\|^LANDING_FIXED\|^CARRIED_SAID\|_say_fixed\|_fix_made_path\|_fix_untracked_path\|_not_already_made' plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    234:    "cases", "land-fix", "ready", "sweep", "escapes", "report-dir", "score", "slice", "answer",
    8459:    "resolve": "resolve", "train-resolve": "resolve", "land-fix": "fix", "land-review": "review",
    8544:    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    8552:    "train-resolve": "resolver", "land-fix": "builder", "land-arbitrate": "arbiter",
    8558:    "land-mend": "mend", "resolve": "land", "train-resolve": "land", "land-fix": "land",
    8569:    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    8577:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    8641:        "land-fix": {"main": "ask"},
    8656:                         "decided", "resolve", "train-resolve", "land-fix", "land-review",
    10383:    if task == "land-fix":
    286:LANDING_FIXED = "a fix was made while landing"
    290:CARRIED_SAID = "a fix asked at an earlier landing is carried, to be made again"
    2809:FIX_DOCS = ("checks.md", "plan.md", "intent.md")
    2812:def cmd_land_fix(root: Path, ident: str, ask: str | None, commit: bool) -> int:
    3098:def _train_fix(root: Path, folder: Path, opened: int | None = None, done: bool = False) -> None:

### Call 304

Command:
    git show HEAD:plugins/factory/scripts/factory.py | grep -n -- "--fix\b" | head -5; grep -n -- "--fix\b" plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    13750:        "--fix",

### Call 305

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/456-answers-built-before-landing/checks.md")
    t = p.read_text()
    t = t.replace("grep -q 'Every answer", "grep -qF 'Every answer").replace("grep -q 'say so in your report", "grep -qF 'say so in your report").replace("grep -q 'with one `- BUILT", "grep -qF 'with one `- BUILT")
    p.write_text(t)
    EOF
    grep -c "grep -qF" .sdlc/work/456-answers-built-before-landing/checks.md
Exit: 0
Output:
    2

### Call 306

Command:
    grep -n "def cmd_accept" -A12 scripts/sdlc.py | head -20
Exit: 0
Output:
    3823:def cmd_accept(root: Path, ident: str) -> int:
    3824-    """Run a change's acceptance checks from its checkout root, each through `sh -c`, and say
    3825-    which pass. A check passes when it exits 0 within CHECK_TIMEOUT and leaves the working tree as
    3826-    it found it: ship commits that tree. Never in ALLOW_RULES or a skill's allowed-tools, since an
    3827-    agent may have written the commands: a person sees them listed and answers a prompt first."""
    3828-    path = _one_change(root, ident)
    3829-    if path is None:
    3830-        return 1
    3831-    found = acceptance(path)
    3832-    checkout = checkout_of(path)
    3833-    results = []
    3834-
    3835-    def text(out: str | bytes | None) -> str:

### Call 307

Command:
    uv run --quiet --script scripts/sdlc.py accept 456
Exit: 1
Output:
          "command": "grep -qF 'steps a patch round (`NO_PATCH_AUTOPILOT`)' AGENTS.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The skills and docs name the patch round",
          "command": "grep -q '^## A patch round' plugins/factory/skills/build/SKILL.md && grep -q 'factory.py patch-verdicts <NNN> --record' plugins/factory/skills/build/SKILL.md && grep -q 'it never asks for' plugins/factory/skills/land/SKILL
          "exit": 1,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "problems": []
    }

### Call 308

Command:
    for p in "^## A patch round:plugins/factory/skills/build/SKILL.md" "factory.py patch-verdicts <NNN> --record:plugins/factory/skills/build/SKILL.md" "it never asks for:plugins/factory/skills/land/SKILL.md" "whose patch round:plugins/factory/skills/land/SKILL.md" "for a READY and an ESCALATE alike:plugins/factory/skills/decide/SKILL.md" "^### The patch round:plugins/factory/README.md" "The landing never edits code:plugins/factory/README.md" "whose patch round builds them on its branch:docs/REFERENCE.md"; do f="${p##*:}"; pat="${p%:*}"; grep -q "$pat" "$f" || echo "MISS: $pat in $f"; done
Exit: 0
Output:
    MISS: The landing never edits code in plugins/factory/README.md

### Call 309

Command:
    grep -n "never edits" plugins/factory/README.md
Exit: 0
Output:
    215:  never edits code.** A change ejected because its landing review kept changes is built again by
    1359:fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs

### Call 310

Command:
    uv run --quiet --script scripts/sdlc.py accept 456
Exit: 0
Output:
          "command": "grep -qF 'steps a patch round (`NO_PATCH_AUTOPILOT`)' AGENTS.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The skills and docs name the patch round",
          "command": "grep -q '^## A patch round' plugins/factory/skills/build/SKILL.md && grep -q 'factory.py patch-verdicts <NNN> --record' plugins/factory/skills/build/SKILL.md && grep -q 'it never asks for' plugins/factory/skills/land/SKILL
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 311

Command:
    grep -n "^def answered_ids" -A14 plugins/factory/scripts/factory.py; grep -n "^def unbuilt_answers" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    4196-    `why` `changed` or `kept`, in id order."""
    4197-    rounds, patched = built_lines(folder, done_patches(root, folder))
    4198-    directed: set[str] | None = None
    4199-    found = []
    4200-    for d in sorted(read_ledger(folder), key=lambda d: int(d["id"][1:])):
    4201-        if not d["decided"] or d["kind"] not in ("blocking", "default"):
    4202-            continue
    4203-        words = answer_version(d["answer"] or "")[0]
    4204-        if words not in (KEPT_ANSWER, CONFIRMED):
    4205-            why = "changed"
    4206-        elif d["kind"] == "default" and not d["source"].startswith("builder"):
    4207-            why = "kept"
    4208-        else:
    4209-            continue
    4210-        # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` line counts.
    4211-        raised = re.search(r"round (\d+)$", d["source"])
    4212-        if rounds.get(d["id"], 0) > (int(raised.group(1)) if raised else 0) or d["id"] in patched:
    4213-            continue
    4214-        if why == "changed":
    4215-            if directed is None:

### Call 312

Command:
    git grep -n --untracked "456 D1" -- plugins scripts tests
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1904:    round: the answers `agent --task decided` sent a builder session in the loop (456 D1)."""
    plugins/factory/scripts/factory.py:4193:    `agent --task decided` writes in its place, 456 D1): the answer a builder was sent in the
    tests/test_factory_decisions.py:1192:    # What a first `agent --task decided` leaves (456 D1): an answered record, vouched or not.

### Call 313

Command:
    sed -n 1188,1196p tests/test_factory_decisions.py; grep -n "answered" scripts/factory_records.py | head
Exit: 0
Output:
        factory.patch_path(folder, 2, "ask").write_text("BASE-TREE: " + "b" * 40, encoding="utf-8")
        (folder / "build" / "patch-2.md").write_text("- BUILT: D17: done\n", encoding="utf-8")
        assert factory.record_directed(root, folder, 1, ["D6", "D14"])
        (folder / "build" / "round-3.directed.md").write_text("DIRECTED: D7\n", encoding="utf-8")
        # What a first `agent --task decided` leaves (456 D1): an answered record, vouched or not.
        answered = factory.answered_text(["D18"], "report")
        factory._vouch(root, folder, factory.answered_path(folder, 2), answered)
        factory.answered_path(folder, 2).write_text(answered, encoding="utf-8", newline="\n")
        factory.answered_path(folder, 3).write_text(
    17:`answered()`, `decide_step()`, `FACTORY_STOP_NEEDS`), the hand gate's runner and writer, and the
    104:# A line autopilot answered (216): ticked, never the person's answer, so every count keeps it
    133:# An open box the ledger can't read: a problem, never an answered decision.
    860:    """The ids a vouched directed or answered record names: `factory.py`'s `directed_ids()` and
    861:    `answered_ids()` together, the answers a builder was sent in the loop."""
    870:        elif name.endswith(".answered.md"):
    884:    that its directed and answered records, and a patch round's ask and done records, count only
    1481:    answered, defaults kept or changed, looks seen or checked) by the role of the source (`RENAMED`
    1503:    blocking = {"answered": 0, "open": 0, "autopilot": 0}
    1511:        """Count a question the person answered by its raiser's role, round and reason (442)."""

### Call 314

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f in ("plugins/factory/scripts/factory.py", "tests/test_factory_decisions.py"):
        p = Path(f); t = p.read_text()
        t = t.replace("(456 D1)", "(456 R2)").replace("in its place, 456 D1)", "in its place, 456 R2)")
        p.write_text(t)
    EOF
    git grep -n --untracked "456 D1" -- plugins scripts tests; echo rc=$?
Exit: 0
Output:
    rc=1

### Call 315

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    2058 |     """456 R24: the build skill shows a patch round's question and preview, writes the person's
    2059 |     words as a `(person, patch)` line and passes its id, and steps the round by `patch-verdicts`
    2060 |     through `gate --patch` and the four patch tasks, recording its end; each command has its rule."""
         |                                                                                                     ^
    2061 |     build = frontmatter.load(BY_ID["sdlc-factory:build"])
    2062 |     prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
         |

    E501 Line too long (101 > 100)
        --> tests/test_skills.py:2072:101
         |
    2070 |                  "--task patch-fix", "--task patch-review --role <role>",
    2071 |                  "--task patch-mend --role <role>", "(yes / yes, <words> / no)",
    2072 |                  "(yes, <words> / no)", "Autopilot never opens or steps a patch round"):  # fmt: skip
         |                                                                                                     ^
    2073 |         assert said in patch, said
    2074 |     step2 = build.content.split("## Step 2")[1].split("\n## ")[0]
         |

    Found 3 errors.

### Call 316

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
       --> tests/test_patch_round.py:520:1
        |
    519 |     assert out["patch"]["carried"] is None, "done with"
        -
        |

    1 file would be reformatted, 425 files already formatted

### Call 317

Command:
    uv run --group dev ruff format tests/test_patch_round.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    1 file reformatted
    All checks passed!
    426 files already formatted
    [This command modified 1 file you've previously read: tests/test_patch_round.py. Call Read before editing.]

### Call 318

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 456
Exit: 1
Output:
            ]
    >       assert wrong == [], f"a child process the memo isn't emptied for: {wrong}"
    E       AssertionError: a child process the memo isn't emptied for: ['factory.py:worktree_tree']
    E       assert ['factory.py:worktree_tree'] == []
    E
    E         Left contains one more item: 'factory.py:worktree_tree'
    E         Use -v to get more diff

    tests/test_git_reads.py:311: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_every_git_call_gets_git_env - AssertionErr...
    FAILED tests/test_modules.py::test_each_git_call_keeps_its_overrides - Assert...
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    FAILED tests/test_factory_loop.py::test_config_defaults_and_its_warnings - As...
    FAILED tests/test_factory_loop.py::test_a_blocking_reraise_resumes_the_builder_with_the_answer
    FAILED tests/test_factory_seed.py::test_seed_start_takes_model_fable_as_start_does
    FAILED tests/test_factory_docs.py::test_the_readme_names_every_way - ValueErr...
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    9 failed, 7007 passed, 85 skipped in 461.65s (0:07:41)

### Call 319

Command:
    grep -n "^def worktree_tree" -A30 plugins/factory/scripts/factory.py; uv run --group dev pytest -q -p no:randomly tests/test_modules.py -k "git_env or overrides or override_is_passed" 2>&1 | grep -E "^E " | head -20
Exit: 0
Output:
    8653-    return done.stdout.strip() or None if done else None
    8654-
    8655-
    E       AssertionError: these start git without git_env(): ['factory.py:8645 in worktree_tree']
    E       assert not ['factory.py:8645 in worktree_tree']
    E       AssertionError: {('closing.py', '_push'): ["{'GIT_TERMINAL_PROMPT': '0'}"], ('retro.py', 'fetch_host'): ["{'GIT_TERMINAL_PROMPT': '0'}..._FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"], ('sdlc.py', 'cmd_resolve'): ["{'GIT_
    E       assert {('closing.py...true'}"], ...} == {('sdlc.py', ...: '0'}"], ...}
    E
    E         Omitting 10 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {('factory.py', 'worktree_tree'): ["{'GIT_INDEX_FILE': str(temp)}"]}
    E         Use -v to get more diff
    E       AssertionError: {('closing.py', '_push'): [('git_env', "{'GIT_TERMINAL_PROMPT': '0'}"), ('run', "sdlc.git_env({'GIT_TERMINAL_PROMPT': ...git_env', 'env'), ('run', 'git_env(env)')], ('sdlc.py', '_base_tree'): [('_git_env', 'env'), ('
    E       assert {('closing.py... 'env')], ...} == {('sdlc.py', ... 'env')], ...}
    E
    E         Omitting 15 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {('factory.py', 'worktree_tree'): [('git_env',
    E                                             "{'GIT_INDEX_FILE': str(temp)}")]}
    E         Use -v to get more diff

### Call 320

Command:
    grep -n "def test_every_git_call_gets_git_env\|def test_each_git_call_keeps_its_overrides\|def test_each_override_is_passed_where_it_is_set" -A30 tests/test_modules.py | grep -n "OVERRIDES\|PASSED\|=" | head -20; grep -n "^GIT_OVERRIDES\|^OVERRIDES\|^OVERRIDE" -A30 tests/test_modules.py | head -60
Exit: 0
Output:
    1188-    ("landing.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    1189-    # 365: the landing probe's copy of `sdlc.py`'s, pinned in `tests/test_windows.py`.
    1190-    ("landing.py", "_base_tree"): [
    1191-        "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
    1192-    ],
    1193-    # 405: the base's ignore files, judged in a temporary working tree by the repo's own git dir.
    1194-    ("landing.py", "_base_ignored"): ["{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}"],
    1195-}
    1196-GIT_ENV_GIVEN = {
    1197-    ("sdlc.py", "_git_env"): ["git_env(env)"],
    1198-    ("sdlc.py", "_go_on"): ["git_env(over)"],
    1199-    ("sdlc.py", "_fetch_notes"): ["git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    1200-    ("closing.py", "_push"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    1201-    ("updates.py", "latest_release"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    1202-    ("retro.py", "fetch_host"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    1203-    ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,
    1204-    ("landing.py", "_git_env"): ["factory.git_env(env)"],
    1205-}
    1206-# The wrappers that take a caller's overrides and hand them to `git_env()`.
    1207-GIT_FORWARDERS = {"_git_env", "_go_on", "_git_run", "_rebase_settling"}

### Call 321

Command:
    grep -n "^def _git_run" -A25 plugins/factory/scripts/landing.py; grep -n "^def _git_call\|^def _git_z\|^def _git(" -A6 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    768-    """Every git command the factory reads through: its exit and stdout, run in `root`, UTF-8,
    769-    no shell; -1 and nothing when git is absent. While `git_memo()` is open, a `keep` command's
    770-    answer is kept under `(root, kind, args)` (`kind` is `text` for `_git()`, `z` for `_git_z()`,
    771-    so neither's reading reaches the other's, 246), a failure kept as one; a `write` empties
    772-    the memo before it runs. With no memo open, git runs every time; and on any thread but the
    773-    main one a read is neither served from the memo nor kept in it, though a write still empties
    --
    796:def _git(root: Path, *args: str) -> str | None:
    797-    """stdout of a git command run in `root`, or None if git is absent or the command fails."""
    798-    code, out = _git_call(root, args, "text")
    799-    return out.strip() if code == 0 else None
    800-
    801-
    802:def _git_z(root: Path, *args: str) -> list[str] | None:
    803-    """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
    804-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    805-    is absent or the command fails."""
    806-    code, out = _git_call(root, args, "z")
    807-    return [f for f in out.split("\0") if f] if code == 0 else None
    808-

### Call 322

Command:
    grep -n "^GIT_PASSED" -A30 tests/test_modules.py; sed -n 1120,1175p tests/test_modules.py
Exit: 0
Output:
                    environ.append(where)
            tree = _tree(path)
            for top in tree.body:
                for fn in top.body if isinstance(top, ast.ClassDef) else [top]:
                    for node in ast.walk(fn):
                        if _git_argv(node) and (node.lineno, node.col_offset) not in argvs:
                            stray.append(f"{path.name}:{node.lineno}")
                        if isinstance(node, ast.Constant) and node.value == "--no-verify":
                            skips.append((path.name, getattr(fn, "name", "<module>")))
        assert not wrong, f"these start git without git_env(): {wrong}"
        assert not environ, f"these give git os.environ: {environ}"
        assert not stray, f"a git argv not run where it is written: {stray}"
        assert exempt == GIT_EXEMPT, exempt
        assert found >= GIT_CHILDREN_FLOOR, f"only {found} git children found"
        assert skips == [("sdlc.py", "cmd_resolve")] * 2, skips


    # 333 R4: what each git call sets over `git_env()`, by the function that sets it: every dict
    # literal holding a `GIT_*` key, as written, so a value dropped, changed or spread over
    # `os.environ` again changes the text; and every `git_env(...)` given anything, so an override

### Call 323

Command:
    grep -n "^def _fetch_notes" -A25 scripts/sdlc.py | grep -n "git_env\|subprocess\|forget" ; grep -n "^def _git_forget" -A5 plugins/factory/scripts/factory.py; grep -n "def _forgets" -A10 tests/test_git_reads.py
Exit: 0
Output:
    9:9374-    made = subprocess.run(
    11:9376-        capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    12:9377-        env=git_env({"GIT_TERMINAL_PROMPT": "0"}),
    756:def _git_forget() -> None:
    757-    """Empty the open memo, if one is: a command it can't see into may have moved a ref. Called
    758-    by `_git_call()` before a write, `_sdlc()`, `_run_check()` before a host's command,
    759-    `cmd_gate()` once its slot is taken, and `landing._git_run()` before a write (326); and
    760-    (385) before every child process the scripts start, again once a `Popen` child has ended,
    761-    by `_try_lock()` on each lock it takes, and after every sleep, so another process's move
    243:def _forgets(calls: set[str]) -> bool:
    244-    return bool(calls & FORGETS)
    245-
    246-
    247-def _is_call(node: ast.AST, names: set[str]) -> bool:
    248-    return isinstance(node, ast.Call) and ast.unparse(node.func) in names
    249-
    250-
    251-def _unfollowed(names: set[str]) -> list[str]:
    252-    """Each call to one of `names` in the factory's scripts that is not a statement of its own
    253-    with a `_git_forget()` statement right after it in the same block, as `file:line`."""

### Call 324

Command:
    sed -n 1168,1176p tests/test_modules.py; grep -n "^LANDING_NAMES" -A40 tests/test_modules.py | head -50
Exit: 0
Output:
    153-    "train_record",
    154-    "train_running",
    155-    "TRAIN_STATE",
    156-    "TRAIN_RUN_LOCK",
    157-    "TRAIN_CANCEL",
    158-    "TRAIN_RUN_ENV",
    159-    "TRAIN_STEPS",
    160-    "RUN_STEPS",
    161-    "RUN_UNDER_WAY",
    162-    "RUN_EJECTS",
    163-    "RUN_STOPS",
    164-    "RERUN",
    165-    "PUT_BACK",
    166-    "run_lock",
    167-    "_run_env",
    168-    "_run_one",
    169-    "_run_group",
    170-    "_run_plan",
    171-    "_run_end",
    172-    "_run_loop",

### Call 325

Command:
    sed -n 172,260p tests/test_modules.py
Exit: 0
Output:
    }  # fmt: skip

    # 293 R1: the park (the host's busy answer, the record and its two moves) and readiness.
    PARKING_NAMES = {
        "_park", "busy_of", "busy_line", "park_fields", "park_text", "read_park", "capped_park",
        "park_now", "_gate_busy", "cmd_park",
        "cmd_ready", "ready",
    }  # fmt: skip

    # 338 R1: what a change waits on, the overlap measure, the hold's record and question, and its
    # release and command.
    HOLDING_NAMES = {
        "waits_on", "dep_states", "_change_trees", "change_texts",
        "named_paths", "named_symbols", "symbol_spans", "_md_spans", "_string_after", "_code_spans",
        "_hunks", "overlap_of", "_names_span", "_tracked",
        "held", "held_record", "held_approves", "held_question", "wait_text", "_measure_text",
        "wait_lines",
        "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
        "set_depends", "_id_key",
    }  # fmt: skip

### Call 326

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_git_reads.py 2>&1 | tail -20
Exit: 0
Output:
            module_functions = set(_functions(module_tree))
            stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
            assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
            called_by_module = _reached(module_tree, binding)
            called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
            should_move = []
            for name, node in _functions(script_tree).items():
                if name not in called_by_module or name in called_beside:
                    continue
                rest = [n for n in script_tree.body if n is not node]
                if not any(name in _named(n) for n in rest):
                    should_move.append(name)
    >       assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    E       AssertionError: only landing.py calls these; they should move: ['patch_snapshot']
    E       assert not ['patch_snapshot']

    tests/test_modules.py:775: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    1 failed, 172 passed in 28.53s

### Call 327

Command:
    grep -n "^def patch_snapshot" -A26 plugins/factory/scripts/factory.py; grep -n "patch_snapshot" plugins/factory/scripts/*.py tests/*.py scripts/*.py
Exit: 0
Output:
    1839-            return read_snapshot_file(path)
    1840-    return None
    1841-
    1842-
    1843-def read_snapshot_file(path: Path) -> dict[str, str] | None:
    1844-    """A snapshot file as path → hash, or None when there is none."""
    1845-    if not path.is_file():
    1846-        return None
    1847-    found = {}
    1848-    for line in path.read_text(encoding="utf-8").splitlines():
    1849-        digest, sep, name = line.partition("  ")
    1850-        if sep and name:
    1851-            found[name] = digest
    1852-    return found
    1853-
    1854-
    1855-def reworked(folder: Path, n: int) -> list[str] | None:
    plugins/factory/scripts/factory.py:1829:def patch_snapshot(root: Path, folder: Path, reviewed: bool = False) -> dict[str, str] | None:
    plugins/factory/scripts/landing.py:859:    snap = factory.patch_snapshot(root, folder, reviewed=True) or snap
    plugins/factory/scripts/landing.py:2402:    if (patched := factory.patch_snapshot(root, folder)) is not None:

### Call 328

Command:
    awk 'NR<859 && /^def /{l=NR": "$0} END{}; NR==858{print l}' plugins/factory/scripts/landing.py
Exit: 0
Output:
    847: def land_unreviewed(root: Path, folder: Path, cfg: dict) -> list[str] | None:

### Call 329

Command:
    sed -i '' 's/factory\.patch_snapshot(/patch_snapshot(/g' plugins/factory/scripts/landing.py 2>/dev/null; grep -n "patch_snapshot" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:847:def patch_snapshot(root: Path, folder: Path, reviewed: bool = False) -> dict[str, str] | None:
    plugins/factory/scripts/landing.py:873:    snap = patch_snapshot(root, folder, reviewed=True) or snap
    plugins/factory/scripts/landing.py:2416:    if (patched := patch_snapshot(root, folder)) is not None:
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 330

Command:
    git status --short --untracked-files=all | grep -v "^ M\|^ D" ; uv run --group dev ruff check plugins/factory/scripts/ && uv run --group dev ruff format --check plugins/factory/scripts/
Exit: 0
Output:
    ?? .sdlc/work/456-answers-built-before-landing/runs/builder.sessions
    ?? .sdlc/work/456-answers-built-before-landing/runs/costs.jsonl
    ?? .sdlc/work/456-answers-built-before-landing/runs/machine-use.jsonl
    ?? .sdlc/work/456-answers-built-before-landing/runs/machine-waits.jsonl
    ?? .sdlc/work/456-answers-built-before-landing/runs/owed.md
    ?? .sdlc/work/456-answers-built-before-landing/runs/session-start.jsonl
    ?? .sdlc/work/456-answers-built-before-landing/runs/spec-draft.md
    ?? .sdlc/work/456-answers-built-before-landing/runs/spec-questions.md
    ?? .sdlc/work/456-answers-built-before-landing/runs/spec-writer.sessions
    ?? .sdlc/work/456-answers-built-before-landing/spec.md
    ?? plugins/factory/prompts/patch-review.md
    ?? plugins/factory/prompts/patch.md
    ?? tests/prompts/patch-fix.txt
    ?? tests/prompts/patch-mend-builder.txt
    ?? tests/prompts/patch-mend-verdict.txt
    ?? tests/prompts/patch-review.txt
    ?? tests/prompts/patch.txt
    ?? tests/test_patch_round.py
    All checks passed!
    7 files already formatted

### Call 331

Command:
    sed -n 318,335p tests/test_factory_docs.py; grep -n '^| `' plugins/factory/README.md | grep -n "stop\|done" ; grep -n "patch steps" plugins/factory/README.md
Exit: 0
Output:
        [row] = [line for line in lines if line.startswith("| `stop` |")]
        at = next(i for i, line in enumerate(lines) if line.strip().startswith("runs/stopped.md"))
        record = " ".join(lines[at : at + 3])
        assert [w for w in factory.WAYS if f"`{w}`" not in row] == [], row
        assert [w for w in factory.WAYS if w not in record] == [], record


    # ---------------------------------------------------------------- a person's direction (273)


    def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
    3:674:| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop` | `AGENT_TIMEOUT`, twice a round |
    13:684:| `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    17:688:| `done` | `test` | nothing: the run has handed the change back | terminal |
    18:689:| `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your re
    21:728:| `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    24:731:| `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot | terminal |
    25:732:| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for, a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, or a record the script didn't write; written as `build
    722:<!-- patch steps -->
    734:<!-- patch steps -->

### Call 332

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_docs.py::test_the_readme_names_every_way tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_factory_loop.py::test_a_blocking_reraise_resumes_the_builder_with_the_answer tests/test_factory_seed.py::test_seed_start_takes_model_fable_as_start_does 2>&1 | grep -E "^E |passed|failed" | head -40
Exit: 0
Output:
    E       AssertionError: assert {'reviewers':...els': {}, ...} == {'reviewers':...els': {}, ...}
    E
    E         Omitting 12 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'patch': {'review_lines': 200}}
    E         Use -v to get more diff
    E       AssertionError: assert 'D1 is decided in decisions.md: 50. Build on it; never raise it again.' in 'D1 is decided in decisions.md: 50. Build on it; never raise it again, and once the code follows it, say so in your re...de/worktrees/
    E       AssertionError: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'for': 'build', 'tier': 1, ...}
    E       assert 1 == 0
    3 failed, 1 passed in 39.41s

### Call 333

Command:
    grep -n "def test_config_defaults_and_its_warnings" -A40 tests/test_factory_loop.py | grep -n "light\|ui\|==\|{" | head -20; grep -n "Build on it; never raise it again\.\"" tests/test_factory_loop.py
Exit: 0
Output:
    4:60-    assert cfg == {
    7:63-        "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
    8:64-        "models": {},
    11:67-        "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},
    12:68-        "ui": factory.DEFAULTS["ui"],
    14:70-        "machine": {"slots": 8, "gate_jobs": 1, "gate_weight": 6},
    15:71-        "park": {"exit": None, "deadline": 60, "retry": 5},
    16:72-        "evidence": {"redact": []},
    18:74-    assert warnings == []
    21:77-        'reviewers = ["code", "secruity"]\nrounds = 9\nloops = 1\n'
    22:78-        '[models]\nbuilder = "sonnet"\ndesigner = "opus"\n',
    26:82-    assert cfg["reviewers"] == ["code"] and cfg["rounds"] == 3
    27:83-    assert cfg["models"] == {}, "[models] is the base branch's, and there is none"
    28:84-    assert any("unknown reviewer 'secruity'" in w for w in warnings)
    40:96-    assert cfg["evidence"] == {"redact": []} and factory.evidence_redact(root) == ()
    2447:    assert "D1 is decided in decisions.md: 50. Build on it; never raise it again." in seen[-1]

### Call 334

Command:
    sed -n 70,74p tests/test_factory_loop.py; sed -n 2440,2450p tests/test_factory_loop.py
Exit: 0
Output:
            "machine": {"slots": 8, "gate_jobs": 1, "gate_weight": 6},
            "park": {"exit": None, "deadline": 60, "retry": 5},
            "evidence": {"redact": []},
        }
        assert warnings == []
        assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}] and out["pending"] == []
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("direct", 2), out
        assert out["again"] == [{"id": "D1", "answer": "50"}]
        seen = _session(root, monkeypatch, reply=REASKED.replace("at 50?", "at fifty?"))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
        assert code == 0 and out["directed"] == ["D1"], out
        assert "D1 is decided in decisions.md: 50. Build on it; never raise it again." in seen[-1]
        _, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert out["added"] == [] and out["pending"] == []
        assert _verdicts(root, capsys)["next"] == "gate", "a third raise moves the run on"

### Call 335

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py::test_seed_start_takes_model_fable_as_start_does 2>&1 | grep -E "refusals|^E " | head -10
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'for': 'build', 'tier': 1, ...}
    E       assert 1 == 0

### Call 336

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py::test_seed_start_takes_model_fable_as_start_does -vv 2>&1 | grep -o "'refusals': \[[^]]*\]\|KeyError.*\|Error:.*" | head; grep -n "def fable_refusals" -A30 plugins/factory/scripts/factory.py | grep -n "patch\|start\[\|start.get" 
Exit: 0
Output:
    Error: {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'for': 'build', 'tier': 1, ...}
    3:5746-    gate, or a next builder session that would be resumed, not new: a patch round's always is
    11:5754-    if stage == "build" or start.get("upgraded") or start.get(REASK) or start.get("patch"):

### Call 337

Command:
    grep -n "def test_seed_start_takes_model_fable_as_start_does" -A25 tests/test_factory_seed.py
Exit: 0
Output:
    640-    assert (out["fable"]["chosen"], out["fable"]["round"]) == (True, 1)
    641-    assert out["models_at"]["full"]["builder"] == "fable"
    642-    assert out["efforts_at"]["light"]["builder"] == "high"
    643-    assert f"the builder on Fable ({factory.FABLE_SPEND})" in out["question"]
    644-    assert f"Fable: builder; {factory.FABLE_SPEND}" in out["preview"].splitlines()
    645-    assert out["fable"]["preview"] == out["preview"]
    646-    assert not (folder / factory.FABLE_RECORD).exists()
    647-    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    648-    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build", "fable")
    649-    assert code == 1 and any("autopilot" in r for r in out["refusals"]), out
    650-
    651-
    652-@needs_uv
    653-def test_seed_start_writes_only_shown(tmp_path, capsys) -> None:
    654-    """R5: `start` in the seed form writes only `shown`, the hashes of what it showed; R4: its
    655-    JSON holds the run's fields, the seed's, and the question and preview the script words."""
    656-    root, folder = _seeded(tmp_path, capsys)
    657-    (folder / "runs").mkdir()
    658-    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    659-    assert code == 1 and "--task spec" in out["refusals"][0], "a Tier 2 needs its spec draft"

### Call 338

Command:
    cat > /tmp/seedprobe.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py::test_seed_start_takes_model_fable_as_start_does --showlocals 2>&1 | grep -E "^out |refusals" | head -5; grep -n "def cmd_seed_start" -A60 plugins/factory/scripts/factory.py | grep -n "fable_refusals\|_start_out\|patch" | head
Exit: 0
Output:
    out        = {'seed': '2026-12-04-34', 'folder': '.sdlc/reports/seeds/2026-12-04-34', 'for': 'build', 'tier': 1, ...}
    51:13628-        refusals += fable_refusals(main, purpose, None, out)

### Call 339

Command:
    sed -n 13600,13640p plugins/factory/scripts/factory.py; sed -n 5742,5760p plugins/factory/scripts/factory.py
Exit: 0
Output:
            _seed_items(main) if not refusals and not why else ([], None, None, {})
        )


    def fable_refusals(root: Path, purpose: str, stage: str | None, start: dict) -> list[str]:
        """Why `--model fable` can't name Fable for this run (454 R8): autopilot's run, a spec's
        gate, or a next builder session that would be resumed, not new: a patch round's always is
        (456 R9)."""
        out = []
        if autopilot_running(root):
            out.append("autopilot never runs a session on Fable: only the person's word puts one there")
        if purpose != "build":
            out.append(f"--model fable is for --for build: the builder alone runs on Fable, not a "
                       f"{purpose}")  # fmt: skip
        if stage == "build" or start.get("upgraded") or start.get(REASK) or start.get("patch"):
            out.append(
                "the run's next builder session would be resumed, not new: Fable starts only with a "
                "new session"
            )
        return out

### Call 340

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py::test_seed_start_takes_model_fable_as_start_does -vv 2>&1 | grep -o "'refusals': \[[^]]*\]" | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 341

Command:
    cat > /tmp/probe_seed_test.py <<'EOF'
    import sys, json
    sys.path.insert(0, "tests")
    import pytest
    from pathlib import Path
    import test_factory_seed as t
    def test_probe(tmp_path, capsys, monkeypatch):
        root, folder = t._seeded(tmp_path, capsys, tier=1)
        code, out = t._run(capsys, t.factory.cmd_seed_start, root, t.IDEA, "build", "fable")
        print("REFUSALS", json.dumps(out.get("refusals")))
        assert code == 0
    EOF
    cp /tmp/probe_seed_test.py tests/test_zz_probe_tmp.py && uv run --group dev pytest -q -p no:randomly -s tests/test_zz_probe_tmp.py 2>&1 | grep REFUSALS; rm -f tests/test_zz_probe_tmp.py
Exit: 0
Output:
    REFUSALS ["the run's next builder session would be resumed, not new: Fable starts only with a new session"]
            print("REFUSALS", json.dumps(out.get("refusals")))

### Call 342

Command:
    grep -n "def _start_out" -A40 plugins/factory/scripts/factory.py | grep -n "\*\*cfg\|\"patch\"\] = None\|out\[\"patch\"\]" 
Exit: 0
Output:
    10:2532-    out.update(head=_git(root, "rev-parse", "--short", "HEAD"), **cfg, max_runs=max_runs(cfg))
    14:2536-    out["patch"] = None
    41:2563-    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}

### Call 343

Command:
    sed -n 2533,2538p plugins/factory/scripts/factory.py
Exit: 0
Output:
        out.update(behind_base(root), warnings=warnings, refusals=[], question=None, preview=None)
        out["instructions"] = []
        out["fable"] = None
        out["patch"] = None
        # A `claude` newer than the one whose rule matching was rechecked, as the last per-command
        # session found it (425): said once, never a refusal.

### Call 344

Command:
    grep -rn "patch_snapshot" tests/ | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 345

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py tests/test_factory_loop.py tests/test_factory_docs.py tests/test_modules.py tests/test_git_reads.py tests/test_patch_round.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 60%]
    ........................................................................ [ 75%]
    ........................................................................ [ 90%]
    .............................................                            [100%]
    477 passed in 177.04s (0:02:57)

### Call 346

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_factory_loop.py:2449:12
         |
    2448 |     # 456 R8: and the builder is asked to say it built it.
         -     assert "D1 is decided in decisions.md: 50. Build on it; never raise it again, and once" in (
         -         seen[-1]
    2449 +     assert (
    2450 +         "D1 is decided in decisions.md: 50. Build on it; never raise it again, and once"
    2451 +         in (seen[-1])
    2452 |     )
         |

    1 file would be reformatted, 426 files already formatted

### Call 347

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    427 files already formatted

### Call 348

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 456
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/456-answers-built-before-landing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 349

Command:
    uv run --group dev pytest -q tests/test_patch_round.py tests/test_skills.py tests/test_prompts.py tests/test_retro.py::test_landing_asks_from_history_still_count tests/test_autopilot.py::test_autopilot_never_runs_a_patch_round tests/test_autopilot.py::test_a_retired_risk_weight_is_a_warning
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 31%]
    ........................................................................ [ 41%]
    ........................................................................ [ 52%]
    ........................................................................ [ 62%]
    ........................................................................ [ 73%]
    ........................................................................ [ 83%]
    ........................................................................ [ 93%]
    ..........................................                               [100%]
    690 passed in 14.65s

### Call 350

Command:
    uv run --group dev pytest -q tests/test_land.py::test_an_unreviewed_patch_is_unreviewed_at_the_landing tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_train.py::test_a_train_holding_an_unmade_fix_stops_and_carries_it tests/test_board.py::test_the_card_names_its_unbuilt_answers tests/test_board.py::test_a_landing_record_naming_fix_is_not_in_flight tests/test_modules.py tests/test_git_reads.py tests/test_factory_docs.py::test_the_readme_names_every_way tests/test_factory_seed.py::test_seed_start_takes_model_fable_as_start_does
Exit: 0
Output:
    ........................................................................ [ 39%]
    ........................................................................ [ 78%]
    ........................................                                 [100%]
    184 passed in 44.01s

### Call 351

Command:
    grep -n "def cmd_status" -A80 scripts/sdlc.py | grep -n "needs_of\|\"needs\"\|json" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 352

Command:
    grep -n "needs_of(" scripts/sdlc.py scripts/board.py | head; grep -n '"needs"' scripts/sdlc.py | head -5
Exit: 0
Output:
    scripts/sdlc.py:4887:    record clears the approver's `gate` reasons while it is current (`needs_of()`)."""
    scripts/sdlc.py:7548:def needs_of(rec: dict) -> list[str]:
    scripts/sdlc.py:7714:    `needs_of()` allows only with a ledger line or a reason, every line ticked, every gate reason
    scripts/sdlc.py:7719:        rec.get("stage") == "test" and rec.get("decision") == "ESCALATE" and not needs_of(unshipped)
    scripts/sdlc.py:7731:    that won't read, at any stage, or anything `needs_of()` names (a stop or a blocking decision
    scripts/sdlc.py:14105:        # What it needs from the person, by the rules the board reads (`needs_of()`); a factory
    scripts/sdlc.py:14136:        rec["needs"], rec["answered"] = needs_of(reading), answered(reading)
    scripts/sdlc.py:14144:        # `shipped`, `needs_of()` reads only `problems`, `land_stop` and `loop_idle` (with `id`): a
    scripts/sdlc.py:14154:        rec["needs"] = needs_of(reading)
    scripts/board.py:180:        # you, never a change, so it enters neither `column()` nor `needs_of()`.
    7705:    needs = rec.get("needs") or []
    7746:    if entry["problems"] or entry.get("needs"):
    13774:    if not mark and rec.get("behind") and not rec.get("needs"):
    13990:        needs = ", ".join(rec.get("needs") or []) or f"stage {rec.get('stage') or '?'}"
    14136:        rec["needs"], rec["answered"] = needs_of(reading), answered(reading)

### Call 353

Command:
    grep -n "work\|exclude\|SKIP\|ls-files" tests/test_nothing_local.py | head -20
Exit: 0
Output:
    6:have. The author's own workspace slips in the same way: a clone's path in a command,
    23:# A change cited by its folder number with no slug, `work/<046>`, is how a project's history gets
    24:# quoted; `work/001-x` is an example path and stays fine. A home directory path says how the
    28:    r"\bwork/\d{3,}\b(?!-)",
    35:# A change's worktree is a second copy of the repo: scanned from the main checkout, it would report
    36:# every line twice, and a change's work in progress as though it had landed.
    37:WORKTREES = (".claude", "worktrees")
    41:    """The main checkout, which holds the local file: it's gitignored, so a change's worktree,
    68:    patterns, and not the change worktrees."""
    70:        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
    115:def test_a_citation_in_a_change_worktree_is_not_read_but_one_in_work_is(tmp_path: Path) -> None:
    117:    copy = tmp_path / ".claude" / "worktrees" / "001-x" / "README.md"
    119:    copy.write_text("Moved here by work/<046>.\n", encoding="utf-8")
    120:    (tmp_path / "work" / "001-x").mkdir(parents=True)
    121:    (tmp_path / "work" / "001-x" / "intent.md").write_text("See work/<046>.\n", encoding="utf-8")
    122:    assert forbidden(tmp_path) == ["work/001-x/intent.md:1: See work/<046>."]
    127:    (tmp_path / "README.md").write_text("Moved here by work/<046>.\nSee work/001-x/.\n")
    128:    assert forbidden(tmp_path) == ["README.md:1: Moved here by work/<046>."]

### Call 354

Command:
    git check-ignore -v .sdlc/work/456-answers-built-before-landing/build/round-1.md .sdlc/work/456-answers-built-before-landing/build/round-1.evidence.md; echo rc=$?; git log --all -S"projects-personal" --oneline -- .sdlc/work | head -3
Exit: 0
Output:
    rc=1
    2697bff6 Close 445-round-gates-skip-the-slow-scratch-repo-tests
    83cce350 Round gates skip the slow scratch-repo tests unless the round touches their code
    61fb6173 Close 435-flag-a-factory-change-idle-at-a-supervisor-step

