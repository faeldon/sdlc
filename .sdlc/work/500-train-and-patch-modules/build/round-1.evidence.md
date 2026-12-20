# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 76ac4fc4-20ff-4c57-8280-63825188a3b9
Task: build

### Call 1

Command:
    ls .sdlc/work/500-train-and-patch-modules && cat .sdlc/work/500-train-and-patch-modules/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    `plugins/factory/scripts/landing.py` was 5,385 lines at the last retrospective (up 1,075 over its
    window) and is 5,751 now. 27 of the window's changes touched it, and it is in 3 of the 9 changes
    with an attributed escape (104, 139, 456). It holds several subjects at once, and the two largest
    are not the landing itself:

    - the train: its state (`TRAIN_STATE`, `write_train()`, `train_live()`), `cmd_train()` and its
      `--begin`, `--eject` and `--stop`, the reading that names each step (`_train_reading()`), the
      tip's gate and build and their reuse (`train_gating()`, `reusable_gate()`, `build_due()`), and
      `train --run`'s loop under `TRAIN_RUN_LOCK` (`RUN_STEPS`, `_run_plan()`, `_run_steps()`), from
      about line 3347 to 5160, some 1,800 lines; and beside it `cmd_resolve()`, the rebase that
      stacks a change and replays a resolution (`_replay()`, `_rebase_settling()`), about 400 more;
    - the patch round's part of the landing: amending a patch round built since a change's commit
      into it (`patch_unamended()`, `patch_amended()`, `_patch_plan()`, `_amend_patch()`), about 125
      lines, while the patch round's own commands (`cmd_patch()`, `patch_verdicts()`,
      `patch_offer()` and their readers) live in `factory.py`, some 600 lines there.

    Every reviewer of a change to `landing.py` reads the whole file at full depth, since
    `[review] sensitive` names it, and a rule in the train is easy to miss beside the landing's
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/500-train-and-patch-modules/intent.md; ls -R .sdlc/work/500-train-and-patch-modules/runs; git status --short && git log --oneline -3
Exit: 0
Output:
    - ~~Does `cmd_resolve()` and its rebase go with the train, or stay in `landing.py`?~~ Resolved:
      it goes to `train.py` with its rebase helpers; it reads and writes the train's state, and its
      `--onto` is the train's `resolve` step (spec R2, Design).
    - ~~Does the patch round's module take its commands from `factory.py` too?~~ Resolved: yes, the
      commands and their own readers (spec R4); the record readers core's copies pin, `worktree_tree()`,
      `_patch_cfg()` and `_patch_command()` stay in `factory.py`, and the landing's amend commit stays in
      `landing.py` (spec R5, R8).
    - ~~What are the modules called?~~ Resolved: `train.py` and `patch_round.py` (spec R1).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/500-train-and-patch-modules/
    fd7f1961 Close 498-bare-number-citations-match
    0206993c Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record
    7562e9b4 Close 496-deploy-test-sigkill-on-windows

### Call 3

Command:
    cat .sdlc/work/500-train-and-patch-modules/spec.md .sdlc/work/500-train-and-patch-modules/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 4

Command:
    wc -l plugins/factory/scripts/*.py tests/test_modules.py && echo $SDLC_CPUS && grep -n "^def \|^class \|^[A-Z_]* = \|^[A-Z_]*: " plugins/factory/scripts/landing.py | wc -l
Exit: 0
Output:
        2073 plugins/factory/scripts/autopilot.py
        1698 plugins/factory/scripts/evidence.py
       14426 plugins/factory/scripts/factory.py
         886 plugins/factory/scripts/holding.py
        5751 plugins/factory/scripts/landing.py
        1328 plugins/factory/scripts/machine_pool.py
         446 plugins/factory/scripts/parking.py
         670 plugins/factory/scripts/run_state.py
        2876 tests/test_modules.py
       30154 total
    1
         281

### Call 5

Command:
    sed -n 1,140p plugins/factory/scripts/landing.py
Exit: 0
Output:
    )


    def _amend_plain(why: str, ident: str) -> str:
        """The plain line for a why `_amend_record()` gave (`AMEND_PLAIN`, else `AMEND_OTHER`)."""
        for start, plain in AMEND_PLAIN.items():
            if why.startswith(start):
                return plain.format(id=ident, rest=why.partition(": ")[2])
        return AMEND_OTHER.format(id=ident)


    # Git's words when another git process holds a lock it needs, `index.lock` most often (268): no
    # fault of the change's, so a train step that meets it is run again (`_run_retried()`), and a
    # landing that stops on it says so and is never ejected for it.
    GIT_LOCK_RE = re.compile(r"index\.lock|Another git process seems to be running")


    # How many times the loop runs a step that met git's lock, and the seconds it waits before each
    # try after the first: a few seconds in all, the length of another process's `git status`.
    LOCK_TRIES = 4

### Call 6

Command:
    grep -n "^def \|^class \|^[A-Za-z_][A-Za-z_0-9]* *[:=]\|^# \|^@" plugins/factory/scripts/landing.py
Exit: 0
Output:
    5193:# A train's resolution of a stack conflict (289 R4): `land-<n>`, then one line for each conflicted
    5194:# path, `<stage-2 id> <stage-3 id> <resolved blob id> <path>` (`-` for a side or a result that
    5195:# isn't there), the ids first so a path with a space reads. Vouched by the records ledger, kept in
    5196:# the change's pre-train commit by a gate's ejection, and replayed on its next stack while each
    5197:# path's sides are the same (`_replay()`).
    5198:LAND_RESOLUTION = Path("runs") / "land-resolution"
    5199:# The third line of `runs/land-resolved` when its round's resolution was replayed, for the
    5200:# landing review's prompt: no resolver wrote a report that round.
    5201:REPLAYED = "replayed"
    5204:# A symlink's mode in git's index: a replay never writes over a path that is one (298 R11).
    5205:SYMLINK_MODE = "120000"
    5208:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    5222:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    5242:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    5284:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
    5556:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    5578:def _land_verdicts_step(root: Path, ident: str, record: bool) -> int:
    5593:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    5715:def land_reviews(path: Path, roles: list[str]) -> dict[str, dict]:
    5734:def kept_at_landing(folder: Path) -> dict | None:

### Call 7

Command:
    grep -n "^def \|^[A-Z_]* = \|^PAIRS\|^@pytest" tests/test_modules.py | head -200
Exit: 0
Output:
    2390:def _unbound(source: str) -> str:
    2396:def test_preview_cut_is_a_pinned_copy() -> None:
    2403:def test_landed_tip_is_the_factorys() -> None:
    2425:@pytest.mark.parametrize("script", [SDLC_PY, FACTORY_PY], ids=["sdlc", "factory"])
    2426:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    2440:def test_the_evidence_clone_mark_is_the_factorys() -> None:
    2447:def _band_states() -> list[dict]:
    2470:@pytest.mark.parametrize("n", range(3))
    2471:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    2503:def test_autopilot_note_line_copy_matches(tmp_path) -> None:
    2522:def test_agents_md_names_every_state_write_and_factory_read() -> None:
    2544:RUN = "a" * 64
    2545:HELD_TEXTS = ["HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n", "HELD: 7\n", "SINCE: x\n", "",
    2553:@pytest.mark.portable
    2554:@pytest.mark.parametrize("text", HELD_TEXTS)
    2555:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    2571:@pytest.mark.portable
    2572:@pytest.mark.parametrize("text", HELD_TEXTS)
    2573:def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
    2585:@pytest.mark.portable

### Call 8

Command:
    sed -n 120,1060p tests/test_modules.py
Exit: 0
Output:
        "_run_loop",
        "_rebase_settling",
        "cmd_resolve",
        "cmd_land_verdicts",
        "land_verdict",
        # 185: the train's clearance of a change's acceptance checks, which `agent --task
        # land-checks` asks before it runs and hashes the file it files a judgement of.
        "checks_clearance",
        "checks_sha",
        # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
        "cmd_precheck",
        # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
        "_unlanded",
        # 456 R9, R10, R21: what the patch round reads of a landing: the kept lines it is offered, a
        # fix a landing from before it carried and that fix's words, and whether a change a train
        # put back still holds its landing commit.
        "kept_at_landing",
        "carried_fix",
    ...
    </persisted-output>

### Call 9

Command:
    sed -n 1,80p plugins/factory/scripts/autopilot.py | head -5; grep -n "_load_landing\|def _load_\|landing = \|_memo_commands\|class _Names" plugins/factory/scripts/factory.py | head -40; cat pyproject.toml | sed -n '/ruff/,$p'
Exit: 0
Output:
    package = false

    [tool.ruff]
    line-length = 100
    target-version = "py311"

    [tool.ruff.lint]
    select = ["E", "F", "I", "UP", "B", "SIM"]

    [tool.pytest.ini_options]
    testpaths = ["tests"]
    # The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    # reach is written down rather than implied.
    markers = [
      "portable: must pass on Windows too; the Windows CI job runs only these",
      "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
      "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
      "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
      "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    ]

### Call 10

Command:
    sed -n 135,160p plugins/factory/scripts/factory.py; sed -n 675,710p plugins/factory/scripts/factory.py; sed -n 14170,14300p plugins/factory/scripts/factory.py
Exit: 0
Output:
    autopilot = _load_autopilot()


    @command(
        "autopilot",
        "run the factory from seed to landing, unattended, within bounds",
        exclusive(
            arg("--preview", dest="mode", action="store_const", const="preview"),
            arg("--begin", dest="mode", action="store_const", const="begin"),
            arg("--run", dest="mode", action="store_const", const="run"),
            arg("--cancel", dest="mode", action="store_const", const="cancel"),
            arg("--summary", dest="mode", action="store_const", const="summary"),
            required=True,
        ),
        arg("--seeds", nargs="+", metavar="ID", help="only these seeds"),
        arg("--themes", nargs="+", metavar="THEME", help="only seeds of these themes"),
        arg("--usd", type=float, help="the dollar cap"),
        arg("--hours", type=float, help="the hours it may run"),
        arg("--level", type=int, choices=(1, 2), help="the highest tier it opens (default 2)"),

### Call 11

Command:
    grep -n "landing\.\|patch_" plugins/factory/scripts/autopilot.py plugins/factory/scripts/run_state.py plugins/factory/scripts/holding.py plugins/factory/scripts/parking.py plugins/factory/scripts/evidence.py plugins/factory/scripts/machine_pool.py | grep -v "^\s*#" | grep -o "factory\.\(landing\.\)\?[a-zA-Z_]*patch[a-zA-Z_]*\|factory\.landing\.[A-Za-z_]*" | sort | uniq -c
Exit: 0
Output:
       1 factory.landing._accept_state
       2 factory.landing._checks_now
       1 factory.landing.base_cleanup
       1 factory.landing.base_deploy
       1 factory.landing.deploy_said
       1 factory.landing.read_only_command
       1 factory.landing.RUN_UNDER_WAY
       2 factory.landing.SIGNAL_KINDS
       1 factory.landing.train_running

### Call 12

Command:
    mkdir -p /tmp/b500 && cd <path-to-clone>/.claude/worktrees/500-train-and-patch-modules && grep -n "^def \|^[A-Z_]* = \|^@" plugins/factory/scripts/factory.py | grep -in "patch" ; grep -n "\btrain\b *[:=]\|for train\b\|(train :=" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    737:8223:def patch_reviews(folder: Path, k: int, roles: list[str]) -> dict[str, dict]:
    738:8240:def patch_kept(root: Path, folder: Path, asks: dict[int, dict]) -> list[str]:
    740:8273:def patch_offer(root: Path, folder: Path, stage: str | None) -> tuple[dict | None, str | None]:
    741:8329:def patch_question(name: str, patch: dict, check: str | None) -> str:
    742:8357:def patch_preview(name: str, patch: dict, check: str | None) -> str:
    744:8385:def cmd_patch(root: Path, ident: str, words: str | None) -> int:
    746:8444:def cli_patch(root: Path, args) -> int:
    747:8448:def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    748:8537:def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    750:8565:def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    752:8588:def cli_patch_verdicts(root: Path, args) -> int:
    753:8592:def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    807:8867:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")
    961:11574:IMPACTS = ("major", "minor", "patch", "none")
    962:11575:IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(major|minor|patch|none)\b")
    4824:    train = next((m for m in map(TRAIN_RE.match, lines) if m), None)
    4867:    if train := out.get("train"):
    4900:    train = read_train(root)
    11546:# `/sdlc-factory:land` lands a batch of ready changes as a train: each one shipped and committed,
    14349:    "the landing train: what it does next",

### Call 13

Command:
    sed -n 8060,8130p plugins/factory/scripts/factory.py; sed -n 8370,8450p plugins/factory/scripts/factory.py; sed -n 8560,8640p plugins/factory/scripts/factory.py
Exit: 0
Output:
                told.append(prompt_part("patch", "answers", answers=answers + "\n"))
            if ask["kept"]:
                kept = "".join(f"\n{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"])
                told.append(prompt_part("patch", "kept", kept=kept + "\n"))
            for d in ask["directions"]:
                if (words := read_patch_words(folder, d)) is not None:
                    told.append(prompt_part("patch", "direction", id=d, words=words))
            prompt = " ".join(told)
            if versions := approved_versions(folder):
                prompt += "\n\n" + prompt_part("common", "versions", versions=versions)
            return f"{prompt}\n\n{check_line(folder)}", report, False
        if task == "patch-fix":
            told = prompt_part("patch", "fix", round=k, rel=rel)
            return f"{told}\n\n{check_line(folder)}", report, True
        if task == "patch-review":
            _, paths = _patch_diff(root, ask["base"])
            listed = ", ".join(paths or []) or "none"
            told = prompt_part("patch-review", "main", round=k, base=ask["base"], paths=listed)
            return head + told, where / f"{role}.md", False
        reply = report if role == "builder" else where / f"{role}.md"

### Call 14

Command:
    cd /tmp/b500 && python3 analyse.py <path-to-clone>/.claude/worktrees/500-train-and-patch-modules
Exit: 75
Output:
    500-train-and-patch-modules: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 15

Command:
    cd /tmp/b500 && python3 analyse.py <path-to-clone>/.claude/worktrees/500-train-and-patch-modules
Exit: 1
Output:
    Traceback (most recent call last):
      File "/private/tmp/b500/analyse.py", line 124, in <module>
        main()
      File "/private/tmp/b500/analyse.py", line 75, in main
        segs, names, users = uses(land_src)
      File "/private/tmp/b500/analyse.py", line 62, in uses
        tree, segs = segments(src)
      File "/tmp/b500/astutil.py", line 19, in segments
        out.append((start, node.end_lineno, defined(node), node))
      File "/tmp/b500/astutil.py", line 25, in defined
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
    TypeError: unsupported operand type(s) for |: 'type' and 'type'

### Call 16

Command:
    uv run --group dev python /tmp/b500/analyse.py "$PWD"
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 22ms
    train names not in landing: []
    helpers that follow the train: ['_back_to', '_bring_up_behind', '_carry_fix', '_change_checkouts', '_clearance_now', '_fix_of', '_forged_reason', '_fresh_round', '_gate_reused', '_log_train', '_matching_attempt', '_met_lock', '_named_gate',
    landing names the train reaches: ['GIT_LOCK_RE', 'LAND_FIX_CARRIED', 'LOCK_TRIES', 'LOCK_WAIT', 'REUSED_GATE_RE', 'REUSED_RE', 'ROUND_GATE_RE', 'SED_BACKUPS', 'SYMLINK_MODE', 'UNMADE_FIX', 'UNMERGED', '_amend_plain', '_amend_record', '_behi
    train names the landing reaches: ['_train_fail', '_train_took_part', 'build_due', 'train_live', 'train_names', 'train_record', 'write_train']
    !! landing reaches unnamed train functions: []
    factory reaches landing.: ['REPLAYED', 'TRAIN_RUN_ENV', '_landing_commit', '_unlanded', 'carried_fix', 'checks_clearance', 'checks_sha', 'cmd_land', 'cmd_land_check', 'cmd_land_close', 'cmd_land_verdicts', 'cmd_precheck', 'cmd_resolve', 'cm
    factory reaches moved: ['REPLAYED', 'TRAIN_RUN_ENV', '_landing_commit', 'cmd_resolve', 'cmd_train', 'land_rest_for', 'leak_lines', 'reusable_gate', 'train_gating', 'train_live', 'train_names', 'train_path']
    siblings reach: {'_checks_now': {'autopilot.py'}, 'train_running': {'autopilot.py'}, 'SIGNAL_KINDS': {'autopilot.py'}, 'base_deploy': {'autopilot.py'}, 'base_cleanup': {'autopilot.py'}, 'RUN_UNDER_WAY': {'autopilot.py'}, 'read_only_command'

### Call 17

Command:
    cat > /tmp/b500/users.py <<'EOF'
    import sys
    sys.path.insert(0, "/tmp/b500")
    from analyse_lib import *
    EOF
    sed -n '/^def uses/,/^def main/p' /tmp/b500/analyse.py | head -n -1 > /tmp/b500/uses_fn.py
    cat > /tmp/b500/users.py <<'EOF'
    import ast, sys
    sys.path.insert(0, "/tmp/b500")
    from astutil import global_refs, read, segments
    exec(open("/tmp/b500/uses_fn.py").read())
    segs, names, users = uses(read(sys.argv[1]))
    for n in sys.argv[2:]:
        print(n, sorted(users.get(n, ["<undefined>"])))
    EOF
    uv run --group dev python /tmp/b500/users.py plugins/factory/scripts/landing.py GIT_LOCK_RE LOCK_TRIES LOCK_WAIT LOCK_PLAIN REUSED_GATE_RE REUSED_RE ROUND_GATE_RE SED_BACKUPS SYMLINK_MODE UNMADE_FIX UNMERGED LAND_FIX_CARRIED _behind_base _checks_now _land_readiness _train_cleared _write_train_record _z_listing open_findings read_impact drop_entries _fresh_round _stray _staged _replayed _neither_side _sed_backups ENTRIES RETIRE_RE persons_impact
Exit: 1
Output:
    head: illegal line count -- -1
    Traceback (most recent call last):
      File "/tmp/b500/users.py", line 5, in <module>
        segs, names, users = uses(read(sys.argv[1]))
                             ^^^^
    NameError: name 'uses' is not defined

### Call 18

Command:
    sed -n '/^def uses/,/^    return segs, names, users/p' /tmp/b500/analyse.py > /tmp/b500/uses_fn.py && uv run --group dev python /tmp/b500/users.py plugins/factory/scripts/landing.py GIT_LOCK_RE LOCK_TRIES LOCK_WAIT LOCK_PLAIN REUSED_GATE_RE REUSED_RE ROUND_GATE_RE SED_BACKUPS SYMLINK_MODE UNMADE_FIX UNMERGED LAND_FIX_CARRIED _behind_base _checks_now _land_readiness _train_cleared _write_train_record _z_listing open_findings read_impact drop_entries _fresh_round _stray _staged _replayed _neither_side _sed_backups ENTRIES RETIRE_RE persons_impact
Exit: 0
Output:
    UNMERGED ['UNMERGED', '_stray']
    LAND_FIX_CARRIED ['LAND_FIX_CARRIED', '_carry_fix', 'carried_fix']
    _behind_base ['_bring_up_behind', 'cmd_land_check']
    _checks_now ['_train_begin', 'checks_clearance', 'cmd_precheck']
    _land_readiness ['_land_step', '_train_reading']
    _train_cleared ['_land_step', 'cmd_resolve']
    _write_train_record ['_land_close_step', '_train_eject']
    _z_listing ['_behind_base', '_replayed', '_staged', 'register_only']
    open_findings ['_train_begin', 'land_parts']
    read_impact ['_land_readiness', '_persons_impacts', 'cmd_land_check', 'land_signals']
    drop_entries ['cmd_resolve']
    _fresh_round ['_train_reading', 'cmd_resolve']
    _stray ['cmd_resolve']
    _staged ['cmd_resolve']
    _replayed ['cmd_resolve']
    _neither_side ['cmd_resolve']
    _sed_backups ['cmd_resolve']
    ENTRIES ['ENTRIES', '_dispose', '_land_step', 'held_text', 'retire_nits']
    RETIRE_RE ['RETIRE_RE', 'retire_nits', 'retired_ids']
    persons_impact ['_land_readiness']

### Call 19

Command:
    sed -n 128,146p plugins/factory/scripts/landing.py; awk 'NR>=3320 && NR<=5560 && /"commit"|_land_commit|_amend_patch|"ship"|"close"|subprocess/ {print NR": "$0}' plugins/factory/scripts/landing.py; awk '(NR>=2240 && NR<=2250) || (NR>=2725 && NR<=2795) || (NR>=1790 && NR<=1816) {print NR": "$0}' plugins/factory/scripts/landing.py
Exit: 0
Output:
    2776: def _sed_backups(stray: list[str], files: list[str], entries: list[tuple[str, str]]) -> list[str]:
    2777:     """The `stray` paths that are an in-place sed's backup of one of `files`: untracked in
    2778:     `entries` (`_status_entries()`, read once by `--continue`), named as the file with a
    2779:     `SED_BACKUPS` suffix."""
    2780:     untracked = {p for xy, p in entries if xy == "??"}
    2781:     named = {f"{f}{suffix}" for f in files for suffix in SED_BACKUPS}
    2782:     return [p for p in stray if p in untracked and p in named]
    2783:
    2784:
    2785: def _neither_side(root: Path, path: str) -> bool:
    2786:     """Whether `path`'s text in `root` is neither `HEAD`'s nor `REBASE_HEAD`'s: a resolution
    2787:     changed it, whether it is staged or not. True when git can't hash it."""
    2788:     mine = factory._git(root, "hash-object", "--", path)
    2789:     sides = [factory._git(root, "rev-parse", "-q", "--verify", f"{rev}:{path}")
    2790:              for rev in ("HEAD", "REBASE_HEAD")]  # fmt: skip
    2791:     return mine is None or mine not in sides
    2792:
    2793:
    2794: def _amend_record(
    2795:     root: Path, folder: Path, also: list[str] = (), message: str | None = None

### Call 20

Command:
    cat > /tmp/b500/patch_an.py <<'EOF'
    import ast, sys
    from pathlib import Path
    sys.path.insert(0, "/tmp/b500")
    from astutil import global_refs, read, segments, attr2_refs, attr_refs
    exec(open("/tmp/b500/uses_fn.py").read())
    S = Path("plugins/factory/scripts")
    PATCH = {
        "cmd_patch", "patch_offer", "patch_question", "patch_preview", "patch_kept", "patch_reviews",
        "patch_fixes", "patch_mended", "patch_review_due", "patch_lines", "patch_build_id",
        "_patch_diff", "read_patch_words", "patch_verdicts", "_record_patch_end",
        "cmd_patch_verdicts", "_patch_task",
    }
    STAYS = {"patch_path", "patch_rounds", "read_patch_ask", "patch_asks", "patch_state", "done_patches",
             "worktree_tree", "_patch_cfg", "_patch_command", "cli_patch", "cli_patch_verdicts"}
    segs, names, users = uses(read(S / "factory.py"))
    for n in users: users[n] = {u for u in users[n] if n not in u.split(",")}
    sib = {}
    for f in ["landing.py", "autopilot.py", "run_state.py", "evidence.py", "parking.py", "holding.py", "machine_pool.py"]:
        for node in attr2_refs(ast.parse(read(S / f)), "factory", "x") or []: pass
        for node in ast.walk(ast.parse(read(S / f))):
            if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "factory":
                sib.setdefault(node.attr, set()).add(f)
    funcs = {next(iter(d)) for _, _, d, node in segs if isinstance(node, (ast.FunctionDef,))}
    moved = set(PATCH)
    changed = True
    while changed:
        changed = False
        for n in sorted(funcs - moved):
            us = set().union(*(set(u.split(",")) for u in users[n])) if users[n] else set()
            if us and us <= moved and n not in sib:
                print("follows:", n, "stays-listed!" if n in STAYS else "")
                moved.add(n); changed = True
    for n in sorted(PATCH):
        print(n, "users:", sorted(users[n]), "sib:", sorted(sib.get(n, [])))
    print("constants patch reads:")
    for n in sorted(names - funcs):
        us = set().union(*(set(u.split(",")) for u in users[n])) if users[n] else set()
        if us & moved and n.isupper():
            print("  ", n, "only patch" if us <= moved else "")
    for n in sorted(STAYS):
        print("stay", n, sorted(users[n]), sorted(sib.get(n, [])))
    EOF
    uv run --group dev python /tmp/b500/patch_an.py
Exit: 1
Output:
    global/nonlocal at line 669

### Call 21

Command:
    cd /tmp/b500 && uv run --project <path-to-clone>/.claude/worktrees/500-train-and-patch-modules --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/b500/astutil.py")
    s = p.read_text()
    s = s.replace('''        elif isinstance(n, ast.Global | ast.Nonlocal):
                raise SystemExit(f"global/nonlocal at line {n.lineno}")''', '''        elif isinstance(n, ast.Global | ast.Nonlocal):
                declared.update(n.names)''')
    s = s.replace('''    names = set()
        a = fn.args''', '''    names = set()
        declared = set()
        a = fn.args''')
    s = s.replace('''        stack.extend(ast.iter_child_nodes(n))
        return names''', '''        stack.extend(ast.iter_child_nodes(n))
        return names - declared''')
    p.write_text(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/500-train-and-patch-modules && uv run --group dev python /tmp/b500/patch_an.py
Exit: 0
Output:
       NO_PATCH_AUTOPILOT
       PATCH_DONE only patch
       PATCH_FIXES only patch
       PATCH_STOP only patch
       PATCH_TASK_STEP only patch
       PATCH_WORDS_RE only patch
       RECONSIDER_KEEP
       REVIEWERS
       VERDICT_RE
    stay _patch_cfg ['_load_config', 'patch_offer'] []
    stay _patch_command ['_gate_step'] []
    stay cli_patch [] []
    stay cli_patch_verdicts [] []
    stay done_patches ['patch_offer', 'unbuilt_answers'] ['landing.py']
    stay patch_asks ['_gate_step', '_patch_task', 'patch_offer', 'patch_verdicts'] ['landing.py']
    stay patch_path ['_gate_step', '_patch_task', '_record_patch_end', 'cmd_agent', 'cmd_patch', 'done_patches', 'patch_asks', 'patch_fixes', 'patch_kept', 'patch_reviews', 'patch_state', 'patch_verdicts', 'read_patch_ask'] ['landing.py']
    stay patch_rounds ['done_patches', 'patch_asks', 'patch_offer', 'patch_state'] []
    stay patch_state ['_gate_step', 'cmd_agent', 'patch_offer', 'patch_verdicts'] ['landing.py']
    stay read_patch_ask ['patch_asks'] []
    stay worktree_tree ['_gate_step', '_patch_diff', 'cmd_patch', 'patch_build_id'] []

### Call 22

Command:
    uv run --group dev python /tmp/b500/users.py plugins/factory/scripts/landing.py patch_unamended patch_amended _patch_plan && grep -n "patch_unamended\|patch_amended\|_unlanded_shipped" plugins/factory/scripts/*.py | grep -v "^.*:\s*#"
Exit: 0
Output:
    patch_unamended ['_amend_patch', '_land_step', '_patch_plan', '_train_reading']
    patch_amended ['land_message']
    _patch_plan ['_land_step']
    plugins/factory/scripts/factory.py:8262:def _unlanded_shipped(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/factory.py:8279:    at `stage: shipped` for a change a train put back (`_unlanded_shipped()`). `words_required`
    plugins/factory/scripts/factory.py:8283:        if not _unlanded_shipped(root, folder):
    plugins/factory/scripts/landing.py:2173:    patch round whose `.amended` record is vouched, oldest first (`patch_amended()`, 480), so a
    plugins/factory/scripts/landing.py:2223:    paragraphs += [_patched_line(folder, k, asks[k]) for k in patch_amended(root, folder)
    plugins/factory/scripts/landing.py:2594:    elif meta.get("stage") == "shipped" and patch_unamended(root, folder):
    plugins/factory/scripts/landing.py:2834:def patch_unamended(root: Path, folder: Path) -> list[int]:
    plugins/factory/scripts/landing.py:2846:def patch_amended(root: Path, folder: Path) -> list[int]:
    plugins/factory/scripts/landing.py:2892:    """Each done patch round not yet in a landing commit (`patch_unamended()`), oldest first, as
    plugins/factory/scripts/landing.py:2897:    for k in patch_unamended(root, folder):
    plugins/factory/scripts/landing.py:2919:    built since (`patch_unamended()`) into it (R18): its paths staged with the folder, and a
    plugins/factory/scripts/landing.py:2928:    for k in patch_unamended(root, folder):
    plugins/factory/scripts/landing.py:3937:        if mine.get("pre") is None and patch_unamended(tree, folder):

### Call 23

Command:
    grep -rn "= *factory\.landing\b\|= *\w*\.landing$\|\.landing *$\|getattr(.*landing\|\"landing\"\|'landing'" tests/*.py | grep -v "^\S*:\s*#" | head -40; grep -rln "landing\b" tests/ | head -50
Exit: 0
Output:
    tests/test_board.py
    tests/test_skills.py
    tests/test_machine.py
    tests/test_autopilot.py
    tests/test_sdlc.py
    tests/test_deploy.py
    tests/test_register_lands.py
    tests/test_hand_gate.py
    tests/test_modules.py
    tests/test_factory_gate.py
    tests/test_adoption.py
    tests/test_factory_loop.py
    tests/test_land.py
    tests/test_windows.py
    tests/test_factory_seed.py
    tests/prompts/approve-person.txt
    tests/prompts/approve-defaults-closes.txt
    tests/prompts/approve-directed.txt
    tests/prompts/approve-irreversible.txt
    tests/prompts/approve-defaults.txt

### Call 24

Command:
    sed -n 255,300p tests/test_autopilot.py; grep -rn "L\.\w*" tests/test_autopilot.py | sed -n 1,5p; grep -rhno "\b[A-Za-z_]*\.landing\b" tests/*.py | sed 's/^[0-9]*://' | sort | uniq -c
Exit: 0
Output:
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "autopilot.md").write_text(
            "# Autopilot\n\n- 2026-12-04T07:40:31Z held: touches guarded paths: src/a.py\n", "utf-8"
        )
        pre = {
            "risk": {"sensitive": ["src/a.py"], "irreversible": ["db/1.sql"]},
            "closes": {"closes": "12"},
            "undone": {"items": [{"text": "x"}]},
            "checks": {"checks": [{"name": "c"}]},
            "cases": {"scope": ["skills/x"]},
            "ci": {"state": "red", "branch": "main", "sha": "abcdef1234567890", "url": "https://ci/1"},
        }
        kinds: list[str] = []
    tests/test_autopilot.py:301:    signals, _ = L.land_signals(
    tests/test_autopilot.py:312:    assert set(kinds) <= set(L.SIGNAL_KINDS)
    tests/test_autopilot.py:313:    assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
    tests/test_autopilot.py:314:    assert list(dict.fromkeys(kinds)) == [k for k in L.SIGNAL_KINDS if k in kinds], "in order"
    tests/test_autopilot.py:315:    assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1
       3 factory_records.landing
     857 factory.landing

### Call 25

Command:
    grep -rnoE "\b(factory|f|fac)\.(cmd_patch|patch_offer|patch_question|patch_preview|patch_kept|patch_reviews|patch_fixes|patch_mended|patch_review_due|patch_lines|patch_build_id|_patch_diff|read_patch_words|patch_verdicts|_record_patch_end|cmd_patch_verdicts|_patch_task|_unlanded_shipped)\b" tests/ | awk -F: '{print $1": "$3}' | sort | uniq -c; grep -rnE "setattr\(\w+, \"(cmd_patch|patch_offer|patch_question|patch_preview|patch_kept|patch_reviews|patch_fixes|patch_mended|patch_review_due|patch_lines|patch_build_id|_patch_diff|read_patch_words|patch_verdicts|_record_patch_end|cmd_patch_verdicts|_patch_task|_unlanded_shipped)\"" tests/
Exit: 0
Output:
       2 tests/test_autopilot.py: factory.cmd_patch
       2 tests/test_autopilot.py: factory.cmd_patch_verdicts
       3 tests/test_factory_decisions.py: factory.patch_offer
       1 tests/test_land.py: factory._record_patch_end
       1 tests/test_land.py: factory.cmd_patch
       1 tests/test_land.py: factory.cmd_patch_verdicts
       2 tests/test_patch_round.py: factory._patch_diff
       1 tests/test_patch_round.py: factory.cmd_patch
       1 tests/test_patch_round.py: factory.cmd_patch_verdicts
       1 tests/test_patch_round.py: factory.patch_kept
       2 tests/test_patch_round.py: factory.patch_lines
       1 tests/test_patch_round.py: factory.patch_review_due
       2 tests/test_train.py: factory.cmd_patch
       3 tests/test_train.py: factory.cmd_patch_verdicts
    tests/test_patch_round.py:112:    monkeypatch.setattr(factory, "_unlanded_shipped", lambda root, folder: True)
    tests/test_patch_round.py:115:    monkeypatch.setattr(factory, "_unlanded_shipped", lambda root, folder: False)
    tests/test_patch_round.py:131:    monkeypatch.setattr(factory, "_unlanded_shipped", lambda root, folder: True)
    tests/test_patch_round.py:134:    monkeypatch.setattr(factory, "_unlanded_shipped", lambda root, folder: False)
    tests/test_prompts.py:404:    c.mp.setattr(factory, "patch_verdicts", lambda root, folder, cfg: reading)
    tests/test_prompts.py:406:    c.mp.setattr(factory, "_patch_diff", lambda root, base: ("c" * 40, ["src/a.py", "src/b.py"]))

### Call 26

Command:
    grep -n "landing" tests/in_process.py tests/train_driver.py tests/conftest.py tests/factory_helpers.py; grep -rn "LANDING_PY\|landing\.py" tests/*.py | grep -v "^tests/test_modules.py" | head -40
Exit: 0
Output:
    tests/test_board.py:3691:        scripts / "landing.py"
    tests/test_factory_seed.py:2253:    the trackers included), and neither `landing.py` nor `autopilot.py` names the notes; in
    tests/test_factory_seed.py:2261:    assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
    tests/test_git_reads.py:202:RUNNERS = {("factory.py", "_git_call"), ("landing.py", "_git_run"), ("landing.py", "_git_env")}
    tests/test_git_reads.py:210:    ("landing.py", "_kill_group"): "`taskkill`, ending a timed-out probe",
    tests/test_land.py:2198:    """269 R2: each `factory._sdlc([...])` call in `landing.py` whose command `sdlc.py` would
    tests/test_land.py:2203:    source = (ROOT / "plugins" / "factory" / "scripts" / "landing.py").read_text(encoding="utf-8")
    tests/test_round_gate.py:50:        "plugins/factory/scripts/landing.py",
    tests/test_round_gate.py:81:    kept, dropped = round_gate.deselect(items, "plugins/factory/scripts/landing.py", ROOT)
    tests/test_round_gate.py:337:    assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
    tests/test_ship_ledger.py:60:# The landing's own tick of an open default (`landing.py`), as written there.
    tests/test_ship_ledger.py:95:    """What `landing.py`'s tick gives for `line`: its own expression, read from its source."""
    tests/test_ship_ledger.py:96:    source = (ROOT / "plugins" / "factory" / "scripts" / "landing.py").read_text(encoding="utf-8")
    tests/test_windows.py:37:    REPO / "plugins" / "factory" / "scripts" / "landing.py",
    tests/test_windows.py:627:    does, and the factory can't import `sdlc.py`, so landing.py keeps copies, pinned here: each
    tests/test_windows.py:630:    landing = REPO / "plugins" / "factory" / "scripts" / "landing.py"
    tests/test_windows.py:646:    assert values["landing.py"] == values["sdlc.py"], values
    tests/test_train.py:5464:    """326 R2: no call in `landing.py` starts git but `_git_run()`'s own: a `subprocess` call whose
    tests/test_train.py:5470:    path = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
    tests/test_train.py:5490:    assert found == [], f"landing.py starts git outside _git_run() at lines {found}"

### Call 27

Command:
    sed -n 1295,1420p tests/test_modules.py
Exit: 0
Output:
        ],
        ("landing.py", "_git_run"): [("git_env", "env")] * 2 + [("run", "factory.git_env(env)")] * 2,
        ("landing.py", "_rebase_settling"): [("_git_run", "env")] * 2,
        ("landing.py", "_land_close_step"): [("_git_run", "{'GIT_EDITOR': 'true'}")],
        ("landing.py", "cmd_resolve"): [("_git_run", "env")] + [("_rebase_settling", "env")] * 2,
        ("landing.py", "_git_env"): [("git_env", "env"), ("run", "factory.git_env(env)")],
        ("landing.py", "_base_tree"): [("_git_env", "env")] * 2,
        ("landing.py", "_base_ignored"): [
            ("_git_run", "{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}")
        ],
        ("factory.py", "worktree_tree"): [
            ("git_env", "{'GIT_INDEX_FILE': str(temp)}"),
            ("run", "git_env({'GIT_INDEX_FILE': str(temp)})"),
        ],
    }
    # Each wrapper's overrides argument, by position (a keyword `env=` is read for any callee).
    GIT_PASSED_AT = {"_git_env": 1, "_go_on": 1, "_rebase_settling": 3}


    def _passed(fn: ast.FunctionDef) -> list[tuple[str, ast.expr]]:

### Call 28

Command:
    sed -n 1,60p tests/round_gate.py; grep -n "UNTRIGGERED" -A30 tests/round_gate.py | sed -n 1,50p
Exit: 0
Output:
    43-    "plugins/factory/scripts/holding.py": "tested by test_holding.py",
    44-    "plugins/factory/scripts/parking.py": "tested by test_factory_park.py",
    45-    "plugins/factory/scripts/machine_pool.py": "tested by test_machine.py and test_gate_queue.py",
    46-    "tests/test_nothing_local.py": "test_land.py borrows its scan; it runs every round itself",
    47-}
    48-
    49-
    50-def left_out(changed: str | None) -> list[str]:
    51-    """The files in `TRIGGERS` none of whose triggers is a line of `changed`, sorted: every one
    52-    when nothing changed, and none when `changed` is None, no `SDLC_CHANGED` at all."""
    53-    if changed is None:
    54-        return []
    55-    paths = set(changed.splitlines())
    56-    return sorted(path for path, triggers in TRIGGERS.items() if paths.isdisjoint(triggers))
    57-
    58-
    59-def deselect(items: list, changed: str | None, root: Path) -> tuple[list, list]:
    60-    """`items` split into those a round keeps and those it leaves out, each in its order: a test
    61-    is left out when it takes `tmp_path` and its file, relative to `root`, is `left_out()`."""
    62-    out = set(left_out(changed))

### Call 29

Command:
    cat .sdlc/function-heat.py | sed -n 1,80p; cat tests/test_function_heat.py | head -80
Exit: 0
Output:
    @pytest.fixture
    def repo(tmp_path: Path, git_identity) -> Path:
        _git(tmp_path, "init", "-q", "-b", "main")
        _commit(tmp_path, "first", ONE)
        return tmp_path


    def _rows(repo: Path) -> dict[str, dict]:
        return {r["name"]: r for r in heat.heat(repo, "main", ["mod.py"])["mod.py"]}


    def test_only_top_level_functions_are_read_with_their_line_ranges():
        assert heat.functions(ONE) == [("small", 1, 2), ("big", 5, 8)]


    def test_with_no_retrospective_the_whole_history_counts(repo: Path):
        _commit(repo, "second", ONE.replace("y += 1", "y += 2"))
        rows = _rows(repo)
        assert rows["big"] == {"name": "big", "commits": 2, "lines": 4}
        assert rows["small"]["commits"] == 1

### Call 30

Command:
    sed -n 88,125p tests/test_factory_depth.py; sed -n 25,50p tests/test_windows.py; grep -n "def test_every_command_function_opens_the_memo" -A30 tests/test_git_reads.py; grep -n "sensitive" -A12 .sdlc/config.toml | head -30
Exit: 0
Output:
    540-    assert factory.cmd_verdicts(where, "001", None) == 0, capsys.readouterr()
    541-    assert '"next"' in capsys.readouterr().out
    542-    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
    543-    twice = sorted({c for c in kept if kept.count(c) > 1})
    544-    assert kept and twice == [], f"asked again: {twice}"
    545-    assert factory._GIT_MEMO is None, "the memo outlived its command"
    546-
    37:sensitive = [
    38-  ".claude-plugin/",
    39-  ".claude/settings.json",
    40-  "scripts/trackers/",
    41-  "check.sh",
    42-  ".github/workflows/",
    43-  "scripts/closing.py",
    44-  "plugins/factory/scripts/landing.py",
    45-  "plugins/factory/scripts/autopilot.py",
    46-]
    47-# What setup copies into a host: a revert here never reaches a host that already ran setup.
    48-irreversible = ["defaults/", "templates/"]
    49-

### Call 31

Command:
    grep -n "def _command_functions" -A16 tests/test_git_reads.py; grep -n "landing\|patch" tests/test_git_reads.py | head -20
Exit: 0
Output:
    34:RUN_GROUP = factory.landing._run_group
    38:def _in_process(monkeypatch) -> None:
    40:    in_process.in_process(monkeypatch, factory, sdlc)
    84:def test_the_factory_keeps_a_checkouts_constants(tmp_path, monkeypatch) -> None:
    91:    calls = git_calls(monkeypatch)
    125:def test_the_common_dir_is_read_in_one_place(tmp_path, monkeypatch) -> None:
    132:    calls = git_calls(monkeypatch)
    146:def test_closing_and_the_board_read_the_common_dir_through_sdlc(tmp_path, monkeypatch) -> None:
    158:    calls = git_calls(monkeypatch)
    175:def test_change_dirs_lists_worktrees_once(tmp_path, monkeypatch) -> None:
    188:    calls = git_calls(monkeypatch)
    200:# reads and writes each classed by `_git_class()` (326), and the landing probe's throwaway-index
    202:RUNNERS = {("factory.py", "_git_call"), ("landing.py", "_git_run"), ("landing.py", "_git_env")}
    210:    ("landing.py", "_kill_group"): "`taskkill`, ending a timed-out probe",
    371:def _stand_in_children(monkeypatch, root: Path) -> list[_Child]:
    381:    monkeypatch.setattr(subprocess, "Popen", popen)
    386:def test_a_read_after_a_popen_child_ends_is_gits(tmp_path, monkeypatch) -> None:
    392:    children = _stand_in_children(monkeypatch, root)
    395:        lambda: factory.landing.run_probe(tree, "probe {checkout}"),
    408:def test_an_in_process_step_gets_a_fresh_memo_and_empties_the_parents(tmp_path, monkeypatch):

### Call 32

Command:
    sed -n 1060,1080p tests/test_modules.py; sed -n 2370,2425p tests/test_modules.py; sed -n 2880,2900p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.parametrize("script", [SDLC_PY, FACTORY_PY], ids=["sdlc", "factory"])
        out = {"step": step, "round": 1, "moves": 0, "limit": 3, "train": {"k": k, "n": 3}}
        why = ["ejected from the train: the gate failed"] if after else []
        _write(folder / factory.LAND_STEP,
               factory.land_step_text(out, "2000-01-01T00:00:00Z", after, why))  # fmt: skip
        return folder


    @pytest.mark.portable
    def test_the_run_lock_name_is_a_pinned_copy() -> None:
        """167 R12: core's copy of the run lock's name, which the board and `status` try (401), is
        `landing.py`'s."""
        assert sdlc.factory_records.TRAIN_RUN_LOCK == factory.landing.TRAIN_RUN_LOCK


    @pytest.mark.portable
    def test_the_train_state_name_is_a_pinned_copy() -> None:
        """463 R10: core's copy of the train state's name, which a deploy's way on reads, is
        `landing.py`'s."""
        assert sdlc.factory_records.TRAIN_STATE == factory.landing.TRAIN_STATE

### Call 33

Command:
    grep -n "LANDING_PY\|factory\.landing\.\|\"landing\.py\"" tests/test_modules.py | sed -n 1,80p
Exit: 0
Output:
    975:        pytest.param(LANDING_PY, "factory", id="landing"),
    1009:    keys = factory.landing.CLOSE_KEYS
    1018:    [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],
    1051:    FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    1313:    ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
    1314:    ("landing.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    1316:    ("landing.py", "_base_tree"): [
    1320:    ("landing.py", "_base_ignored"): ["{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}"],
    1331:    ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,
    1332:    ("landing.py", "_git_env"): ["factory.git_env(env)"],
    1402:    ("landing.py", "_git_run"): [("git_env", "env")] * 2 + [("run", "factory.git_env(env)")] * 2,
    1403:    ("landing.py", "_rebase_settling"): [("_git_run", "env")] * 2,
    1404:    ("landing.py", "_land_close_step"): [("_git_run", "{'GIT_EDITOR': 'true'}")],
    1405:    ("landing.py", "cmd_resolve"): [("_git_run", "env")] + [("_rebase_settling", "env")] * 2,
    1406:    ("landing.py", "_git_env"): [("git_env", "env"), ("run", "factory.git_env(env)")],
    1407:    ("landing.py", "_base_tree"): [("_git_env", "env")] * 2,
    1408:    ("landing.py", "_base_ignored"): [
    2362:    assert records.shown_items(lines) == factory.landing.shown_items(tmp_path)
    2408:    theirs = _source_of(LANDING_PY, "landed_tip").replace("factory.", "")
    2422:        assert records.landed_tip(body, intent) is factory.landing.landed_tip(body, intent) is want

### Call 34

Command:
    sed -n 1,19p tests/test_modules.py && sed -n 30,36p tests/test_modules.py
Exit: 0
Output:
    from __future__ import annotations

    import ast
    import importlib.util
    import json
    import re
    import subprocess
    from pathlib import Path

    import pytest

    pytestmark = pytest.mark.portable

    EVIDENCE_PY = ROOT / "plugins" / "factory" / "scripts" / "evidence.py"
    PARKING_PY = ROOT / "plugins" / "factory" / "scripts" / "parking.py"
    HOLDING_PY = ROOT / "plugins" / "factory" / "scripts" / "holding.py"
    MACHINE_PY = ROOT / "plugins" / "factory" / "scripts" / "machine_pool.py"

    # R1's named entries: the lock family, close and its own helpers, and the push.
    CLOSING_NAMES = {

### Call 35

Command:
    grep -n "^PAIRS = \[" tests/test_modules.py && grep -n "        id=\"landing\",\|id=\"machine_pool\",$" tests/test_modules.py
Exit: 0
Output:
    370:PAIRS = [
    402:        id="landing",
    456:        id="machine_pool",

### Call 36

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    # lines 395..457 (1-based) are the factory rows
    assert lines[394] == "    pytest.param(" and lines[396] == "        LANDING_PY,", lines[394:397]
    assert lines[456] == "    ),", lines[456]
    new = [
        "    *(",
        "        pytest.param(",
        "            FACTORY_PY, path, modvar, \"factory\", FACTORY_NAMES[modvar], _factory_beside(modvar),",
        "            id=modvar,",
        "        )  # fmt: skip",
        "        for modvar, path in FACTORY_BOUND.items()",
        "    ),",
    ]
    lines[394:457] = new
    text = "\n".join(lines)
    anchor = "# script, module, what the script calls the module, what the module calls the script, R's names,"
    block = '''# The modules `factory.py` loads by path and binds, by what it calls each, and each one's named
    # entries.
    FACTORY_BOUND = {
        "landing": LANDING_PY,
        "run_state": RUN_STATE_PY,
        "autopilot": AUTOPILOT_PY,
        "evidence": EVIDENCE_PY,
        "parking": PARKING_PY,
        "holding": HOLDING_PY,
        "machine_pool": MACHINE_PY,
        "train": TRAIN_PY,
        "patch_round": PATCH_PY,
    }
    FACTORY_NAMES = {
        "landing": LANDING_NAMES,
        "run_state": RUN_STATE_NAMES,
        "autopilot": AUTOPILOT_NAMES,
        "evidence": EVIDENCE_NAMES,
        "parking": PARKING_NAMES,
        "holding": HOLDING_NAMES,
        "machine_pool": MACHINE_NAMES,
        "train": TRAIN_NAMES,
        "patch_round": PATCH_NAMES,
    }


    def _factory_beside(name: str) -> list[Path]:
        """The modules bound to `factory.py` but `name`: all eight others (500 R6)."""
        return [path for other, path in FACTORY_BOUND.items() if other != name]


    '''
    assert text.count(anchor) == 1
    text = text.replace(anchor, block + anchor)
    p.write_text(text, encoding="utf-8", newline="\n")
    EOF
    grep -n "^PAIRS" -A30 tests/test_modules.py | tail -12
Exit: 0
Output:
    420-        _beside("ci_reading"),
    421-        id="ci_reading",
    422-    ),
    423-    pytest.param(
    424-        SDLC_PY, UPSTREAM_PY, "upstream", "sdlc", UPSTREAM_NAMES, _beside("upstream"), id="upstream"
    425-    ),
    426-    *(
    427-        pytest.param(
    428-            FACTORY_PY, path, modvar, "factory", FACTORY_NAMES[modvar], _factory_beside(modvar),
    429-            id=modvar,
    430-        )  # fmt: skip
    431-        for modvar, path in FACTORY_BOUND.items()

### Call 37

Command:
    grep -n '("landing.py", "cmd_resolve")\|("landing.py", "_rebase_settling")' tests/test_modules.py
Exit: 0
Output:
    1340:    ("landing.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    1429:    ("landing.py", "_rebase_settling"): [("_git_run", "env")] * 2,
    1431:    ("landing.py", "cmd_resolve"): [("_git_run", "env")] + [("_rebase_settling", "env")] * 2,

### Call 38

Command:
    grep -n "def test_every_trigger_path_exists" -A14 tests/test_round_gate.py; sed -n 325,345p tests/test_round_gate.py
Exit: 0
Output:
        never a change that slips past a round."""
        unnamed = {
            path: sorted(
                p
                for p in loads(ROOT / path, triggers)
                if p not in triggers and p not in round_gate.UNTRIGGERED
            )
            for path, triggers in round_gate.TRIGGERS.items()
        }
        assert unnamed == {path: [] for path in round_gate.TRIGGERS}
        assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
        assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
        assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")


    def test_the_load_scan_can_fail(tmp_path) -> None:
        """The scan above finds each kind of load: a helper imported from `tests/` (and what a
        followed one imports, never an unfollowed one's), a script named by its path, and a script's
        module reached by attribute."""
        (tmp_path / "helper_a.py").write_text("from helper_b import x\nfactory.parking\n", "utf-8")

### Call 39

Command:
    sed -n 5455,5495p tests/test_train.py; sed -n 2190,2230p tests/test_land.py
Exit: 0
Output:
            name = first[0].value if first and isinstance(first[0], ast.Constant) else None
            if name not in sdlc.OWN_SCRIPT_CMDS:
                continue
            found.append(name)
            pinned = [k for k in node.keywords if k.arg == "pinned"]
            if not (pinned and isinstance(pinned[0].value, ast.Constant) and pinned[0].value.value):
                unpinned.append(f"{name} at line {node.lineno}")
        assert sorted(found) == ["preflight", "ship", "ship"], found
        assert unpinned == [], unpinned


    def _flags(args: list[str], flag: str) -> list[str]:
        """The paths `args` passes `flag`, each joined to it as `--flag=PATH`."""
        return [a.removeprefix(f"{flag}=") for a in args if a.startswith(f"{flag}=")]


    @needs_uv
    def test_land_commits_the_builds_new_file_and_refuses_a_stray(tmp_path, capsys, monkeypatch):
        """246 R7: the build's new file, in its newest round's snapshot, is added; a file written after
        the snapshot refuses the ship step, a person's landing included, named, with nothing staged or

### Call 40

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py -k "train or patch or landing or shadows or twice or loaded_by_path or bound_live or read_nothing or never_loads" 2>&1 | tail -40
Exit: 0
Output:
    FAILED tests/test_modules.py::test_patch_round_defines_no_constant - FileNotF...
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train]
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[patch_round]
    FAILED tests/test_modules.py::test_no_name_is_defined_twice_across_the_split
    FAILED tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing[train.py]
    FAILED tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing[patch_round.py]
    FAILED tests/test_modules.py::test_no_factory_function_shadows_a_new_module
    FAILED tests/test_modules.py::test_the_train_docstring_holds_the_rules - File...
    FAILED tests/test_modules.py::test_the_patch_round_docstring_holds_the_rules
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[train]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[patch_round]
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[train] - As...
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[patch_round]
    FAILED tests/test_modules.py::test_the_modules_are_bound_live - AttributeErro...
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[train]
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[patch_round]
    FAILED tests/test_modules.py::test_the_factory_never_loads_sdlc_py[train.py]
    FAILED tests/test_modules.py::test_the_factory_never_loads_sdlc_py[patch_round.py]
    24 failed, 31 passed, 154 deselected in 9.22s

### Call 41

Command:
    cd /tmp/b500 && uv run --project <path-to-clone>/.claude/worktrees/500-train-and-patch-modules --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/b500/move.py")
    s = p.read_text()
    old_l = '''        handled = set()
            # factory.<patch name> -> moved
            for n, name, prefix in attrs(node, ("factory",)):
                if name in PATCH_F:'''
    new_l = '''        handled = set()
            ref_ids = {id(r) for r in global_refs(node, lnames | {"factory"})}
            # factory.<patch name> -> moved
            for n, name, prefix in attrs(node, ("factory",)):
                if id(prefix) not in ref_ids:
                    raise SystemExit(f"a local factory at {n.lineno}")
                if name in PATCH_F:'''
    assert s.count(old_l) == 1
    s = s.replace(old_l, new_l)
    old_f = '''        handled = set()
            for n, name, prefix in attrs(node, ("landing",)):
                # `landing` must be the module global here
                handled.add(id(prefix))'''
    new_f = '''        handled = set()
            ref_ids = {id(r) for r in global_refs(node, fnames)}
            for n, name, prefix in attrs(node, ("landing",)):
                if id(prefix) not in ref_ids:
                    print("a local landing in factory.py at", n.lineno)
                    continue
                handled.add(id(prefix))'''
    assert s.count(old_f) == 1
    s = s.replace(old_f, new_f)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/500-train-and-patch-modules

### Call 42

Command:
    mkdir -p /tmp/b500/orig && cp plugins/factory/scripts/*.py /tmp/b500/orig/ && uv run --group dev python /tmp/b500/move.py "$PWD" && wc -l plugins/factory/scripts/{landing,train,patch_round,factory}.py
Exit: 0
Output:
    factory module-level reaches to check: []
    autopilot.py 3 reaches
    train parts 101 patch parts 18 2
        3483 plugins/factory/scripts/landing.py
        2270 plugins/factory/scripts/train.py
         559 plugins/factory/scripts/patch_round.py
       13924 plugins/factory/scripts/factory.py
       20236 total

### Call 43

Command:
    uv run --group dev ruff check --select F401,I --fix plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/landing.py; uv run --group dev ruff format plugins/factory/scripts/ && uv run --group dev ruff check plugins/factory/scripts/ tests/ 2>&1 | tail -40
Exit: 0
Output:
    228 |     try:
    229 |         diff = factory.landing._git_run(tree, ["diff", "--binary", "HEAD", "--", ".", f":(exclude){runs}"],
        |                                                                                                     ^^^^^^^
    230 |                         binary=True)  # fmt: skip
    231 |     except OSError:
        |

    E501 Line too long (103 > 100)
       --> plugins/factory/scripts/train.py:467:101
        |
    465 |         saw = [f["id"] for f in factory.landing.open_findings(factory.read_ledger(folder))]
    466 |         approved[r["change"]] = {"checks_sha": sha,
    467 |                                  "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
        |                                                                                                     ^^^
    468 |                                  "findings": saw}  # fmt: skip
    469 |     state = {
        |

    Found 32 errors.
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 44

Command:
    uv run --group dev ruff check --output-format concise plugins/factory/scripts/ tests/ 2>&1 | tail -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8134:12: F821 Undefined name `patch_round`
    plugins/factory/scripts/factory.py:8144:12: F821 Undefined name `patch_round`
    plugins/factory/scripts/factory.py:9833:16: F821 Undefined name `patch_round`
    plugins/factory/scripts/factory.py:10211:17: F821 Undefined name `patch_round`
    plugins/factory/scripts/factory.py:10261:17: F821 Undefined name `train`
    plugins/factory/scripts/factory.py:10308:17: F821 Undefined name `train`
    plugins/factory/scripts/factory.py:10364:26: F821 Undefined name `train`
    plugins/factory/scripts/factory.py:10410:57: F821 Undefined name `train`
    plugins/factory/scripts/factory.py:10809:28: F821 Undefined name `patch_round`
    plugins/factory/scripts/factory.py:11267:41: F821 Undefined name `patch_round`
    plugins/factory/scripts/factory.py:11450:20: F821 Undefined name `train`
    plugins/factory/scripts/factory.py:11692:12: F821 Undefined name `train`
    plugins/factory/scripts/factory.py:13842:12: F821 Undefined name `train`
    plugins/factory/scripts/factory.py:13862:12: F821 Undefined name `train`
    plugins/factory/scripts/landing.py:2190:101: E501 Line too long (109 > 100)
    plugins/factory/scripts/patch_round.py:187:101: E501 Line too long (106 > 100)
    plugins/factory/scripts/patch_round.py:246:101: E501 Line too long (101 > 100)
    plugins/factory/scripts/train.py:229:101: E501 Line too long (107 > 100)
    plugins/factory/scripts/train.py:467:101: E501 Line too long (103 > 100)
    Found 32 errors.

### Call 45

Command:
    grep -n "^def _load_landing" -A16 plugins/factory/scripts/factory.py
Exit: 0
Output:
    13677:def _load_landing():
    13678-    """`landing.py`, beside this file: land, land-check, train, resolve and land-verdicts, kept
    13679-    apart so `[review] sensitive` can name them without naming this whole file. Loaded by path,
    13680-    never imported, and bound to a live view of this module's globals as `factory`."""
    13681-    spec = importlib.util.spec_from_file_location(
    13682-        "factory_landing", Path(__file__).resolve().parent / "landing.py"
    13683-    )
    13684-    mod = importlib.util.module_from_spec(spec)
    13685-    spec.loader.exec_module(mod)
    13686-    mod.factory = _Names(globals())
    13687-    _memo_commands(mod)
    13688-    return mod
    13689-
    13690-
    13691-landing = _load_landing()
    13692-
    13693-

### Call 46

Command:
    grep -n "\btrain = \|train := \|(train\b\|\btrain\[\|\btrain\.get\|\btrain\b[^.]" plugins/factory/scripts/factory.py | grep -v "^\S*:\s*#" | grep -v '"' | head -30
Exit: 0
Output:
    70:`sdlc-factory-train.json` in the git common dir, and `sdlc.py close` lands it; `train --run`
    71:takes the train's steps itself through those same commands, holding a lock on
    72:`sdlc-factory-train-run.lock` in the git common dir while it runs, and `train --cancel` writes
    663:    command (385 R1), and, for a call made without `main()` (a test's, the train driver's, a
    713:    loops, `landing._run_loop()` (`train --run`) and `autopilot.run_loop()`, run under it, since
    4825:    train = next((m for m in map(TRAIN_RE.match, lines) if m), None)
    4861:    bound, since when, the change's place in a train (`TRAIN: k of n`, when `out` has `train`),
    4883:    the step it stopped after, the one the record named, and `problems`; a change a train names
    4884:    carries its place, `TRAIN: k of n`, and the train's moves; a `wait` what it waits on
    4901:    train = read_train(root)
    6836:    train's tip, and `[commands] round_check` for a build round's `gate` (321). The host's other
    7174:    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
    7179:    changed paths' digest (`Changed:`, 484 R1). With `land`, in a train, on a change whose round
    8850:    autopilot` and a train's in-loop steps stay the loops' alone, whatever a session runs with
    10228:    fresh session of its own (`train-resolve`), told every change in the train, its spec and its
    11451:    if loop_marker(train.TRAIN_RUN_ENV):
    11463:    landing train's loop runs it unasked only on a change as stacked whose checks
    13681:    naming this whole file; the train is `train.py`'s and the patch round `patch_round.py`'s
    13712:train = _load_train()
    13946:    process does, the supervisor's, a train's and autopilot's children alike, and a test calling

### Call 47

Command:
    sed -n 4815,4835p plugins/factory/scripts/factory.py; sed -n 4862,4880p plugins/factory/scripts/factory.py; sed -n 4895,4920p plugins/factory/scripts/factory.py
Exit: 0
Output:
        train = read_train(root)
        if train and folder.name in train["order"]:
            out["moves"] = train["moves"]
            out["train"] = {"k": train["order"].index(folder.name) + 1, "n": len(train["order"])}
        if waits:
            out["waits"] = waits
        same = old and old["step"] == step and old["round"] == out["round"]
        now = _utc_now()
        since = old["since"] if same and old["since"] else now
        after = None
        if step in ("stop", "eject") and old:
            after = old["after"] if old["step"] in ("stop", "eject") else old["step"]
        path.parent.mkdir(parents=True, exist_ok=True)
        if old and not same and old["since"] and old["step"] not in ("stop", "eject"):
            fmt = "%Y-%m-%dT%H:%M:%SZ"
            took = datetime.strptime(now, fmt) - datetime.strptime(old["since"], fmt)
            row = {"step": old["step"], "round": old["round"],
                   "seconds": max(0.0, took.total_seconds()), "since": old["since"]}  # fmt: skip
            with (folder / LAND_TIMES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(row) + "\n")

### Call 48

Command:
    awk 'NR>=4893 && NR<=4935' plugins/factory/scripts/factory.py | grep -n "state\|^def " ; awk 'NR>=4805 && NR<=4835' plugins/factory/scripts/factory.py | grep -n "found"
Exit: 0
Output:
    38:def cmd_verdicts(
    17:        found = [m.group(1) for m in map(regex.match, lines) if m]
    18:        return found[0] if found else None

### Call 49

Command:
    sed -n 2186,2193p plugins/factory/scripts/landing.py; echo ---; sed -n 183,192p plugins/factory/scripts/patch_round.py; echo ---; sed -n 242,249p plugins/factory/scripts/patch_round.py; echo ---; sed -n 226,232p plugins/factory/scripts/train.py; echo ---; sed -n 463,470p plugins/factory/scripts/train.py
Exit: 0
Output:
            f"stand, all left uncommitted? {answers}"
        )

    ---
        if not head or entries is None:
            return None
        try:
            diff = factory.landing._git_run(tree, ["diff", "--binary", "HEAD", "--", ".", f":(exclude){runs}"],
                            binary=True)  # fmt: skip
        except OSError:
            return None
    ---
            sha = factory.landing.checks_sha(folder)
            # And the findings its question listed (479 R7): only those does `land --by person` tick.
            saw = [f["id"] for f in factory.landing.open_findings(factory.read_ledger(folder))]
            approved[r["change"]] = {"checks_sha": sha,
                                     "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
                                     "findings": saw}  # fmt: skip
        state = {
            "base": base, "by": by, "order": [r["change"] for r in picked],

### Call 50

Command:
    uv run --group dev ruff format plugins/factory/scripts/ tests/ && uv run --group dev ruff check --output-format concise plugins/factory/scripts/ tests/ 2>&1 | tail -20
Exit: 0
Output:
    1 file reformatted, 188 files left unchanged
    plugins/factory/scripts/landing.py:2191:101: E501 Line too long (102 > 100)
    Found 1 error.
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 51

Command:
    sed -n 2189,2192p plugins/factory/scripts/landing.py; git diff --stat tests/test_modules.py | tail -1
Exit: 0
Output:
        asks = factory.patch_asks(root, folder)
        paragraphs += [_patched_line(folder, k, asks[k])
                       for k in factory.patch_round.patch_amended(root, folder) if k in asks]  # fmt: skip
        tail = [f"Refs #{int(folder.name.split('-')[0])}"] if refs else []
     1 file changed, 336 insertions(+), 88 deletions(-)

### Call 52

Command:
    uv run --group dev ruff format plugins/factory/scripts/ && uv run --group dev ruff check --output-format concise plugins/factory/scripts/ tests/ && uv run --group dev pytest -q -p no:randomly tests/test_modules.py 2>&1 | tail -30
Exit: 0
Output:
    tests/test_modules.py:824: AssertionError
    ________________ test_the_patch_round_docstring_holds_the_rules ________________

        def test_the_patch_round_docstring_holds_the_rules() -> None:
            """500 R14: `patch_round.py`'s docstring is the patch round's contract."""
            doc = _module_doc(PATCH_PY)
            rules = ("build/patch-<k>", "ask record", "cmd_patch()", "patch_offer()", "patch_verdicts()",
                     "patch_review_due()", "PATCH_FIXES", ".amended", "_amend_patch()", "landing.py",
                     "NO_PATCH_AUTOPILOT", "factory_records.py")  # fmt: skip
            missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    >       assert not missing, f"patch_round.py's docstring lacks {missing}"
    E       AssertionError: patch_round.py's docstring lacks ['build/patch-<k>', 'ask record', 'cmd_patch()', 'patch_offer()', 'patch_verdicts()', 'patch_review_due()', 'PATCH_FIXES', '.amended', '_amend_patch()', 'landing.py', 'NO_PATCH_AUTOPI
    E       assert not ['build/patch-<k>', 'ask record', 'cmd_patch()', 'patch_offer()', 'patch_verdicts()', 'patch_review_due()', ...]

    tests/test_modules.py:834: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train]
    FAILED tests/test_modules.py::test_the_train_docstring_holds_the_rules - Asse...
    FAILED tests/test_modules.py::test_the_patch_round_docstring_holds_the_rules
    3 failed, 206 passed in 33.91s

### Call 53

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds" 2>&1 | grep -E "^E " | head
Exit: 0
Output:
    E       AssertionError: only train.py calls these; they should move: ['_tree_changed']
    E       assert not ['_tree_changed']

### Call 54

Command:
    grep -n "_tree_changed\|^def _is_ancestor\|^def register_only" plugins/factory/scripts/*.py tests/*.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3228:def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    plugins/factory/scripts/landing.py:3235:def _tree_changed(root: Path, a: str, b: str, name: str | None = None) -> bool:
    plugins/factory/scripts/landing.py:3251:def register_only(root: Path, old: str, new: str, live: list[dict]) -> bool:
    plugins/factory/scripts/train.py:696:        elif head != mine["stacked"] and factory.landing._tree_changed(

### Call 55

Command:
    sed -n 3226,3252p plugins/factory/scripts/landing.py; grep -n "^def _stacked_now" -A8 plugins/factory/scripts/train.py; sed -n 692,700p plugins/factory/scripts/train.py
Exit: 0
Output:
    def register_only(root: Path, old: str, new: str, live: list[dict]) -> bool:
        """Whether the base moved from `old` to `new` by the register alone (270): `new` descends
    258:def _stacked_now(root: Path, folder: Path, state: dict, mine: dict) -> None:
    259-    """A stack that finished: the change sits on what it was stacking onto."""
    260-    mine["on"], mine["stacking"] = mine["stacking"], None
    261-    mine["stacked"] = factory._git(root, "rev-parse", "HEAD")
    262-    write_train(root, state)
    263-
    264-
    265-def _train_took_part(root: Path, state: dict, name: str) -> list[dict]:
    266-    """The train's gates change `name` took part in: those whose gated commit has its stacked
                    _fresh_round(tree / factory.work_rel(tree) / name, mine)
                    mine["stacked"] = head  # already there: it never moved
                else:
                    return done("stack", name, onto=onto)
            elif head != mine["stacked"] and factory.landing._tree_changed(
                tree, mine["stacked"], head, name
            ):
                mine["stacked"] = head  # a fix amended in: what is above re-stacks on it
            fix = _fix_of(state, name)

### Call 56

Command:
    grep -n "reset\|undo\|FACTORY_SCRIPT\|_amend_record\|TRAIN_LOG" plugins/factory/scripts/train.py | head -40
Exit: 75
Output:
    500-train-and-patch-modules: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 57

Command:
    grep -n "reset\|undo\|FACTORY_SCRIPT\|_amend_record\|TRAIN_LOG" plugins/factory/scripts/train.py | head -40
Exit: 0
Output:
    1383:        factory.landing._amend_record(tree, folder)
    1390:    out.update(undo=undo, head=(factory._git(tree, "rev-parse", "HEAD") or "")[:12])
    1404:        undo, why = _put_back(tree, folder, mine)
    1414:            factory.landing._amend_record(tree, folder)
    1415:        entry = {"change": name, "undo": undo,
    1417:        # A move the put-back couldn't undo, offered to the person only while the work is still
    1418:        # uncommitted (422): once a landing commit holds it, a reset to before the move would
    1421:        undone = _back_to(mine) == moved.get("from")
    1423:        if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:
    1424:            entry["moved_undo"] = moved["undo"]
    1560:        [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_run_env(main),
    1583:                [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd,
    1729:    main: Path, reading: dict, undos: list[dict], stopped: dict | None = None,
    1735:    `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
    1755:    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
    1814:    undos: list[dict] = []
    1822:        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
    1873:                # ejection or an undo; the next close would refuse anyway (448 R13, 488 R13).
    1895:                    undo = {"change": name, "undo": out.get("undo")}
    1897:                        undo["problems"] = out["problems"]

### Call 58

Command:
    sed -n 1,16p plugins/factory/scripts/train.py && sed -n 1,16p plugins/factory/scripts/patch_round.py && sed -n 1,12p plugins/factory/scripts/holding.py
Exit: 0
Output:
    factory = None  # factory.py's own names, bound by factory.py right after it loads this file


    def read_patch_words(folder: Path, ident: str) -> str | None:
        """The words of `ident` (`R3`) for a patch round: the person's `(person, patch)` line, or a
        carried fix's `(person, fix)` line (`landing.read_fix_words()`); None for neither."""
        path = folder / "decisions.md"
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    """holding — what a factory build waits on, and the hold, apart from `factory.py` (338).

    `start` reads a change's (or a seed draft's) `depends_on:` against the open changes and the base
    branch's `Close` commits, and proposes the open changes whose diffs touch a path its intent or
    spec names, each with its overlap's measure (302): how many lines it adds and removes, whether the
    edit is layout only, and which of the symbols the texts name its hunks reach (`waits_on()`, the
    overlap measure under it). A wait holds, and the question puts the hold first, only for
    `depends_on` or a path git couldn't read (460). Every overlap, the same code (a named symbol the
    open change's diff reaches, never a rewrap) included, is measured, shown, offered typed, and left
    to the landing train; the question says when it is in the same code, so the person can still
    type the hold. The full rule is `waits_on()`'s docstring, where the build skill and the factory
    README point.

### Call 59

Command:
    sed -n 8055,8070p /tmp/b500/orig/factory.py; grep -n "amended\|PATCH_FIXES\|NO_PATCH_AUTOPILOT\|ask record\|factory_records" plugins/factory/scripts/patch_round.py | head -20; grep -n "def patch_unamended" -B2 -A22 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    528:def patch_unamended(root: Path, folder: Path) -> list[int]:
    529-    """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
    530-    `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
    531-    test`, those its first landing commit takes in (480), and on a change a train put back, those
    532-    `_amend_patch()` amends into the commit it kept."""
    533-    return sorted(
    534-        k
    535-        for k in factory.done_patches(root, folder)
    536-        if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    537-    )
    538-
    539-
    540-def patch_amended(root: Path, folder: Path) -> list[int]:
    541-    """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
    542-    are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
    543-    return sorted(
    544-        k
    545-        for k in factory.done_patches(root, folder)
    546-        if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    547-    )

### Call 60

Command:
    uv run --group dev ruff format plugins/factory/scripts/ && uv run --group dev ruff check --output-format concise plugins/factory/scripts/ tests/ && uv run --group dev pytest -q -p no:randomly tests/test_modules.py 2>&1 | tail -5
Exit: 0
Output:
    10 files left unchanged
    All checks passed!
    ........................................................................ [ 34%]
    ........................................................................ [ 68%]
    .................................................................        [100%]
    209 passed in 28.77s

### Call 61

Command:
    cat > /tmp/b500/tests_rewrite.py <<'EOF'
    import json, re, sys
    from pathlib import Path
    m = json.load(open("/tmp/b500/moved.json"))
    TRAIN = set(m["train"]) | {"_tree_changed"}
    PF, PL = set(m["patch_f"]), set(m["patch_l"])
    def land(mo):
        pre, name = mo.group(1), mo.group(2)
        if name in TRAIN: return f"{pre}factory.train{mo.group(3)}{name}"
        if name in PL: return f"{pre}factory.patch_round{mo.group(3)}{name}"
        return mo.group(0)
    def fac(mo):
        pre, name = mo.group(1), mo.group(2)
        if name in PF: return f"{pre}factory.patch_round{mo.group(3)}{name}"
        return mo.group(0)
    total = 0
    for p in sorted(Path(sys.argv[1]).glob("*.py")):
        s = p.read_text(encoding="utf-8")
        n = s
        n = re.sub(r'((?<![\w.]))factory\.landing(\.)(\w+)', lambda mo: land(type("M", (), {"group": lambda self, i: [mo.group(0), mo.group(1), mo.group(3), mo.group(2)][i]})()), n)
        n = re.sub(r'((?:set|get|del|has)attr\(\s*)factory\.landing(,\s*")(\w+)(?=")', lambda mo: land(type("M", (), {"group": lambda self, i: [mo.group(0), mo.group(1), mo.group(3), mo.group(2)][i]})()), n)
        n = re.sub(r'((?<![\w.]))factory(\.)(\w+)\b', lambda mo: fac(type("M", (), {"group": lambda self, i: [mo.group(0), mo.group(1), mo.group(3), mo.group(2)][i]})()), n)
        n = re.sub(r'((?:set|get|del|has)attr\(\s*)factory(,\s*")(\w+)(?=")', lambda mo: fac(type("M", (), {"group": lambda self, i: [mo.group(0), mo.group(1), mo.group(3), mo.group(2)][i]})()), n)
        if n != s:
            c = sum(1 for a, b in zip(s.splitlines(), n.splitlines()) if a != b)
            total += c
            print(p.name, c)
            p.write_text(n, encoding="utf-8", newline="\n")
    print("lines", total)
    EOF
    uv run --group dev python /tmp/b500/tests_rewrite.py tests
Exit: 0
Output:
    in_process.py 3
    test_autopilot.py 15
    test_board.py 3
    test_factory_agent.py 2
    test_factory_decisions.py 3
    test_git_reads.py 3
    test_land.py 69
    test_patch_round.py 13
    test_prompts.py 4
    test_train.py 175
    train_driver.py 6
    lines 296

### Call 62

Command:
    uv run --group dev ruff format tests/ && uv run --group dev ruff check --output-format concise tests/ plugins/ scripts/ && git diff --stat | tail -3
Exit: 0
Output:
    5 files reformatted, 174 files left unchanged
    All checks passed!
     tests/test_windows.py                |    2 +
     tests/train_driver.py                |   14 +-
     19 files changed, 805 insertions(+), 3273 deletions(-)
    [This command modified 2 files you've previously read: tests/test_train.py, tests/test_land.py. Call Read before editing.]

### Call 63

Command:
    for c in $(git log --format=%H -n 400 --diff-filter=A -- '.sdlc/work/*/checks.md' | head -60); do git show $c --format= -- '.sdlc/work/*/checks.md' | grep -E "merge-base|git diff" | head -3; done | sort | uniq -c | sort -rn | head -15
Exit: 0
Output:
       1 +base=$(git merge-base HEAD main) && allowed=$(git show "${base}:tests/test_train.py" | grep -B6 -E '^(READING|TRAIN|STEP)_GIT_BOUND = ' | grep -E '^(# |(READING|TRAIN|STEP)_GIT_BOUND = )') && removed=$(git diff -U0 "$base" -- tests/te
       1 +base=$(git merge-base HEAD main) && ! git diff -U0 "$base" -- plugins/factory/scripts/ | grep -E '^\+[A-Za-z_][A-Za-z0-9_]* *(: [^=]+)?= ' && keys=$(git diff -U0 "$base" -- plugins/factory/scripts/ | grep '^+' | grep -v '^+++' | grep
       1 +! git diff "$(git merge-base HEAD main)" -- tests/test_release.py tests/test_deprecations.py | grep -E '^-[^-]'

### Call 64

Command:
    grep -n "landing\.\|landing\.py\|landing's" scripts/board.py scripts/factory_records.py scripts/retro.py | grep -v "factory\.landing\.\w*(" | head -40
Exit: 0
Output:
    scripts/board.py:1318:    if landing.get("kind") == "land":
    scripts/board.py:1320:            f"the factory is landing it, at {landing.get('step')}: wait for it, or "
    scripts/board.py:1368:    if landing.get("kind") == "spec":
    scripts/board.py:1369:        if landing.get("paused"):
    scripts/factory_records.py:68:# The mends `agent` filed: `<role> <round>` for a build's, `<role> land-<n>` for a landing's.
    scripts/factory_records.py:232:# The lock a `train --run` holds in the git common dir for its whole life (`landing.py`'s, pinned
    scripts/factory_records.py:235:# The train under way, in the git common dir (`landing.py`'s, pinned by a test): core reads only
    scripts/factory_records.py:601:    the landing's track (`LAND_STEPS`) other than a stop (`LAND_STOPS`). A record that doesn't open
    scripts/factory_records.py:619:# A change a stopped train put back (487): its branch's tip is the landing's commit, which names
    scripts/factory_records.py:621:# caller runs git (`sdlc.put_back()`); these copies of `factory.py`'s and `landing.py`'s judge what
    scripts/factory_records.py:642:    """Whether a branch tip is a landing's commit, from its message and its `intent.md` there:
    scripts/factory_records.py:1364:    # The landing's rounds (455 R19), from its review folders and its gate records alike; a
    scripts/factory_records.py:1423:    """One review round of `kind` (`round`, or a landing's `land`), as a card shows it: each
    scripts/factory_records.py:1470:    """The verdict of the last attempt in the landing's acceptance record (`LAND_ACCEPT`), `PASS`
    scripts/factory_records.py:1773:    by its mark, and the mends (`MENDED`), a build's apart from a landing's; and those mends by
    scripts/factory_records.py:2070:    landing's, never the hand gate's) as its `kind`, `seconds`, `waited`, `verdict` and `scope`
    scripts/factory_records.py:2076:    its `TRAIN: k of n` line (None without one, 484 R12); `accepts`, the landing's
    scripts/factory_records.py:2185:    (`round-<N>.gate.md`), `land` for a landing's (`land-<N>.gate.md`), else None."""
    scripts/factory_records.py:2253:    `dropped` change; `ejected` for a landing's run (`land`) that ended at or before an ejection
    scripts/factory_records.py:2499:# A round check's attempt (321), or a landing's run of `land_rest` (484 R10): the line after

### Call 65

Command:
    sed -n 23,27p scripts/board.py; sed -n 302,307p scripts/board.py; sed -n 230,238p scripts/factory_records.py; sed -n 618,624p scripts/factory_records.py; grep -rn "landing\.py\|landing\.\(_\|[a-z]\)" scripts/retro.py scripts/sdlc.py scripts/closing.py | head
Exit: 0
Output:
        `train_running()` tries it. Anything that stops the reading reads as not held: the board
        never claims a loop it can't see."""
        "review", "mend", "arbitrate", "close", "eject",
    )  # fmt: skip
    # The lock a `train --run` holds in the git common dir for its whole life (`landing.py`'s, pinned
    # by a test): held by another process, a train in flight is being landed; free, no loop runs it.
    TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"
    # The train under way, in the git common dir (`landing.py`'s, pinned by a test): core reads only
    # whether its `order` names a change, for a landed change's deploy's way on (463).
    TRAIN_STATE = "sdlc-factory-train.json"
    # What the supervisor owes a change at `stage: build`, and since when (435): `runs/owed.md`, which

    # A change a stopped train put back (487): its branch's tip is the landing's commit, which names
    # who passed the batch's gate on this trailer, and no `Close` commit for it is on the base. The
    # caller runs git (`sdlc.put_back()`); these copies of `factory.py`'s and `landing.py`'s judge what
    # it read.
    LANDED = "Sdlc-Landed"

    scripts/closing.py:1461:        landing.append(("record", _step_record))
    scripts/retro.py:1420:# The causes a train ejects for (`landing.py`'s `_record_ejection()`), each counted, 0 included.

### Call 66

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py tests/test_prompts.py tests/test_factory_decisions.py tests/test_git_reads.py tests/test_round_gate.py tests/test_windows.py tests/test_factory_depth.py tests/test_factory_agent.py 2>&1 | tail -15
Exit: 0
Output:
                root = _change(tmp_path / f"module-{n}", config=config)
                _touch(root, path)
                _build_report(root, 1)
                out = _verdicts(root, capsys)
    >           assert out["depth"] == "full" and path in out["sensitive"], (path, out)
    E           AssertionError: ('plugins/factory/scripts/train.py', {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': '6845548', ...})
    E           assert ('light' == 'full'
    E
    E             - full
    E             + light)

    tests/test_factory_depth.py:116: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_the_landing_code_is_reviewed_in_depth
    1 failed, 891 passed in 137.15s (0:02:17)

### Call 67

Command:
    sed -n 92,100p tests/test_factory_depth.py; grep -rn "sensitive" -A3 .sdlc/config.toml | sed -n 1,5p; grep -n "config.toml" tests/test_setup*.py tests/test_defaults.py 2>/dev/null | head -5
Exit: 0
Output:
    def test_the_landing_code_is_reviewed_in_depth(tmp_path, capsys) -> None:
        """153 R10: this repo's own `[review] sensitive` names `closing.py`, `landing.py` and
        `autopilot.py`, so a diff touching any of them runs full depth, while one elsewhere in
        `sdlc.py` or `factory.py` stays light; and ship's `risk_paths()` names the same modules and
        not the scripts."""
        import tomllib

        listed = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
        sensitive = listed["review"]["sensitive"]
    .sdlc/config.toml:37:sensitive = [
    .sdlc/config.toml-38-  ".claude-plugin/",
    .sdlc/config.toml-39-  ".claude/settings.json",
    .sdlc/config.toml-40-  "scripts/trackers/",
    tests/test_setup_lifecycle.py:88:    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    tests/test_setup_lifecycle.py:142:    _record(repo, ".sdlc/config.toml", line=True)
    tests/test_setup_lifecycle.py:144:    assert manifest["created"] == [".sdlc/HEALTH.md", ".sdlc/config.toml"]
    tests/test_setup_lifecycle.py:150:    (repo / ".sdlc" / "config.toml").unlink()
    tests/test_setup_lifecycle.py:275:    (repo / ".sdlc" / "config.toml").write_text('[commands]\ngate = "true"\n', encoding="utf-8")

### Call 68

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_depth.py::test_the_landing_code_is_reviewed_in_depth
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.92s

### Call 69

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py tests/test_board.py 2>&1 | tail -8
Exit: 0
Output:
    E
    E         Extra items in the left set:
    E         'eject'

    tests/test_board.py:3695: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_stops_status_reads_are_the_ones_the_factory_writes
    1 failed, 700 passed, 68 skipped in 148.10s (0:02:28)

### Call 70

Command:
    sed -n 3670,3700p tests/test_board.py
Exit: 0
Output:
        }


    @pytest.mark.portable
    def test_the_stops_status_reads_are_the_ones_the_factory_writes() -> None:
        """Nit 2026-11-19-6: `LAND_STOPS` has no twin in `factory.py`, so it is pinned against what
        the factory writes. Every step a landing records is on the track or a stop core reads, and
        every stop core reads is one a landing records."""
        scripts = ROOT / "plugins" / "factory" / "scripts"
        written = _land_steps_written(scripts / "factory.py") | _land_steps_written(
            scripts / "landing.py"
        )
        stops = set(sdlc.factory_records.LAND_STOPS)
        assert written - set(factory.LAND_STEPS) <= stops, written
        assert stops <= written, written


    @pytest.mark.portable
    def test_the_board_and_status_read_a_landing_in_flight_alike(repo, monkeypatch, capsys) -> None:
        """151 R3, R4: a landing at `ship`, `gate` or `wait` is Landing on both sides; one stopped at

### Call 71

Command:
    grep -rn '"landing\.py"\|/ "landing.py"\|scripts / "factory.py"' tests/*.py | grep -v "test_modules.py\|test_round_gate\|round_gate.py" 
Exit: 0
Output:
    tests/test_board.py:3691:    files = ("factory.py", "landing.py", "train.py", "patch_round.py")
    tests/test_git_reads.py:202:RUNNERS = {("factory.py", "_git_call"), ("landing.py", "_git_run"), ("landing.py", "_git_env")}
    tests/test_git_reads.py:210:    ("landing.py", "_kill_group"): "`taskkill`, ending a timed-out probe",
    tests/test_factory_seed.py:2261:    assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
    tests/test_land.py:2206:    for file in ("landing.py", "train.py", "patch_round.py"):
    tests/test_train.py:5466:    path = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
    tests/test_ship_ledger.py:96:    source = (ROOT / "plugins" / "factory" / "scripts" / "landing.py").read_text(encoding="utf-8")
    tests/test_windows.py:37:    REPO / "plugins" / "factory" / "scripts" / "landing.py",
    tests/test_windows.py:632:    landing = REPO / "plugins" / "factory" / "scripts" / "landing.py"
    tests/test_windows.py:648:    assert values["landing.py"] == values["sdlc.py"], values

### Call 72

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train.py tests/test_land.py > /tmp/b500/train_land.log 2>&1; echo "exit $?" >> /tmp/b500/train_land.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bkeku7f8v. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-500-train-and-patch-modules/76ac4fc4-20ff-4c57-8280-63825188a3b9/tasks/bkeku7f8v

### Call 73

Command:
    grep -n "landing.py\|landing\.py" AGENTS.md plugins/factory/README.md docs/CONTRIBUTING.md | head -40
Exit: 0
Output:
    AGENTS.md:74:`board.py` loads only when `board` runs. The factory's `landing.py` is bound the same
    AGENTS.md:77:`factory_records.py` through their binding, as `sdlc.factory_records`. `closing.py` and `landing.py`
    AGENTS.md:400:`probe` signal, never an exclusion (`run_probe()`, 365). Landing, in `scripts/landing.py`, is the
    AGENTS.md:454:(`/sdlc-factory:autopilot`, `scripts/autopilot.py`, loaded and bound as `landing.py` is) is the
    AGENTS.md:495:`plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    AGENTS.md:511:and bound as `landing.py` is; a reply whose evidence fails,
    AGENTS.md:525:bar), else records a held attempt, and never a landing step (`cmd_precheck()`, in `landing.py`), so
    plugins/factory/README.md:1570:the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    docs/CONTRIBUTING.md:313:| `plugins/factory/scripts/landing.py` | the factory's landing and train, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |

### Call 74

Command:
    sed -n 396,410p AGENTS.md; echo ----; sed -n 490,500p AGENTS.md; echo ----; sed -n 1560,1600p plugins/factory/README.md; echo ----; sed -n 305,325p docs/CONTRIBUTING.md
Exit: 0
Output:
    | `scripts/metrics.py` | what a change cost, measured at close |
    | `scripts/indicators.py` | what the retrospective's architecture pass counts, from git's output |
    | `docs/RETRO-SCORECARD.md` | the framework `/sdlc:retro` reports against: its pillars, what each metric means and where it comes from; a reference, read by nothing |
    | `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `.sdlc/templates/`; one shape, see `AGENTS.md`
    | `guide/` | the process and review guides, read in place from the plugin and never copied; a host's `.sdlc/SDLC.md` and `REVIEW.md` hold only its answers to them; one shape, see `AGENTS.md` |
    | `defaults/` | a doc `/sdlc:setup` copies into a host once, after which the host owns it: the plugin reads it, and a rerun of setup only proposes what a newer default changed (`drift`, against `.sdlc/setup.json`) (the process, review, proj
    | `plugins/factory/` | `sdlc-factory`, a second plugin with its own skills, agents and `factory.py`; its [README](../plugins/factory/README.md) describes it |
    | `plugins/factory/scripts/landing.py` | the factory's landing and train, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |
    | `.claude-plugin/` | `plugin.json` and `marketplace.json`: this repo is its own marketplace |
    | `.sdlc/` | this repo's own config and process docs |
    | `tests/` | pytest; skills are tested as text, the script by loading it by path |

    ## Writing a tracker

    A tracker is `scripts/trackers/<name>.py`; adding the file makes `archive.target = "<name>"`
    valid. `sdlc.py` loads it by path and calls `make(home, cfg)`, which returns an object with:

    - `numbers`: whether it numbers changes, from its own issues; when it doesn't, the counter does;
      `claim(slug, title, tier, used)`, `drop(url, why)`, `next_guess()`: only when it can;
    - `unavailable()`: why it can't run here, or None, without touching the network;

### Call 75

Command:
    grep -n "patch round\|patch_" AGENTS.md | head; grep -n "patch round\|patch-verdicts\|landing.py\|holding.py\|machine_pool.py" plugins/factory/README.md | head -30
Exit: 0
Output:
    234:  its reading stops, naming it, and `train --stop` carries it for a patch round. A
    248:  landing review kept, a carried fix, a stopped patch round), acceptance checks not already
    655:  doesn't follow, so it asks for no patch round; one answered in your own words is built as a
    750:### The patch round
    756:in the loop), a kept landing line no patch round has named since, a carried fix no done patch round
    761:On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    770:`patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    773:steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    789:| `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot | terminal |
    1121:                                patch round's direction, and the landing's unbuilt signal
    1122:                                names it until a done patch round does; read only while the
    1124:  build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
    1238:[patch]                                    # a patch round's review, read from the base branch
    1424:answer, kept change, carried fix or stopped patch round the build doesn't follow yet), held as
    1425:`an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the
    1426:person's patch round builds it`, since autopilot never runs a patch round; an open finding (`- FINDING:`), which no person has seen, held as `a
    1513:`land-verdicts`), a patch round (`patch`, `gate --patch`, `patch-verdicts`, and `agent`'s
    1547:in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    1552:`scripts/machine_pool.py`, loaded and bound the same way. Its docstring is the pool's rules, and
    1570:the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and

### Call 76

Command:
    sed -n 1535,1558p plugins/factory/README.md; sed -n 750,760p plugins/factory/README.md
Exit: 0
Output:
    The machine's pool (the budget and the weights, the gate queue and its slots, the holds and the
    records they leave, admission by measured fit, and the memory and CPU readings) lives in
    `scripts/machine_pool.py`, loaded and bound the same way. Its docstring is the pool's rules, and
    *One machine budget* and `MACHINE.md` say what a person sees of them. Its constants stay in
    `factory.py`, where core's copies are pinned.

    The person's writes mid-run, `tell` into a change's `decisions.md` and `instruct` into the
    supervisor ledger (`cmd_instruct()`), stay in `factory.py`, each refused in an agent's session.

    ### The patch round

    An answer you give at `stage: test`, through `/sdlc-factory:decide`, is one no builder was sent,
    and a change its landing review kept changes in, or that carries a fix from an earlier landing,
    waits on code no one has written. Each is **unbuilt**: an answer no builder report says
    `- BUILT: D<n>` for since it was raised (or, for a run from before that rule, no builder was sent
    in the loop), a kept landing line no patch round has named since, a carried fix no done patch round
    made. `ask`, `/sdlc:status` and the board name them (`build answers D<n>`, the card's
    `Answers not built · build it first`), the landing gives an `unbuilt` signal for each, so a batch
    holding one never approves itself, and the way on is `/sdlc-factory:build NNN`.

### Call 77

Command:
    grep -n "README\|AGENTS" tests/test_modules.py | grep -n "def test\|functions\|named" | head; grep -n "def test_.*docs\|def test_agents" tests/test_modules.py tests/test_*.py | head -20
Exit: 0
Output:
    tests/test_modules.py:562:def test_the_updates_docstring_holds_the_rules() -> None:
    tests/test_modules.py:571:def test_the_ci_reading_docstring_holds_the_rules() -> None:
    tests/test_modules.py:579:def test_the_upstream_docstring_holds_the_rules() -> None:
    tests/test_modules.py:588:def test_the_docs_point_to_the_new_modules() -> None:
    tests/test_modules.py:814:def test_the_train_docstring_holds_the_rules() -> None:
    tests/test_modules.py:827:def test_the_patch_round_docstring_holds_the_rules() -> None:
    tests/test_modules.py:876:def test_the_evidence_docstring_holds_the_rules() -> None:
    tests/test_modules.py:887:def test_the_docs_point_to_the_evidence_module() -> None:
    tests/test_modules.py:935:def test_the_parking_docstring_holds_the_rules() -> None:
    tests/test_modules.py:944:def test_the_docs_point_to_the_parking_module() -> None:
    tests/test_modules.py:1004:def test_the_holding_docstring_holds_the_rules() -> None:
    tests/test_modules.py:1014:def test_the_docs_point_to_the_holding_module() -> None:
    tests/test_modules.py:1059:def test_the_machine_pool_docstring_holds_the_rules() -> None:
    tests/test_modules.py:1079:def test_the_docs_point_to_the_machine_pool_module() -> None:
    tests/test_modules.py:2770:def test_agents_md_names_every_state_write_and_factory_read() -> None:
    tests/test_autopilot.py:3188:def test_the_docs_hold_the_running_code_whatever_the_guards() -> None:
    tests/test_comment_health.py:114:def test_density_counts_comment_and_docstring_lines_once():
    tests/test_comment_health.py:193:def test_token_share_is_comment_and_docstring_bytes_over_all_bytes():
    tests/test_config_resolution.py:67:def test_the_process_docs_default_to_sdlc(tmp_path: Path, capsys):
    tests/test_config_resolution.py:304:def test_docs_reviewed_is_a_list_of_paths(tmp_path: Path, capsys):

### Call 78

Command:
    sed -n 68,82p AGENTS.md
Exit: 0
Output:
    **Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
    `upstream.py`, `metrics.py`, `indicators.py`, `factory_records.py` and the trackers are loaded by
    path, never imported: `uv run --script` and the tests put different directories on `sys.path`.
    `retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
    branch's CI) and `upstream.py` (a bug filed on the plugin's repo) are bound to a live view of
    `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's stand-in reaches them;
    `board.py` loads only when `board` runs. The factory's `landing.py` is bound the same
    way to `factory.py`'s, as `factory.<name>`. `metrics.py`, `indicators.py` and `factory_records.py`
    are pure: no subprocess and no import of `sdlc.py`; the board, close and retro reach
    `factory_records.py` through their binding, as `sdlc.factory_records`. `closing.py` and `landing.py`
    are apart so `[review] sensitive` can name them: a function lives there when it is close's, the
    push's, the lock's or the landing's, or only code there calls it (`tests/test_modules.py`). Each
    module's docstring is its contract.

    **The base branch: `git.base`.** `main` in this file means the base branch a host names in

### Call 79

Command:
    uv run --group dev ruff check --output-format concise plugins/ scripts/ tests/ && sed -n 1,50p plugins/factory/scripts/landing.py | awk 'length > 100 {print NR": "length}'
Exit: 0
Output:
    All checks passed!

### Call 80

Command:
    sed -n 44,50p plugins/factory/scripts/landing.py
Exit: 0
Output:
    --close` runs it through `sdlc`'s close, which runs it once after the change lands (448). Here it
    is only named: a `deploy` signal on every change (`base_deploy()`), so no batch that deploys
    passes itself, the question's clause and `shown`'s line, and the loop's stop after a close whose
    deploy stopped, in any state but done, the change landed (`train.py`'s `_deploy_stop()`, 488), with each
    close's deploy in the exit JSON's `deploys`.
    """

### Call 81

Command:
    cat /tmp/b500/train_land.log | tail -5; sed -n 1,40p .sdlc/function-heat.py | grep -n FILES; grep -n "EVIDENCE_LIMIT\|TOP\|FILES" tests/test_function_heat.py | head
Exit: 0
Output:
    .........................................33:FILES = [
    126:        for path in heat.FILES
    129:    by_file = {path: sorted(rows, key=lambda r: -len(r["name"]))[: heat.TOP]
    132:    assert len(text.splitlines()) == 2 * heat.TOP * len(heat.FILES)
    133:    assert len(text) + 1 < retro.EVIDENCE_LIMIT
    162:    assert not found - set(heat.FILES), sorted(found - set(heat.FILES))

### Call 82

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py 2>&1 | tail -4
Exit: 0
Output:
    tests/test_function_heat.py:162: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_function_heat.py::test_heat_reads_every_factory_module - As...
    1 failed, 8 passed in 2.62s

### Call 83

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py 2>&1 | tail -6
Exit: 0
Output:
    E        +  and   20000 = retro.EVIDENCE_LIMIT

    tests/test_function_heat.py:133: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
    1 failed, 8 passed in 3.18s

### Call 84

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit 2>&1 | grep -E "^E " | head -5; sed -n 115,135p tests/test_function_heat.py
Exit: 0
Output:
    E        +  and   20000 = retro.EVIDENCE_LIMIT
        ]


    def test_this_repos_rows_stay_under_the_evidence_limit():
        """177 R10: output cut at the limit would be read as text, not rows. Every function of the
        files at its widest numbers, cut to the top, is still under it."""
        by_file = {
            path: [
                {"name": name, "commits": 10**6, "lines": 10**6}
                for name, _, _ in heat.functions((ROOT / path).read_text(encoding="utf-8"))
            ]
            for path in heat.FILES
        }
        # The longest names, so whichever `rank()` keeps, the output is no longer than this.
        by_file = {path: sorted(rows, key=lambda r: -len(r["name"]))[: heat.TOP]
                   for path, rows in by_file.items()}  # fmt: skip
        text = heat.rows(by_file)
        assert len(text.splitlines()) == 2 * heat.TOP * len(heat.FILES)
        assert len(text) + 1 < retro.EVIDENCE_LIMIT

### Call 85

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit 2>&1 | grep -E "^E +assert|passed|failed"
Exit: 0
Output:
    E       assert (21433 + 1) < 20000
    1 failed in 0.44s

### Call 86

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 0.75s

### Call 87

Command:
    mkdir -p /tmp/b500 && cat > /tmp/b500/r17.py <<'EOF'
    import re
    import subprocess
    import sys

    def git(*args):
        return subprocess.run(["git", *args], capture_output=True, encoding="utf-8", check=True).stdout

    base = git("merge-base", "HEAD", "main").strip()
    EXEMPT = {"tests/test_modules.py", "tests/round_gate.py", "tests/test_round_gate.py",
              "tests/test_windows.py", "tests/test_factory_depth.py", "tests/test_git_reads.py",
              "tests/test_function_heat.py"}

    def norm(text):
        for old, new in (("setattr(factory.train,", "setattr(factory.landing,"),
                         ("factory.train.", "factory.landing."),
                         ("setattr(factory.patch_round,", "setattr(factory,"),
                         ("factory.patch_round.", "factory."), ("TRAIN_PY", "LANDING_PY")):
            text = text.replace(old, new)
        return re.sub(r"\s+", "", text)

    bad = []
    for path in git("diff", "--name-only", base, "--", "tests/").split():
        if path in EXEMPT:
            continue
        lines = git("diff", "-U0", base, "--", path).splitlines()
        removed = [l[1:] for l in lines if l.startswith("-") and not l.startswith("---")]
        added = norm("".join(l[1:] for l in lines if l.startswith("+") and not l.startswith("+++")))
        for line in removed:
            if ("def test_" in line or "assert" in line) and norm(line) not in added:
                bad.append(f"{path}: {line.strip()}")
    print("\n".join(bad))
    sys.exit(1 if bad else 0)
    EOF
    uv run --group dev python /tmp/b500/r17.py
Exit: 1
Output:
    tests/test_land.py: assert factory.landing.patch_unamended(tree, folder) == [1]
    tests/test_land.py: assert factory.landing.patch_unamended(tree, folder) == []
    tests/test_land.py: assert _run(capsys, factory.landing.cmd_train, root)[1]["next"] == "eject", (
    tests/test_patch_round.py: assert factory._patch_diff(root, base)[1] == ["src/a.py"], "a new file is the round's path"

### Call 88

Command:
    git diff -U1 -- tests/test_land.py | grep -n -A6 'cmd_train, root)\[1\]\["next"\] == "eject"' | head -20; git diff -U1 -- tests/test_patch_round.py | grep -n -B2 -A6 '_patch_diff(root, base)\[1\]'
Exit: 0
Output:
    214-
    215-@@ -2533,3 +2534,3 @@ def test_a_landing_leaves_out_what_the_base_ignores(tmp_path, capsys) -> None:
    216-     _train(root, capsys, [tree])
    217--    code, reading = _run(capsys, factory.landing.cmd_train, root)
    218-+    code, reading = _run(capsys, factory.train.cmd_train, root)
    219-     assert reading["next"] == "stack", reading
    33-@@ -202,6 +202,8 @@ def test_patch_records_what_the_round_is_sent_and_nothing_else(
    34-     assert factory.vouched(root, folder, ask)
    35:-    assert factory._patch_diff(root, base)[1] == [], "the tree as the round opened"
    36:+    assert factory.patch_round._patch_diff(root, base)[1] == [], "the tree as the round opened"
    37-     (root / "src").mkdir()
    38-     (root / "src" / "a.py").write_text("a = 1\n", encoding="utf-8")
    39:-    assert factory._patch_diff(root, base)[1] == ["src/a.py"], "a new file is the round's path"
    40:+    assert factory.patch_round._patch_diff(root, base)[1] == ["src/a.py"], (
    41-+        "a new file is the round's path"
    42-+    )
    43-     assert _git(root, "status", "--porcelain", "--", ".git") == "", "the real index untouched"
    44-@@ -305,3 +307,3 @@ def test_a_review_is_due_on_a_sensitive_path_or_past_the_base_branchs_size(tmp_p
    45-     assert any("patch is read from the base branch's" in w for w in warnings), warnings
    46--    due = factory.patch_review_due

### Call 89

Command:
    grep -rn "patch_unamended\|patch_amended" tests/*.py | grep -v "factory.patch_round.patch_\(un\)\?amended(" | head
Exit: 0
Output:
    tests/test_modules.py:228:    "patch_unamended", "patch_amended",

### Call 90

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/b500/r17.py")
    s = p.read_text()
    s = s.replace('''    for old, new in (("setattr(factory.train,", "setattr(factory.landing,"),''', '''    for old, new in (("factory.patch_round.patch_unamended", "factory.landing.patch_unamended"),
                         ("factory.patch_round.patch_amended", "factory.landing.patch_amended"),
                         ("setattr(factory.train,", "setattr(factory.landing,"),''')
    s = s.replace('''    return re.sub(r"\\s+", "", text)''', '''    return re.sub(r"[\\s()]+", "", text)''')
    p.write_text(s)
    EOF
    grep -n "re.sub\|patch_unamended" /tmp/b500/r17.py; uv run --group dev python /tmp/b500/r17.py
Exit: 0
Output:
    14:    for old, new in (("factory.patch_round.patch_unamended", "factory.landing.patch_unamended"),
    21:    return re.sub(r"[\s()]+", "", text)

### Call 91

Command:
    cat /tmp/b500/train_land.log | tail -3
Exit: 0
Output:
    .....................................................................

### Call 92

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20; tail -3 /tmp/b500/train_land.log
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the
                  board
    .........F.............................F......s......................... [ 23%]
    ........................................................................ [ 35%]
    ................................

### Call 93

Command:
    uv run --quiet --script scripts/sdlc.py accept 500
Exit: 0
Output:
          "command": "test \"$(wc -l < plugins/factory/scripts/landing.py)\" -lt 4000 && test \"$(wc -l < plugins/factory/scripts/train.py)\" -gt 1500",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Tests changed only in how they reach a moved name",
          "command": "uv run --quiet --group dev python - <<'EOF'\nimport re\nimport subprocess\nimport sys\n\n\ndef git(*args):\n    return subprocess.run([\"git\", *args], capture_output=True, encoding=\"utf-8\", check=True).stdout\n\n\nbase
          "exit": 0,
          "passed": true,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 94

Command:
    for i in $(seq 80); do grep -q "^exit" /tmp/b500/train_land.log && break; sleep 10; done; tail -30 /tmp/b500/train_land.log | grep -E "FAILED|passed|failed|exit"
Exit: 75
Output:
    500-train-and-patch-modules: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 95

Command:
    for i in $(seq 80); do grep -q "^exit" /tmp/b500/train_land.log && break; sleep 10; done; tail -30 /tmp/b500/train_land.log | grep -E "FAILED|passed|failed|exit"
Exit: 75
Output:
    500-train-and-patch-modules: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 96

Command:
    grep -E "^(FAILED|E  )|passed|^exit" /tmp/b500/train_land.log | head -30
Exit: 0
Output:
    E       AttributeError: module 'factory_landing' has no attribute 'cmd_train'
    E       AttributeError: module 'factory_landing' has no attribute 'cmd_train'
    E       AssertionError: def _land_step(root: Path, ident: str, by: str) -> int:
    E             """`cmd_land()`'s body, under the memo it opens."""
    E             folder, refusal = factory.find_change(root, ident)
    E             out: dict = {"change": None, "state": "refused", "refusals": [], "filed_nits": []}
    E             refusal = factory.by_refusal(root, by) or refusal
    E             if refusal:
    E                 return factory.emit({**out, "refusals": [refusal]}, 1)
    E             out["change"] = folder.name
    E             nits: list[str] = []
    E             ready_ = _land_readiness(root, folder, by)
    E             if ready_["refusal"]:
    E                 return factory.emit({**out, "refusals": [ready_["refusal"]]}, 1)
    E             meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))
    E             whose = {"persons": ready_["persons"], "proposed": ready_["proposed"]}
    E             # Before anything is committed, every gate, build and accept record in the folder is one the
    E             # script wrote (199); the train then gates the commit made here, a train of one included.
    E             landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    E             if landing_ and (forged := forged_records(root, folder)):

### Call 97

Command:
    grep -nE "^FAILED|passed|failed|^exit|^_{5,} " /tmp/b500/train_land.log | head -40
Exit: 0
Output:
    298:E             elif factory._commit_failed(root, folder):
    301:E                 # checks must have passed on it as it stands, an edit since included (316).
    320:E                     plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
    338:___________ test_a_carried_fix_it_cant_vouch_for_is_none[unvouched] ____________
    370:____________ test_a_carried_fix_it_cant_vouch_for_is_none[unticked] ____________
    402:_______________ test_only_a_kept_change_goes_back_to_the_factory _______________
    456:FAILED tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names
    457:FAILED tests/test_train.py::test_the_loops_run_with_no_memo - AttributeError:...
    458:FAILED tests/test_land.py::test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack
    459:FAILED tests/test_land.py::test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was
    460:FAILED tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo
    461:FAILED tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move
    462:FAILED tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit
    463:FAILED tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo - A...
    464:FAILED tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list
    465:FAILED tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none[unvouched]
    466:FAILED tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none[unticked]
    467:FAILED tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory
    468:12 failed, 595 passed, 1 skipped in 753.83s (0:12:33)
    469:exit 1

### Call 98

Command:
    sed -n 11,34p /tmp/b500/train_land.log; sed -n 35,60p /tmp/b500/train_land.log | grep -B3 -A3 "Error\|>" | head -30
Exit: 0
Output:
    tests/test_train.py:2774: AssertionError
    _______________________ test_the_loops_run_with_no_memo ________________________

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-3276/test_the_loops_run_with_no_mem0')
    capsys = <_pytest.capture.CaptureFixture object at 0x109207cb0>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x109237c20>

        @needs_uv
        def test_the_loops_run_with_no_memo(tmp_path, capsys, monkeypatch) -> None:
            """385 R4: `train --run` entered under an open memo, as `main()` enters it, runs its body with
            none: each of the loop's own calls (`_run_one()`, `_run_retried()`, `_run_end()`) finds
            `_GIT_MEMO` None, each step opening its own; once it returns, the outer memo is back, emptied.
    --
            _begin(root, capsys)
            seen: list[tuple[str, bool]] = []

            def wrap(name: str) -> None:
                real = getattr(factory.landing, name)

                def wrapped(*args, **kwargs):

### Call 99

Command:
    grep -n "_run_one\|_run_group\|cmd_train\|cmd_resolve\|_run_env\|\"landing\"\|landing" tests/test_train.py | grep -iv "factory.train\.\|factory.landing\.\(cmd_land\|land_\)" | grep -n "getattr\|setattr\|\[\"\|, \"\|(\"" | head -20
Exit: 0
Output:
    4:897:    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round opened"
    6:924:        "and the rest landed; a conflict resolved by one landing agent and reviewed again), "
    8:931:    assert "its builder" not in plain, "one landing agent, never each change's own builder"
    11:1307:    wrap(factory.landing, "cmd_land")
    12:1308:    wrap(factory.landing, "cmd_land_close")
    20:1555:    assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
    24:2028:    monkeypatch.setattr(factory.landing, "_status_entries", counted)
    25:2057:    monkeypatch.setattr(factory.landing, "_status_entries", lambda root: None)
    29:2597:    monkeypatch.setattr(factory.landing, "_z_listing", lambda *a: None)
    35:2920:    monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))
    36:2927:    monkeypatch.setattr(factory.train, "_run_group", group)
    39:2984:    monkeypatch.setattr(factory.train, "_run_group", group)
    40:2995:    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    42:3012:    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    44:3032:    assert met(said(["land", "002-bb"])), "a landing command's stderr"
    45:3039:    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    46:3052:    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    54:3359:    monkeypatch.setattr(factory.train, "_run_group", idle)
    56:3405:        real = getattr(factory.landing, name)
    57:3411:        monkeypatch.setattr(factory.landing, name, wrapped)

### Call 100

Command:
    grep -n '"next": "gate"\|"next": "review"\|done("gate"\|done("review"\|out\["next"\] = "review"\|out\["next"\] = "gate"' plugins/factory/scripts/*.py /tmp/b500/orig/landing.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3421:        out["next"] = "gate"
    plugins/factory/scripts/landing.py:3425:        out["next"] = "review"
    plugins/factory/scripts/patch_round.py:412:        return {**out, "next": "gate"}
    plugins/factory/scripts/patch_round.py:415:            return {**out, "next": "gate"}
    plugins/factory/scripts/patch_round.py:420:        return {**out, "next": "gate"}
    plugins/factory/scripts/patch_round.py:431:            return {**out, "next": "review", "missing": missing}
    plugins/factory/scripts/train.py:914:        return {"next": "gate", "change": live[m - 1], "prefix": m, "of": m}
    plugins/factory/scripts/train.py:931:    return {"next": "gate", "change": live[p - 1], "prefix": p, "of": m, "green": green, "red": red}
    /tmp/b500/orig/landing.py:4123:        return {"next": "gate", "change": live[m - 1], "prefix": m, "of": m}
    /tmp/b500/orig/landing.py:4140:    return {"next": "gate", "change": live[p - 1], "prefix": p, "of": m, "green": green, "red": red}
    /tmp/b500/orig/landing.py:5695:        out["next"] = "gate"
    /tmp/b500/orig/landing.py:5699:        out["next"] = "review"

### Call 101

Command:
    cat > /tmp/b500/dbg.py <<'EOF'
    import inspect, re, sys
    sys.path.insert(0, "tests")
    import factory_helpers as h
    f = h.factory
    print(type(f.train._train_gate), f.train._train_gate.__module__)
    src = inspect.getsource(f.train._train_gate)
    print(src[:300])
    print(re.findall(r'"next": "(\w+)"', src))
    EOF
    uv run --group dev python /tmp/b500/dbg.py 2>&1 | tail -15
Exit: 0
Output:
    <class 'function'> factory_train
    def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
        """`_named_gate()`'s step, but that a `gate` it names on a change whose round gate passed on
        the tree that lands (`reusable_gate()`, 484) is settled: a full-scope one by a reused PASS
        (`_reuse_gat
    ['stop']

### Call 102

Command:
    sed -n 3398,3425p tests/test_train.py; grep -n "getattr(factory.landing\|setattr(factory.landing, name\|(factory.landing, \"\w*\")\|factory.landing, n\b" tests/test_land.py tests/test_train.py tests/*.py | head -20
Exit: 0
Output:
            outer = factory._GIT_MEMO
            assert factory._git(root, "rev-parse", "HEAD")
            code, out, _ = _loop(root, capsys)
            assert factory._GIT_MEMO is outer and outer == {}, "the outer memo, back and emptied"
        assert (code, out.get("done")) == (0, True), out
        assert {n for n, _ in seen} == {"_run_one", "_run_retried", "_run_end"}, seen
        assert all(none for _, none in seen), f"the loop ran with a memo open: {seen}"


    @needs_uv
    tests/test_train.py:1307:    wrap(factory.landing, "cmd_land")
    tests/test_train.py:1308:    wrap(factory.landing, "cmd_land_close")
    tests/test_train.py:3405:        real = getattr(factory.landing, name)
    tests/test_train.py:3411:        monkeypatch.setattr(factory.landing, name, wrapped)
    tests/test_train.py:3713:    assert not hasattr(factory.landing, "LAND_TRAIN"), "one name, factory.py's"
    tests/test_train.py:1307:    wrap(factory.landing, "cmd_land")
    tests/test_train.py:1308:    wrap(factory.landing, "cmd_land_close")
    tests/test_train.py:3405:        real = getattr(factory.landing, name)
    tests/test_train.py:3411:        monkeypatch.setattr(factory.landing, name, wrapped)
    tests/test_train.py:3713:    assert not hasattr(factory.landing, "LAND_TRAIN"), "one name, factory.py's"

### Call 103

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text(encoding="utf-8")
    old = '''    def wrap(name: str) -> None:
            real = getattr(factory.landing, name)

            def wrapped(*args, **kwargs):
                seen.append((name, factory._GIT_MEMO is None))
                return real(*args, **kwargs)

            monkeypatch.setattr(factory.landing, name, wrapped)

        for name in ("_run_one", "_run_retried", "_run_end"):'''
    new = old.replace("getattr(factory.landing, name)", "getattr(factory.train, name)").replace(
        "monkeypatch.setattr(factory.landing, name, wrapped)", "monkeypatch.setattr(factory.train, name, wrapped)")
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    grep -n "cmd_train" /tmp/b500/train_land.log | head -5; sed -n 99,122p /tmp/b500/train_land.log | grep -B12 "AttributeError" | head -20
Exit: 0
Output:
    94:>       code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    96:E       AttributeError: module 'factory_landing' has no attribute 'cmd_train'
    118:>       code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    120:E       AttributeError: module 'factory_landing' has no attribute 'cmd_train'
    148:>           L.cmd_train(root, begin=["001"], by="person")
            the train, ejected on a refusal naming the conflict; the rest begin. With nothing left, begin
            refuses and writes no train."""
            L = factory.landing
            root = _repo(tmp_path)
            stale = _ready(root, "stale", "stale's one")
            (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8")
            _git(root, "commit", "-q", "-am", "main edits the same line")
            for k in range(1, 25):
                _move(root, k)
            head = _git(stale, "rev-parse", "HEAD")
    >       code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
                                     ^^^^^^^^^^^
    E       AttributeError: module 'factory_landing' has no attribute 'cmd_train'

    tests/test_land.py:5042: AttributeError

### Call 104

Command:
    grep -n "L = factory.landing" tests/*.py; grep -on "\bL\.\w*" tests/test_land.py | awk -F: '{print $3}' | sort | uniq -c
Exit: 0
Output:
    tests/test_autopilot.py:264:    L = factory.landing
    tests/test_land.py:3697:    L = factory.landing
    tests/test_land.py:3807:    L = factory.landing
    tests/test_land.py:5010:    L = factory.landing
    tests/test_land.py:5034:    L = factory.landing
    tests/test_land.py:5063:    L = factory.landing
    tests/test_land.py:5094:    L = factory.landing
    tests/test_land.py:5121:    L = factory.landing
    tests/test_land.py:5143:    L = factory.landing
    tests/test_land.py:6393:    L = factory.landing
    tests/test_land.py:6412:    L = factory.landing
    tests/test_land.py:6428:    L = factory.landing
    tests/test_land.py:6454:    L = factory.landing
    tests/test_land.py:6492:    L = factory.landing
    tests/test_train.py:5740:    L = factory.landing
      56

### Call 105

Command:
    cat > /tmp/b500/alias.py <<'EOF'
    import ast, json, sys
    m = json.load(open("/tmp/b500/moved.json"))
    TRAIN = set(m["train"]) | {"_tree_changed"}; PL = set(m["patch_l"])
    for path in sys.argv[1:]:
        tree = ast.parse(open(path).read())
        for fn in ast.walk(tree):
            if not isinstance(fn, ast.FunctionDef): continue
            aliased = any(isinstance(n, ast.Assign) and ast.unparse(n.value) == "factory.landing" for n in fn.body)
            if not aliased: continue
            names = set()
            for n in ast.walk(fn):
                if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == "L":
                    names.add(n.attr)
                if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "setattr" and n.args and ast.unparse(n.args[0]) == "L":
                    names.add(ast.unparse(n.args[1]).strip("'\""))
            print(path, fn.name, fn.lineno, "moved:", sorted(names & (TRAIN | PL)), "stay:", sorted(names - TRAIN - PL))
    EOF
    uv run --group dev python /tmp/b500/alias.py tests/test_land.py tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    tests/test_land.py test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names 3694 moved: [] stay: ['covering_none', 'recover_subjects', 'unrecovered']
    tests/test_land.py test_a_recover_subject_with_too_many_brace_paths_is_none 3804 moved: [] stay: ['RECOVER_PATHS_MAX', 'recover_subjects']
    tests/test_land.py test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack 5006 moved: ['cmd_train'] stay: ['cmd_land_check']
    tests/test_land.py test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was 5029 moved: ['cmd_train'] stay: []
    tests/test_land.py test_a_begin_killed_after_a_move_leaves_its_undo 5058 moved: ['cmd_train'] stay: []
    tests/test_land.py test_a_put_back_returns_a_moved_change_to_before_its_move 5090 moved: ['cmd_train'] stay: ['cmd_land']
    tests/test_land.py test_a_stop_offers_no_undo_that_would_drop_a_landed_commit 5117 moved: ['_landing_commit', 'cmd_train'] stay: ['cmd_land']
    tests/test_land.py test_a_stop_straight_after_land_offers_no_undo 5139 moved: ['cmd_train'] stay: ['cmd_land']
    tests/test_land.py _carrying 6390 moved: ['LAND_FIX_CARRIED'] stay: []
    tests/test_land.py test_a_carried_fix_it_cant_vouch_for_is_none 6409 moved: [] stay: ['carried_fix', 'cmd_land_check']
    tests/test_land.py test_land_check_signals_or_excludes_a_kept_change 6425 moved: [] stay: ['cmd_land_check']
    tests/test_land.py test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself 6448 moved: [] stay: ['cmd_land_check']
    tests/test_land.py test_only_a_kept_change_goes_back_to_the_factory 6485 moved: ['cmd_resolve'] stay: ['_accept_state', '_land_gate_state', '_preflight', 'cmd_land_check', 'land_mended', 'land_reasked', 'land_verdict']
    tests/test_train.py test_only_the_persons_train_records_a_relanded_landing_as_theirs 5736 moved: [] stay: ['_relanded_by_person']
    tests/test_autopilot.py test_every_signal_has_a_kind 259 moved: [] stay: ['SIGNAL_KINDS', '_preflight', '_unreviewed_at_test', 'base_deploy', 'close_keys_set', 'cmd_land_check', 'land_parts', 'land_question', 'land_shown', 'land_signals', '

### Call 106

Command:
    grep -nE "\bL\.(cmd_train|_landing_commit|LAND_FIX_CARRIED|cmd_resolve)\b" tests/test_land.py
Exit: 0
Output:
    5018:    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    5024:    code, out = _run(capsys, L.cmd_train, root)
    5042:    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    5046:    code, out = _run(capsys, L.cmd_train, root, begin=["001", "002"], by="person")
    5051:    code, out = _run(capsys, L.cmd_train, root)
    5076:        L.cmd_train(root, begin=["001"], by="person")
    5082:    code, out = _run(capsys, L.cmd_train, root, stop=True)
    5100:    code, out = _run(capsys, L.cmd_train, root, stop=True)
    5105:    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    5110:    code, out = _run(capsys, L.cmd_train, root, stop=True)
    5125:    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    5129:    code, out = _run(capsys, L.cmd_train, root)
    5130:    code, out = _run(capsys, L.cmd_train, root, stop=True)
    5133:    assert L._landing_commit(tree, tree.name) is not None, "still its landing commit"
    5147:    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    5153:    code, out = _run(capsys, L.cmd_train, root, stop=True)
    6394:    path = folder / L.LAND_FIX_CARRIED
    6526:        ln for ln in inspect.getsource(L.cmd_resolve).splitlines() if '"a second conflict' in ln

### Call 107

Command:
    grep -nE "\bL\.(cmd_land|cmd_land_check)\b" tests/test_land.py | awk -F: '$1>5000 && $1<5160'; sed -n 6522,6530p tests/test_land.py
Exit: 0
Output:
    5014:    code, batch = _run(capsys, L.cmd_land_check, root, [])
    5098:    code, out = _run(capsys, L.cmd_land, tree, "001", "person")
    5127:    code, out = _run(capsys, L.cmd_land, tree, "001", "person")
    5149:    code, out = _run(capsys, L.cmd_land, tree, "001", "person")
        monkeypatch.setattr(L, "land_reasked", lambda folder, n: {"behaviour"})
        said["reask"] = stop(unread)
        # A second conflict aborts its rebase in `cmd_resolve()`, worded there alone.
        said["conflict"] = next(
            ln for ln in inspect.getsource(L.cmd_resolve).splitlines() if '"a second conflict' in ln
        )
        root, folder = _checked_alone(tmp_path / "check", monkeypatch)
        monkeypatch.setattr(
            L, "_preflight", lambda f, t: ({"risk": {"irreversible": ["db/1.sql"]}}, "")

### Call 108

Command:
    uv run --group dev python - <<'EOF'
    import ast
    from pathlib import Path
    p = Path("tests/test_land.py")
    src = p.read_text(encoding="utf-8")
    lines = src.split("\n")
    tree = ast.parse(src)
    to_train = {"test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack",
                "test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was",
                "test_a_begin_killed_after_a_move_leaves_its_undo",
                "test_a_put_back_returns_a_moved_change_to_before_its_move",
                "test_a_stop_offers_no_undo_that_would_drop_a_landed_commit",
                "test_a_stop_straight_after_land_offers_no_undo", "_carrying"}
    done = set()
    for fn in tree.body:
        if isinstance(fn, ast.FunctionDef) and fn.name in to_train:
            for i in range(fn.lineno - 1, fn.end_lineno):
                ln = lines[i]
                if ln.strip() == "L = factory.landing":
                    lines[i] = ln.replace("factory.landing", "factory.train")
                for stay in ("cmd_land_check", "cmd_land"):
                    ln2 = lines[i]
                    import re
                    lines[i] = re.sub(rf"\bL\.{stay}\b", f"factory.landing.{stay}", ln2)
            done.add(fn.name)
        if isinstance(fn, ast.FunctionDef) and fn.name == "test_only_a_kept_change_goes_back_to_the_factory":
            for i in range(fn.lineno - 1, fn.end_lineno):
                lines[i] = lines[i].replace("inspect.getsource(L.cmd_resolve)", "inspect.getsource(factory.train.cmd_resolve)")
            done.add(fn.name)
    assert done == to_train | {"test_only_a_kept_change_goes_back_to_the_factory"}, done
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/b500/alias.py tests/test_land.py | grep -v "moved: \[\]"; uv run --group dev ruff format tests/test_land.py tests/test_train.py && uv run --group dev ruff check --output-format concise tests/
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 109

Command:
    sed -i.bak 's/== "factory.landing"/in ("factory.landing", "factory.train")/' /tmp/b500/alias.py && rm /tmp/b500/alias.py.bak && uv run --group dev python /tmp/b500/alias.py tests/test_land.py | awk '{print $2, $4, $5, $6, $7, $8, $9}'; uv run --group dev python /tmp/b500/r17.py
Exit: 0
Output:
    test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names moved: [] stay: ['covering_none', 'recover_subjects', 'unrecovered']
    test_a_recover_subject_with_too_many_brace_paths_is_none moved: [] stay: ['RECOVER_PATHS_MAX', 'recover_subjects']
    test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack moved: ['cmd_train'] stay: []
    test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was moved: ['cmd_train'] stay: []
    test_a_begin_killed_after_a_move_leaves_its_undo moved: ['cmd_train'] stay: []
    test_a_put_back_returns_a_moved_change_to_before_its_move moved: ['cmd_train'] stay: []
    test_a_stop_offers_no_undo_that_would_drop_a_landed_commit moved: ['_landing_commit', 'cmd_train'] stay: []
    test_a_stop_straight_after_land_offers_no_undo moved: ['cmd_train'] stay: []
    _carrying moved: ['LAND_FIX_CARRIED'] stay: []
    test_a_carried_fix_it_cant_vouch_for_is_none moved: [] stay: ['carried_fix', 'cmd_land_check']
    test_land_check_signals_or_excludes_a_kept_change moved: [] stay: ['cmd_land_check']
    test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself moved: [] stay: ['cmd_land_check']
    test_only_a_kept_change_goes_back_to_the_factory moved: [] stay: ['_accept_state', '_land_gate_state', '_preflight',

### Call 110

Command:
    sed -n 212,240p /tmp/b500/train_land.log; sed -n 320,337p /tmp/b500/train_land.log
Exit: 0
Output:
    E             # script wrote (199); the train then gates the commit made here, a train of one included.
    E             landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    E                     plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
    E                     return _land_refused(root, folder, out, why, plain)
    E             elif meta.get("stage") == "shipped" and factory.patch_round.patch_unamended(root, folder):
    E                 # A change a train put back, with a done patch round: amended into its landing commit
    E                 # (456 R18), so a later put-back keeps it.
    E                 if why := _amend_patch(root, folder):
    E                     plain = PATCH_STRAYS if why.startswith("untracked") else None
    E                     return _land_refused(root, folder, out, why, plain)
    E             # Else landed before, its commit made: it stands, and the train stacks it.
    E             if landing_:
    E                 _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
    E             out.update(head=factory._git(root, "rev-parse", "--short", "HEAD"), retired_nits=nits)
    E             out.update(state="committed", round=factory.land_round(folder) or None)
    E             return factory.emit(out)
    E
    E       assert ('_untracked_outside(' in 'def _land_step(root: Path, ident: str, by: str) -> int:\n    """`cmd_land()`\'s body, under the memo it opens."""\n  ...its=nits)\n    out.update(state="committed", round=factory.land_round(folder)

    tests/test_land.py:5600: AssertionError

### Call 111

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names tests/test_train.py::test_the_loops_run_with_no_memo tests/test_land.py::test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack tests/test_land.py::test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory
Exit: 0
Output:
    ............                                                             [100%]
    12 passed in 11.84s

### Call 112

Command:
    grep -n "^def build_due\|factory.landing._amend_record(\|'GIT_EDITOR': 'true'\|\"GIT_EDITOR\": \"true\"\|^factory = None" plugins/factory/scripts/train.py; grep -n "^def carried_fix" plugins/factory/scripts/landing.py; grep -n "^def patch_amended" plugins/factory/scripts/patch_round.py; grep -n "^def _patch_cfg\|^    _memo_commands(mod)" plugins/factory/scripts/factory.py
Exit: 0
Output:
    23:through `factory.landing._amend_record()`.
    60:factory = None  # factory.py's own names, bound by factory.py right after it loads this file
    391:    factory.landing._amend_record(
    934:def build_due(tree: Path, base: str) -> bool:
    1425:        factory.landing._amend_record(tree, folder)
    1456:            factory.landing._amend_record(tree, folder)
    2112:    env = {"GIT_EDITOR": "true"}
    2147:        if why := factory.landing._amend_record(root, folder):
    3269:def carried_fix(root: Path, folder: Path) -> dict | None:
    572:def patch_amended(root: Path, folder: Path) -> list[int]:
    8113:def _patch_cfg(root: Path) -> tuple[dict, list[str]]:
    13690:    _memo_commands(mod)
    13708:    _memo_commands(mod)
    13726:    _memo_commands(mod)
    13743:    _memo_commands(mod)
    13761:    _memo_commands(mod)
    13779:    _memo_commands(mod)
    13798:    _memo_commands(mod)
    13815:    _memo_commands(mod)

### Call 113

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_git_reads.py::test_every_command_function_opens_the_memo tests/test_modules.py::test_the_train_lives_in_train tests/test_modules.py::test_the_landing_lives_in_landing tests/test_modules.py::test_the_patch_round_lives_in_patch_round tests/test_modules.py::test_the_patch_rounds_neighbours_stay tests/test_modules.py::test_no_name_is_defined_twice_across_the_split tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_round_gate.py::test_every_trigger_path_exists 2>&1 | grep -E "^E  +(Assertion|[A-Za-z]+Error)|^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: a command function that opens no memo: ['factory.train.cmd_resolve', 'factory.train.cmd_train']
    E       AssertionError: train.py lacks ['build_due']
    E       AssertionError: landing.py lacks ['carried_fix']
    E       AssertionError: patch_round.py lacks ['patch_amended']
    E       AssertionError: factory.py no longer defines ['_patch_cfg']
    E           AssertionError: train.py defines these again: ['STATE_FILES']
    E       AssertionError: train.py commits: ['line 2148: _land_commit()']
    E       AssertionError: {('closing.py', '_push'): ["{'GIT_TERMINAL_PROMPT': '0'}"], ('retro.py', 'fetch_host'): ["{'GIT_TERMINAL_PROMPT': '0'}..._FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"], ('sdlc.py', 'cmd_resolve'): ["{'GIT_
    E           AssertionError: tests/test_train.py
    FAILED tests/test_git_reads.py::test_every_command_function_opens_the_memo - ...
    FAILED tests/test_modules.py::test_the_train_lives_in_train - AssertionError:...
    FAILED tests/test_modules.py::test_the_landing_lives_in_landing - AssertionEr...
    FAILED tests/test_modules.py::test_the_patch_round_lives_in_patch_round - Ass...
    FAILED tests/test_modules.py::test_the_patch_rounds_neighbours_stay - Asserti...
    FAILED tests/test_modules.py::test_no_name_is_defined_twice_across_the_split
    FAILED tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing[train.py]
    FAILED tests/test_modules.py::test_each_git_call_keeps_its_overrides - Assert...
    FAILED tests/test_round_gate.py::test_every_trigger_path_exists - AssertionEr...
    9 failed, 1 passed in 2.07s

### Call 114

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_git_reads.py::test_every_command_function_opens_the_memo tests/test_modules.py::test_the_train_lives_in_train tests/test_modules.py::test_the_landing_lives_in_landing tests/test_modules.py::test_the_patch_round_lives_in_patch_round tests/test_modules.py::test_the_patch_rounds_neighbours_stay tests/test_modules.py::test_no_name_is_defined_twice_across_the_split tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_round_gate.py::test_every_trigger_path_exists
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed in 3.79s

### Call 115

Command:
    git grep -n "machine_pool.py" -- README.md docs plugins/factory/README.md AGENTS.md .sdlc/*.md | grep -v "^AGENTS.md:50[0-9]" | head; git grep -nE "TOP\b|top 10|top ten" -- docs README.md .sdlc/*.md .sdlc/function-heat.py | head; git grep -n "landing.py.*autopilot.py\|autopilot.py.*landing.py" -- docs README.md plugins/factory/README.md .sdlc/*.md AGENTS.md | head
Exit: 0
Output:
    plugins/factory/README.md:1552:`scripts/machine_pool.py`, loaded and bound the same way. Its docstring is the pool's rules, and
    AGENTS.md:457:(`/sdlc-factory:autopilot`, `scripts/autopilot.py`, loaded and bound as `landing.py` is) is the

### Call 116

Command:
    git grep -n "landing\.py\|landing\._\|landing\.cmd_train\|landing\.cmd_resolve" -- docs README.md plugins/factory/README.md .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md plugins/factory/skills plugins/factory/agents plugins/factory/prompts skills agents | head -20
Exit: 0
Output:
    .sdlc/REVIEW.md:70:  (`evidence.py`, `factory.py`, `landing.py`) that judges or parses an agent's reply (the evidence
    .sdlc/REVIEW.md:93:  another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
    docs/CONTRIBUTING.md:313:| `plugins/factory/scripts/landing.py` | the factory's landing, its one place that commits, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py
    docs/CONTRIBUTING.md:314:| `plugins/factory/scripts/train.py` | the landing train and `resolve`, the code that moves a host's branches, loaded and bound as `landing.py` is and listed in `[review] sensitive` too; it commits nothing |
    docs/CONTRIBUTING.md:315:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    plugins/factory/README.md:1570:the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    plugins/factory/README.md:1577:`landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in

### Call 117

Command:
    sed -n 66,74p .sdlc/REVIEW.md; sed -n 90,96p .sdlc/REVIEW.md
Exit: 0
Output:
    - **A doc's claim the change made false.** A sentence in `AGENTS.md`, `docs/REFERENCE.md`,
      `docs/CONTRIBUTING.md` or a README that names the function, the command or the rule this diff
      changed, and still says what it did before. Grep the docs for each name the diff touches.
    - **A reader of what an agent writes, built for one shape.** Code in `plugins/factory/scripts/`
      (`evidence.py`, `factory.py`, `landing.py`) that judges or parses an agent's reply (the evidence
      check's citations, an approver's `- RECOVER:` and `- ESCALATED:` lines, a spec draft's split)
      matches the shape the spec imagined, one line at a time, and an agent writes another: a `;`
      chain or a pipe, a command over several lines, an expected non-zero exit, a line in backticks,
      an item with indented steps, a fence inside notes. The reply is refused, so the run spends its
      naming the rest.
    - **Two versions of the plugin's code in one run.** A long-lived process (autopilot's loop, a
      landing run from the base branch) keeps one version in memory while the steps it starts load
      another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
      landed edit to `factory.py` run by the next step of the loop that landed it. Look for each
      process that outlives a landing, and what it calls by path afterwards.
    - **A new rule blind to a kind already there.** A reading over the decision ledger, a run's records

### Call 118

Command:
    sed -n 69,73p .sdlc/REVIEW.md | awk '{print length": "$0}'
Exit: 0
Output:
    95: - **A reader of what an agent writes, built for one shape.** Code in `plugins/factory/scripts/`
    116:   (`evidence.py`, `factory.py`, `landing.py`, `patch_round.py`) that judges or parses an agent's reply (the evidence
    95:   check's citations, an approver's `- RECOVER:` and `- ESCALATED:` lines, a spec draft's split)
    93:   matches the shape the spec imagined, one line at a time, and an agent writes another: a `;`
    96:   chain or a pipe, a command over several lines, an expected non-zero exit, a line in backticks,

### Call 119

Command:
    grep -n "^# ---" plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/factory.py | head -30; sed -n 60,80p plugins/factory/scripts/train.py
Exit: 0
Output:
    # How many times the loop runs a step that met git's lock, and the seconds it waits before each
    # try after the first: a few seconds in all, the length of another process's `git status`.
    LOCK_TRIES = 4


    LOCK_WAIT = 2.0


    def drop_entries(root: Path, ids: list[str]) -> list[str]:
        """Delete each entry `ids` names, by id alone, from the checkout's register, its heading up to
        the next heading outside a fence, every other line left byte for byte. The ids it deleted, in
        the register's order."""
        register = root / factory.INBOX
        if not register.is_file():
            return []
        kept, gone, dropping, fenced = [], [], False, False
        for line in register.read_text(encoding="utf-8").splitlines(keepends=True):
            if factory.FENCE_RE.match(line):

### Call 120

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 500
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/500-train-and-patch-modules/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 121

Command:
    sed -n 1,80p plugins/factory/scripts/evidence.py | grep -n -i -A3 "cd \|leading" | head -30
Exit: 0
Output:
    49:A `cd` home (305, 322). A citation no call ran as written, led by `cd <dir> && ` with `<dir>`
    50-the session's own checkout (`_own_checkout()`: its path as the record writes it, or a bare
    51-`<path-to-clone>`), is judged as the rest of its chain (`_home_cd()`) against the calls that ran
    52-at home (`_home_calls()`): each `## Run` starts there, a call that moves elsewhere leaves it, where
    --
    62:`..` part, no leading `~` or `-`, no `$`, backtick, backslash or `:` drive, and no other
    63-checkout's `.claude/worktrees/`), leaves the session at home: every committed record shows such a
    64:call's move never carrying into the next, as 327's `cd <own>/.sdlc/work/<name> && cat …; ls
    65-spec.md` didn't. The call itself still didn't run at home. The same move in a call that exited 0,
    66-or with no exit, or whose non-zero exit is only an echoed one (`; echo "exit: $?"`, the shell call
    67-itself exiting 0), takes the session away as before:

### Call 122

Command:
    git log --format=%H -n 30 --diff-filter=A -- '.sdlc/work/*/build/round-1.md' | head -5 | while read c; do git show $c --format= -- '.sdlc/work/*/build/round-1.md' | grep -E '^\+\$ ' | head -6; echo ---; done
Exit: 0
Output:
    +$ uv run --group dev pytest -q -m portable tests/test_deploy.py
    +$ git diff --stat -- scripts/
    ---
    +$ uv run --quiet python .sdlc/work/491-machine-module/move_check.py
    +$ uv run --quiet python .sdlc/work/491-machine-module/reach_check.py
    +$ grep -qF 'plugins/factory/scripts/machine_pool.py' plugins/factory/MACHINE.md && ! grep -qF 'plugins/factory/scripts/factory.py' plugins/factory/MACHINE.md && ! cat scripts/sdlc.py scripts/factory_records.py | tr -s '[:space:]' ' ' | gre
    +$ uv run --group dev pytest -q tests/test_function_heat.py
    +$ uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn
    +$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_gate.py tests/test_factory_park.py tests/test_unrun.py tests/test_factory_ui.py tests/test_suite_shape.py tests/test_metrics.py tests/test_factory_sweep.py tests/test_b
    ---
    +$ uv run --group dev ruff check scripts/retro.py tests/test_retro.py tests/test_bugs.py
    +$ uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py tests/test_bugs.py
    +$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 493
    +$ uv run --group dev pytest -q tests/test_retro.py tests/test_bugs.py -k "approv or rework_links or rework or no_bugs_as_nothing or moves_against_the_window_before or by_version or short_of_the_horizon"
    ---
    +$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 490
    +$ uv run --quiet --script scripts/sdlc.py accept 490
    +$ uv run --group dev ruff format --check tests/ && uv run --group dev ruff check tests/ && uv run --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py tests/test_windows.py tests/test_factory_agent.py -k "line_between or
    +$ uv run --group dev pytest -q tests/test_retro.py tests/test_modules.py -k "never_ran or shared_name_is or auto_landed_from_the_change or read_each_mend_cause or stops_by_cause"
    ---

### Call 123

Command:
    uv run --quiet --script scripts/sdlc.py accept 500
Exit: 0
Output:
          "command": "test \"$(wc -l < plugins/factory/scripts/landing.py)\" -lt 4000 && test \"$(wc -l < plugins/factory/scripts/train.py)\" -gt 1500",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Tests changed only in how they reach a moved name",
          "command": "uv run --quiet --group dev python - <<'EOF'\nimport re\nimport subprocess\nimport sys\n\n\ndef git(*args):\n    return subprocess.run([\"git\", *args], capture_output=True, encoding=\"utf-8\", check=True).stdout\n\n\nbase
          "exit": 0,
          "passed": true,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 124

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_git_reads.py::test_every_command_function_opens_the_memo tests/test_modules.py::test_the_train_lives_in_train tests/test_modules.py::test_the_landing_lives_in_landing tests/test_modules.py::test_the_patch_round_lives_in_patch_round tests/test_modules.py::test_the_patch_rounds_neighbours_stay tests/test_modules.py::test_no_name_is_defined_twice_across_the_split tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_round_gate.py::test_every_trigger_path_exists
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed in 39.82s

### Call 125

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_function_heat.py tests/test_factory_depth.py::test_the_landing_code_is_reviewed_in_depth tests/test_round_gate.py
Exit: 0
Output:
    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 91%]
    .....................                                                    [100%]
    237 passed in 38.45s

### Call 126

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names tests/test_train.py::test_the_loops_run_with_no_memo tests/test_land.py::test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack tests/test_land.py::test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory
Exit: 0
Output:
    ............                                                             [100%]
    12 passed in 11.80s

### Call 127

Command:
    ! git grep -n "landing\.py" -- scripts/board.py scripts/factory_records.py scripts/retro.py
Exit: 75
Output:
    500-train-and-patch-modules: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 128

Command:
    ! git grep -n "landing\.py" -- scripts/board.py scripts/factory_records.py scripts/retro.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 129

Command:
    ! git grep -nE "landing and train|landing, land-check, train, resolve" -- docs README.md plugins AGENTS.md .sdlc/REVIEW.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 130

Command:
    wc -l plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/factory.py
Exit: 0
Output:
        3477 plugins/factory/scripts/landing.py
        2344 plugins/factory/scripts/train.py
         579 plugins/factory/scripts/patch_round.py
       13963 plugins/factory/scripts/factory.py
       20363 total

### Call 131

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M tests/in_process.py
     M tests/round_gate.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_depth.py
     M tests/test_git_reads.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_prompts.py
     M tests/test_round_gate.py
     M tests/test_train.py
     M tests/test_windows.py
     M tests/train_driver.py
    ?? .sdlc/work/500-train-and-patch-modules/
    ?? plugins/factory/scripts/patch_round.py
    ?? plugins/factory/scripts/train.py
    fd7f1961 Close 498-bare-number-citations-match

