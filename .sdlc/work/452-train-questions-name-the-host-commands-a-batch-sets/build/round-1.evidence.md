# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dacc81a8-d22d-4b05-bfa2-9f9af4dbb016
Task: build

### Call 1

Command:
    ls .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets && cat .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    A factory landing asks one question for the whole batch, and the train's close steps then run
    `sdlc.py close` for each change with no question of their own (`plugins/factory/scripts/landing.py`,
    `land --close`). Close reads the host commands it runs per change: `commands.land_deploy` and
    `commands.close_cleanup` (under `close_cleanup_runs`) from the base branch as it stood just before
    that change's merge (`scripts/closing.py`, `_config_at(main, start)`), and `archive.command` and
    `git.push` from the main checkout's config at the start of its close. In a train, both already
    hold every earlier change in the batch that has closed.

    The question reads them once. `land-check` names the deploy from the base branch as it is then
    (`base_deploy()`), and autopilot's preview does the same at `--preview`. So when an earlier change
    in a batch sets or edits one of those keys, a later close runs a command no question named, and
    outside the repo for a deploy. A batch whose base had no deploy can even pass itself as
    `by=auto`, and under autopilot the change that sets the key may be one no person read. Nothing
    signals it: `land_signals()` raises sensitive and irreversible signals only from the host's
    `[review]` lists, and `.sdlc/config.toml` is in neither by default, nor among autopilot's default
    guards. 448's security review found this (its D3 and D5), and its landing filed it as this seed.

    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/452-*/intent.md | sed -n 20,200p; echo ======; cat .sdlc/work/452-*/spec.md
Exit: 0
Output:
    hold every earlier change in the batch that has closed.

    The question reads them once. `land-check` names the deploy from the base branch as it is then
    (`base_deploy()`), and autopilot's preview does the same at `--preview`. So when an earlier change
    in a batch sets or edits one of those keys, a later close runs a command no question named, and
    outside the repo for a deploy. A batch whose base had no deploy can even pass itself as
    `by=auto`, and under autopilot the change that sets the key may be one no person read. Nothing
    signals it: `land_signals()` raises sensitive and irreversible signals only from the host's
    `[review]` lists, and `.sdlc/config.toml` is in neither by default, nor among autopilot's default
    guards. 448's security review found this (its D3 and D5), and its landing filed it as this seed.

    The question doesn't name the base's own cleanup either. `land_question()` and `land_shown()`
    name only the deploy, and nothing in `landing.py` or `autopilot.py` reads `close_cleanup`,
    `close_cleanup_runs` or `archive.command`, though close runs each.

    Two nits 448 left go with it. `docs/REFERENCE.md`'s *Needs you* paragraph (around line 978)
    describes each change waiting on the person and leaves out the open deploys `status` lists first
    there, each a line of its own, as the deploy section (around line 165) and the board already say
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/work/452-*/plan.md; ls -R .sdlc/work/452-*/runs; cat .sdlc/work/452-*/runs/* 2>/dev/null | head -50; git status --short; git log --oneline -3
Exit: 0
Output:
       tip> → <value once it lands>`, joined by `; `, in the close keys' order. Check:
       `tests/test_land.py::test_a_change_that_sets_a_close_key_carries_a_signal`. It builds a scratch
       repo where one change sets `land_deploy` and `git.push`, and runs `land-check`. It fails unless
       the signal text is exactly that, its kind is `commands`, and `clear` is false.
    2. **R2. Only the change's own edit counts.** No `commands` signal is raised in any of these cases:
       - The base branch set or changed the key after the change forked and the change didn't touch it.
       - The change edits only other keys of the file, such as `[review] sensitive`.
       - The change sets a key to the value the base's tip already holds.

       In the first case the change still carries its `deploy` signal from `base_deploy()`. Check:
       `tests/test_land.py::test_a_key_only_the_base_changed_is_never_the_changes`, one scratch repo
       per case. It fails if any of them carries a `commands` signal.
    3. **R3. An unreadable config is still a `commands` signal, never an exclusion.** This applies when
       the text of the change's `.sdlc/config.toml` differs from the fork's and the file at the fork,
       at the base's tip or in the change won't parse as TOML. The signal then reads `sets what a
       close runs: .sdlc/config.toml doesn't parse at <the fork | <base> | the change>: what its
    ?? .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets/
    f5daec8c Close 450-board-redesign
    d535537b Board redesign: header, machine strip, attention band and collapsible cards
    fabe36cb Close 449-machine-reading-carries-cpu-load

### Call 4

Command:
    grep -n "SIGNAL_KINDS\|def land_signals\|def land_question\|def land_shown\|def cmd_land_check\|def base_deploy\|def _deploy_for\|def _base_command\|def _land_readiness\|def _changed_with_fork\|def _behind_base\|kinds" plugins/factory/scripts/landing.py | head -80; wc -l plugins/factory/scripts/landing.py
Exit: 0
Output:
    904:def base_deploy(root: Path) -> str | None:
    1101:def land_signals(
    1108:    kinds: list[str] | None = None,
    1125:    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    1133:    kinds = [] if kinds is None else kinds
    1137:        kinds.extend([kind] * len(texts))
    1284:def _deploy_for(command: str, change: str) -> str:
    1289:def land_question(
    1388:def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
    1403:def cmd_land_check(root: Path, idents: list[str]) -> int:
    1426:        kinds: list[str] = []
    1434:            kinds=kinds,
    1439:            kinds = ["unread"]
    1442:            "impact": read_impact(folder), "signals": signals, "signal_kinds": kinds,
    1450:        if "probe" in kinds:
    1451:            entry["probe"] = signals[kinds.index("probe")]
    1453:        if "behind" in kinds:
    1456:        if "deploy" in kinds:
    2067:def _land_readiness(root: Path, folder: Path, by: str) -> dict:
        5208 plugins/factory/scripts/landing.py

### Call 5

Command:
    grep -n "def _base_command\|^SDLC_CONFIG\|def _base(\|def _git(" plugins/factory/scripts/factory.py; grep -n "deploy\|def test_the_landing_question_names_only\|def test_every_signal_has_a_kind" tests/test_land.py tests/test_autopilot.py | head -60
Exit: 0
Output:
    tests/test_land.py:3314:        "- RECOVER: deploy/: as the admin:\n"
    tests/test_land.py:3322:        ("deploy/", "as the admin:\n  1. Open the console."),
    tests/test_land.py:3523:        "    - RECOVER: deploy/: fix forward: redeploy\n"
    tests/test_land.py:3544:        ("deploy/", "fix forward: redeploy"),
    tests/test_land.py:3906:    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    tests/test_land.py:3908:    deployed = _ready(root, "deployed", "one")
    tests/test_land.py:3909:    for tree in (checked, deployed):
    tests/test_land.py:3916:    (deployed / "deploy").mkdir()
    tests/test_land.py:3917:    (deployed / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
    tests/test_land.py:3918:    with (_folder(deployed) / "decision.md").open("a", encoding="utf-8") as f:
    tests/test_land.py:3919:        f.write("- RECOVER: deploy/: fix forward: a release without deploy/run.sh\n")
    tests/test_land.py:3920:    for tree in (checked, deployed):
    tests/test_land.py:3924:    assert [c["change"] for c in batch["batch"]] == [checked.name, deployed.name]
    tests/test_land.py:3935:    readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
    tests/test_land.py:3939:    for tree in (checked, deployed):
    tests/test_land.py:3944:    assert "How to recover:\n- deploy/: fix forward: a release without deploy/run.sh" in bodies
    tests/test_land.py:7078:# ---------------------------------------------------------------- the host's deploy (448)
    tests/test_land.py:7081:def _deploy_main(root: Path, command: str | None) -> None:
    tests/test_land.py:7082:    """Commit `.sdlc/config.toml` on the base branch, naming `land_deploy` when `command` is set."""
    tests/test_land.py:7084:    text = f"[commands]\nland_deploy = '{command}'\n" if command else ""

### Call 6

Command:
    grep -n "def land_batch\|def preview_question\|def preview\b\|def preview(\|base_deploy\|probe" plugins/factory/scripts/autopilot.py | head -40
Exit: 0
Output:
    1270:def land_batch(main: Path, state: dict, names: list[str]) -> dict:
    1274:    a signal from the host's probe, 365 R10, or a fix carried from an earlier landing, 400 R6,
    1315:        elif probed := [s for k, s in pairs if k == "probe"]:
    1317:            held[entry["change"]] = "the host's probe flagged it: " + probed[0]
    1835:def preview_question(goal: dict, bounds: dict, cfg: dict, deploy: str | None = None) -> str:
    1866:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    1890:    deploy = factory.landing.base_deploy(main)

### Call 7

Command:
    grep -n "def test_every_signal_has_a_kind\|def test_the_preview_question_names_the_deploy\|def test_the_skill_quotes_the_preview_question\|def test_land_batch\|probe flagged\|def _stub\|run_step" tests/test_autopilot.py | head -40
Exit: 0
Output:
    356:    monkeypatch.setattr(ap, "run_step", step)
    384:    monkeypatch.setattr(ap, "run_step", step)
    386:    assert got["held"] == {probed: f"the host's probe flagged it: {said}"}, got["held"]
    412:    monkeypatch.setattr(ap, "run_step", step)
    421:def test_land_batch_skips_a_current_pass(tmp_path, monkeypatch) -> None:
    442:    monkeypatch.setattr(ap, "run_step", step)
    772:# takes goes through `ap.run_step`, stood in for by `Steps`: the agents' replies are files it
    832:    """The stand-in for `run_step` and `_sdlc`, and the log of every argv the loop ran."""
    849:        monkeypatch.setattr(ap, "run_step", self)
    2022:    """R2 through the real subprocess path: `run_step` runs `factory.py answer --by autopilot` as a
    2048:    free = ap.run_step(root, argv, root)
    2061:        ok = ap.run_step(root, argv, root)
    2108:    """R2: a step the loop runs as its own child (`run_step`) holds the marker, but the host's
    2125:        gate = ap.run_step(root, ["gate", "008"], root)
    2126:        accept = ap.run_step(root, ["accept", "008"], root)
    2878:def test_the_skill_quotes_the_preview_question() -> None:
    3164:    monkeypatch.setattr(ap, "run_step", step)
    3255:def test_the_preview_question_names_the_deploy(tmp_path, capsys, fake_sdlc, no_env) -> None:
    3272:def test_land_batch_reads_a_deploy_stop(tmp_path, monkeypatch) -> None:
    3288:    monkeypatch.setattr(ap, "run_step", step)

### Call 8

Command:
    grep -n "^def _\|^needs_uv\|_land_readiness" tests/test_land.py | head -60
Exit: 0
Output:
    3881:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    3974:def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    4102:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    4118:def _replies(
    4477:def _move(root: Path, n: int) -> None:
    4484:def _bound(root: Path, moves: int) -> None:
    4491:def _behind_by(root: Path, n: int, start: int = 0) -> None:
    4502:def _behind_entry(root: Path, capsys) -> dict:
    4738:def _pass_behaviour(folder: Path, n: int) -> None:
    4745:def _agents_sections(text: str) -> list[str]:
    4859:def _registered(root: Path) -> Path:
    4869:def _file_idea(root: Path, register: Path, n: int) -> None:
    5049:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    5060:def _builder_edits(tree: Path, captured: dict):
    5353:def _already_made(root: Path, capsys, slug: str, by: str = "person") -> tuple[Path, Path, dict]:
    5503:def _land_step(folder: Path) -> dict | None:
    5508:def _committed_step(tree: Path, folder: Path, rev: str = "HEAD") -> dict | None:
    5698:def _landed_holding(tmp_path: Path, capsys) -> tuple[Path, Path]:
    5938:def _ci(state: str) -> dict:
    6022:def _with_parts(monkeypatch, parts: dict[str, dict]) -> None:

### Call 9

Command:
    grep -n "deploy\|probe\|how to recover shown" plugins/factory/skills/land/SKILL.md | head -30; echo ===; grep -n "deploy" plugins/factory/skills/autopilot/SKILL.md; echo ===; grep -n "deploy\|holds\b\|probe" plugins/factory/README.md | head -30
Exit: 0
Output:
    195:  command. A deploy that is owed (its last line `SDLC-OWED: <command>`) or failed stops the train
    197:  deployed <NNN>`, then `/sdlc-factory:land` again. Autopilot ends its run there. A
    222:  `train --begin` refuses any other `--by` over it, and autopilot holds the change for you. A
    240:  that didn't read), your `[land] probe` refusing it or not reading, undone notes, nits to file, a
    285:  model: keep the change only if the score holds or rises.
    340:  slots*, below); only where that can't be relied on does the session hold its slot whole. The weights are the plugin's; no key sets one. A gate on its fixed weight holds
    343:  holds a gate back from the rest of it. Agents together never hold more than the pool less a gate's weight plus one, so a
    345:  it) holds, always finds room. A full pool never fails a step: it waits its turn, printing
    350:  once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
    375:  holds declare). Otherwise it waits on the same `SLOT_WAIT` clock, printing `NNN-slug: waiting
    379:  it, holds a slot for it), and the
    397:  (a host's hook, an MCP server) runs as it would, holding nothing, as the session itself holds
    402:  `allow` rules leave holds per command, and nothing is newly allowed or refused in what that
    403:  capture shows. A newer `claude` holds per command on the same reading, and the session audit
    409:  `note`, `start`'s `warnings` and `status`, under `■ Machine`, each say so in one line. The holds
    422:  `factory_records.py`; where they don't, the reading has changed and per-command holds need a
    439:  takes its two slots around its screenshots alone. The session holds its slot whole, as before,
    443:  the project's, from a linked worktree the main checkout's, or a managed one) holds a Bash
    448:  again; deleting the file does too. With no pool, neither way holds anything.
    463:  pressure holds the head of the line as it holds any step; a step behind the head that finds a slot

### Call 10

Command:
    grep -n "a carried fix\|host's probe flags\|holds what\|never lands\|autopilot holds\|it holds" plugins/factory/README.md | head -20; echo ===; grep -n "close_cleanup_runs\|Needs you" docs/REFERENCE.md | head -20
Exit: 0
Output:
    1355:runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`; a session's own
    ===
    38:close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    129:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
    139:With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
    172:under Needs you until then. The factory's landing train stops after a close whose deploy is owed
    864:names, its condition and any pointer, a section of its own, never under *Needs you*
    950:wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout. A
    963:`■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
    978:`status` ends with `■ Needs you`, which on the board leads the attention band at the top of the
    1023:`/sdlc-factory:build NNN`, by the rule `■ Stalled` reads, above), and **Needs you** for one with a
    1026:`/sdlc:status`'s `■ Needs you` gives, above): a run that stopped or a blocking decision at `build`,
    1030:Needs you rather than Ready until the person ticks it, a landing that stopped, before its commit
    1033:Needs you and Stalled lead the page at every width, as its attention band, above a
    1047:decision, so a change they shipped, dropped or put back to `build` leaves Needs you for the column
    1060:(`rebase`, `gate` or `review`), and moves to Needs you only while ship's question is open
    1112:landing, not `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you
    1124:whose step is in flight while no loop holds the lock is under Needs you, in `/sdlc:status` too,
    1150:(its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    2362:  when first seen, and the board and `status` show `read finding D<n>` under Needs you. Only the

### Call 11

Command:
    sed -n 125,180p docs/REFERENCE.md; echo =====; sed -n 975,995p docs/REFERENCE.md; echo ====; sed -n 1205,1235p plugins/factory/README.md
Exit: 0
Output:
    `scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so no run lands, unseen, the code its
    later steps would run; a change touching a path in `guards` (unset, the policy and review docs,
    `[review] irreversible` and `[review] sensitive`); one any agent's reply says can only
    be built by breaking a contract (`- CONTRACT:`) or would be far simpler with one relaxed
    (`- RELAX:`), which the spec-writer, builder and approver are asked for only under autopilot; an
    approver's ESCALATE that asks to reconsider the approach or gives a `gate` reason; an open default
    a reviewer or the approver raised that no later builder round says it built (`- BUILT: D<n>`,
    outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
    read, which only you weigh; an open finding (`- FINDING:`), which no person has seen, held as `a
    finding no person has seen: D<n>`; a blocking line autopilot itself answered `add a requirement:`,
    held as `a requirement only the person adds: D<n>`, and a run that names `amend`; and a blocking
    call with no recommendation, or one recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    is still handed back at `stage: test`, as the supervisor's own run leaves one, so
    `/sdlc-factory:land` takes it for your landing, its hold a signal there, so the landing always asks;
    a move the hold couldn't make is retried as the run ends.

    **The budgets** are the script's, never a model's: review debt sums its calls' weights
    (`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights

### Call 12

Command:
    awk 'NR>=978 && NR<=1010' docs/REFERENCE.md | awk 'BEGIN{p=1} /^$/{exit} {print}'; echo ====; grep -n "^CONFIG_KEYS" -A30 scripts/sdlc.py | head -50; grep -n "CONFIG_KEYS" tests/test_modules.py | head
Exit: 0
Output:
    261-        # The command that removes it; {id}. Handed to the human, or, with close_cleanup_runs,
    262-        # run by close itself as its last step, behind its question. Never run by a skill.
    263-        "close_cleanup": None,
    264-        "close_cleanup_runs": False,
    265-        # A landed change's deploy; {id}. Run by close from the main checkout after the push and
    266-        # before the cleanup, behind its question; its last line `SDLC-OWED: <command>` is a
    267-        # person's step owed (448).
    268-        "land_deploy": None,
    269-    },
    270-    # The process's own docs live in .sdlc/ beside its config, leaving docs/ to the host.
    271-    "docs": {
    272-        "process": ".sdlc/SDLC.md",  # the tier table, the stages, the gates
    273-        "review": ".sdlc/REVIEW.md",  # the review passes /sdlc:ship works through
    274-        # The host's invariants, which /sdlc:spec designs inside. AGENTS.md when there is no
    275-        # CLAUDE.md and the host hasn't named one (`load_config`).
    276-        "policy": "CLAUDE.md",
    277-        "read_before_design": [],  # further docs /sdlc:spec reads first
    278-        # What gives a session its context, which /sdlc:ship checks every diff against. A
    279-        # CLAUDE.md or AGENTS.md above a changed path joins these on its own (`context`).
    280-        "context": ["CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md"],

### Call 13

Command:
    sed -n 1,60p tests/test_modules.py; grep -n "^def test_.*pinned\|^def test_.*copy\|^def test_" tests/test_modules.py | head -30; grep -n "\"archive\"\|\"git\": {" -A6 scripts/sdlc.py | sed -n 1,30p
Exit: 0
Output:
    377-        # Whether a session's commits and pull requests name the agent. Unset, setup asks and
    378-        # writes nothing; `false` has setup write `ATTRIBUTION_OFF` into the shared settings;
    379-        # `true` keeps the harness's own lines, and nothing is written.
    380-        "attribution": None,
    381-        # The steps that push the base branch to `release.remote`, each behind the question it
    --
    615:    if cfg["archive"]["target"] not in ARCHIVE_TARGETS:
    616-        warnings.append(f"archive.target must be one of {'|'.join(ARCHIVE_TARGETS)}")
    617-    if cfg["commands"]["close_cleanup_runs"] and not cfg["commands"]["close_cleanup"]:
    618-        warnings.append("commands.close_cleanup_runs is on with no close_cleanup: nothing runs")
    619-    if bool(cfg["cases"]["scope"]) != bool(cfg["cases"]["run"]):
    620-        warnings.append(CASES_HALF)
    621-    docs = data.get("docs")
    --
    708:        cfg["git"]["push"] = list(PUSH_POINTS) if cfg["archive"]["target"] == "github" else []
    709-    cfg["release"]["units"] = _resolve_units(cfg)
    710-    return cfg
    711-
    712-
    713-def _resolve_trunk(root: Path, given: str | None) -> tuple[str | None, str]:

### Call 14

Command:
    grep -n "spec_from_file_location\|^def _load\|^factory = \|^sdlc = \|_load(" tests/test_modules.py | head; sed -n 870,920p tests/test_modules.py
Exit: 0
Output:
                isinstance(c, ast.Constant) and isinstance(c.value, str) and "sdlc" in c.value
                for arg in node.args
                for c in ast.walk(arg)
            )
        ]
        assert not loads, f"{path.name} loads sdlc.py at {loads}"


    # 293 R9: the factory's scripts, and the functions in them that start a child of their own kind:
    # a fixed tool, the plugin's own `sdlc.py`, or a loop's own `factory.py` child, which carries a
    # marker on purpose. Every other child is git's, or is given `child_env()`.
    FACTORY_SCRIPTS = [
        FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,
    ]  # fmt: skip
    # `_kill_group` runs `taskkill` on Windows, a fixed tool, to end the landing probe's tree (365).
    OWN_ENV = {
        "memory_pressure", "_stop", "_sdlc", "run_step", "_run_one", "_run_group", "_kill_group",
    }  # fmt: skip
    # The host's commands and `claude`, each of which must take `child_env()`: the check, the build
    # and `claude` with a step's share of `[machine] slots` (one argument), the setup and the UI

### Call 15

Command:
    grep -n "^def \|^@\|^[A-Z_]* = \|pytestmark" tests/test_deploy.py | head -60; grep -n "its record holds no pending deploy" scripts/*.py
Exit: 0
Output:
    77:def _record(root: Path) -> dict:
    82:def _script(tmp_path: Path, body: str) -> str:
    96:def _log(tmp_path: Path) -> list[str]:
    101:def test_unset_runs_nothing_and_reports_no_deploy(tmp_path, capsys, monkeypatch) -> None:
    112:def test_runs_once_from_main_after_the_push_and_before_the_cleanup(
    140:def test_a_change_cannot_turn_on_its_own_deploy(tmp_path, capsys, monkeypatch) -> None:
    152:@pytest.mark.portable
    153:@pytest.mark.parametrize(
    169:def test_the_owed_line_is_read_in_every_shape(code, stdout, stderr, want) -> None:
    175:def test_an_owed_deploy_lands_and_keeps_its_command(tmp_path, capsys, monkeypatch) -> None:
    189:def test_a_failed_deploy_never_runs_twice(tmp_path, capsys, monkeypatch) -> None:
    206:def test_a_hung_deploy_times_out_and_the_close_stands(tmp_path, capsys, monkeypatch) -> None:
    216:def test_a_refused_push_never_runs_the_deploy(tmp_path, capsys, monkeypatch) -> None:
    237:def _owe(root: Path, change: str, entry: dict) -> None:
    242:def test_a_dropped_change_runs_no_deploy_and_is_never_refused(
    260:@pytest.mark.parametrize(
    271:def test_close_refuses_while_another_deploy_is_open(
    288:def test_the_merge_checks_again_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    305:def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
    scripts/closing.py:1581:        report["deploy"] = {**plan, "ran": False, "why": "its record holds no pending deploy"}

### Call 16

Command:
    sed -n 1560,1600p scripts/closing.py; grep -n "def _write_deploy_record" -A20 scripts/sdlc.py | head -30
Exit: 0
Output:
    4754-    """Set `change`'s entry, or remove it with `entry` None; why not, or None. The caller holds
    4755-    `_main_lock()`, so no two writes interleave. The file goes once it holds nothing."""
    4756-    where = git_common_dir(home)
    4757-    if where is None:
    4758-        return "no git common dir to keep it in"
    4759-    data = deploy_record(home)
    4760-    if entry is None:
    4761-        data.pop(change, None)
    4762-    else:
    4763-        data[change] = entry
    4764-    path = where / DEPLOY_RECORD
    4765-    try:
    4766-        if not data:
    4767-            path.unlink(missing_ok=True)
    4768-            return None
    4769-        tmp = path.with_name(f"{DEPLOY_RECORD}.{os.getpid()}.tmp")
    4770-        tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
    4771-        os.replace(tmp, path)
    4772-    except OSError as e:
    4773-        return str(e)

### Call 17

Command:
    grep -n "def load_config" -A30 scripts/sdlc.py | grep -n "TOMLDecode\|config_path\|def \|root" | head; grep -n "def _on_main\|def fake_sdlc\|def no_env\|^ENABLED" -A12 tests/test_autopilot.py | head -60
Exit: 0
Output:
    546-
    547-
    548-def _tree_state(root: Path) -> dict:
    549-    found = {}
    550-    for base in (root, _common(root)):
    551-        for p in sorted(base.rglob("*")):
    --
    563:ENABLED = "[autopilot]\nenabled = true\ndebt = 12\n"
    564-
    565-
    566-def test_candidates_are_the_ready_group_within_bounds() -> None:
    567-    """R10: the ready group's seeds in rank order, within the seeds or themes asked for: never the
    568-    decide group, a nit line with no seed, nor a seed the run already took."""
    569-    every = ap.bounds_of(None, None, 5, 1, None)
    570-    assert [i["id"] for i in ap.candidates(ITEMS, every)] == ["2026-11-21-1", "2026-11-21-2"]
    571-    themed = ap.bounds_of(None, ["drafts"], 5, 1, None)
    572-    assert [i["id"] for i in ap.candidates(ITEMS, themed)] == ["2026-11-21-1"]
    573-    named = ap.bounds_of(["2026-11-21-2", "2026-11-21-3"], None, 5, 1, None)
    574-    assert [i["id"] for i in ap.candidates(ITEMS, named)] == ["2026-11-21-2"], "never decide"
    575-    state = {"seeds": {"2026-11-21-1": {"change": "009-x"}}}

### Call 18

Command:
    wc -l tests/test_land.py && tail -5 tests/test_land.py && sed -n 1,29p tests/test_land.py
Exit: 0
Output:
    from __future__ import annotations

    import ast
    import contextlib
    import importlib.util
    import io
    import json
    import os
    import re
    import shutil
    import subprocess
    import sys
    from pathlib import Path

    import in_process
    import intents
    import pytest
    from factory_helpers import _recorded, git_calls, said_calls
    from in_process import REAL_PROCESS_TESTS, InProcessRefused
    from train_driver import drive_train

### Call 19

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- what a close runs (452)


    SETS_CLOSE = "[commands]\nland_deploy = '! make deploy {id}'\n\n[git]\npush = [\"close\"]\n"
    SETS_SAID = (
        'sets what a close runs: commands.land_deploy: unset → "! make deploy {id}"; '
        'git.push: unset → ["close"]'
    )
    SETS_CLAUSE = "what its changes set for a close to run taking effect as shown"


    def _sets(tree: Path, text: str) -> None:
        """The change's own `.sdlc/config.toml`, uncommitted as at `stage: test`, and its last review
        round's snapshot taken again, so the edit is no `unreviewed` signal."""
        (tree / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
        _resnap(tree)


    @needs_uv
    def test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path, capsys) -> None:
        """452 R1, R6: a change whose own config sets `land_deploy` and `git.push` carries one
        `commands` signal naming each key with its base and landed values, in the close keys' order;
        its entry carries `commands`, `shown` lists them under it, the question adds its clause, and
        the batch is never clear. The change that sets nothing carries no key."""
        root = _repo(tmp_path)
        plain = _ready(root, "plain", "plain's")
        tree = _ready(root, "sets", "sets'")
        _sets(tree, SETS_CLOSE)
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        by = {c["change"]: c for c in out["batch"]}
        entry = by[tree.name]
        assert entry["signals"] == [SETS_SAID] and entry["signal_kinds"] == ["commands"], entry
        assert out["clear"] is False
        assert entry["commands"] == [
            {"key": "commands.land_deploy", "base": "unset", "lands": '"! make deploy {id}"'},
            {"key": "git.push", "base": "unset", "lands": '["close"]'},
        ]
        assert "commands" not in by[plain.name] and by[plain.name]["signals"] == []
        assert (
            f"{tree.name} — "
            in out["shown"]
        )
        assert (
            "  What a close runs, as it sets it:\n"
            '  - commands.land_deploy: unset → "! make deploy {id}"\n'
            '  - git.push: unset → ["close"]'
        ) in out["shown"], out["shown"]
        assert out["shown"].count("What a close runs") == 1
        assert SETS_CLAUSE in out["question"], out["question"]


    @needs_uv
    @pytest.mark.parametrize("case", ["base moved", "other keys", "base holds it"])
    def test_a_key_only_the_base_changed_is_never_the_changes(tmp_path, capsys, case) -> None:
        """452 R2: no `commands` signal for a key the base set after the change forked (the change
        still carries its `deploy` signal), for a change editing only other keys, or for a change
        setting a key to the value the base's tip already holds."""
        root = _repo(tmp_path)
        if case == "base moved":
            _config(root, "[commands]\nland_deploy = 'make old {id}'\n")
            tree = _ready(root, "plain", "plain's")
            _deploy_main(root, "make new {id}")
        elif case == "other keys":
            _config(root, "[git]\npush = []\n")
            tree = _ready(root, "plain", "plain's")
            _sets(tree, '[git]\npush = []\n\n[review]\nsensitive = ["x/"]\n')
        else:
            tree = _ready(root, "plain", "plain's")
            _deploy_main(root, "make deploy {id}")
            _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = out["batch"]
        assert "commands" not in entry["signal_kinds"] and "commands" not in entry, entry
        assert SETS_CLAUSE not in out["question"]
        if case != "other keys":
            assert "deploy" in entry["signal_kinds"], entry


    @needs_uv
    def test_an_unparsable_config_is_a_commands_signal(tmp_path, capsys) -> None:
        """452 R3: a change whose config won't parse is a `commands` signal saying where, never an
        exclusion; so is one whose base's tip won't parse, once the change edits its own."""
        root = _repo(tmp_path)
        tree = _ready(root, "broken", "broken's")
        _sets(tree, "[commands\nland_deploy = 'x'\n")
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert out["excluded"] == [], out["excluded"]
        [entry] = out["batch"]
        said = (
            "sets what a close runs: .sdlc/config.toml doesn't parse at the change: what its closes "
            "run can't be read"
        )
        assert entry["signal_kinds"][entry["signals"].index(said)] == "commands", entry
        assert "commands" not in entry, "nothing to list"
        _config(root, "[commands\n")
        _sets(tree, "[commands]\nland_deploy = 'x'\n")
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = out["batch"]
        assert out["excluded"] == [] and entry["signals"] == [said.replace("the change", "main")]


    @needs_uv
    def test_land_by_auto_refuses_a_change_that_sets_a_close_key(tmp_path) -> None:
        """452 R7: `land --by auto`'s recheck refuses a change that sets `land_deploy`, naming the
        signal, since the gate is the person's."""
        root = _repo(tmp_path)
        tree = _ready(root, "sets", "sets'")
        _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
        got = factory.landing._land_readiness(tree, _folder(tree), "auto")
        said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
        assert got["refusal"] == f"the gate is the person's: {said}", got["refusal"]
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 20

Command:
    echo "SDLC_CPUS=$SDLC_CPUS" && uv run --group dev pytest -q tests/test_land.py -k "close_key or base_changed or unparsable" -n 4 2>&1 | tail -15
Exit: 0
Output:
    SDLC_CPUS=1
            [entry] = out["batch"]
            said = (
                "sets what a close runs: .sdlc/config.toml doesn't parse at the change: what its closes "
                "run can't be read"
            )
    >       assert entry["signal_kinds"][entry["signals"].index(said)] == "commands", entry
                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       ValueError: "sets what a close runs: .sdlc/config.toml doesn't parse at the change: what its closes run can't be read" is not in list

    tests/test_land.py:7208: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_change_that_sets_a_close_key_carries_a_signal
    FAILED tests/test_land.py::test_land_by_auto_refuses_a_change_that_sets_a_close_key
    FAILED tests/test_land.py::test_an_unparsable_config_is_a_commands_signal - V...
    3 failed, 3 passed in 7.83s

### Call 21

Command:
    sed -n 1,60p plugins/factory/scripts/landing.py | grep -n "^import\|^from"; grep -n "tomllib\|json\." plugins/factory/scripts/landing.py | head -5
Exit: 0
Output:
    46:from __future__ import annotations
    48:import hashlib
    49:import json
    50:import os
    51:import re
    52:import shlex
    53:import shutil
    54:import subprocess
    55:import sys
    56:import tempfile
    57:import time
    58:from collections.abc import Iterator
    59:from contextlib import ExitStack, contextmanager, suppress
    60:from pathlib import Path
    241:        record = json.loads((folder / "scope.json").read_text(encoding="utf-8"))
    996:    return json.dumps(line.strip()[:200], ensure_ascii=False)
    1860:        f.write(json.dumps(row) + "\n")
    3007:            f.write(json.dumps(row) + "\n")
    3020:            began = json.loads(path.read_text(encoding="utf-8")).get("began")

### Call 22

Command:
    uv run --group dev pytest -q tests/test_land.py -k "close_key or base_changed or unparsable" 2>&1 | tail -30
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 281 deselected in 5.62s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k every_signal_has_a_kind 2>&1 | tail -5
Exit: 0
Output:
    tests/test_autopilot.py:310: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - AssertionError...
    1 failed, 125 deselected in 0.47s

### Call 24

Command:
    grep -n "^def test_the_factory_never_loads_sdlc_py" -B5 tests/test_modules.py | head -3
Exit: 0
Output:
    878-@pytest.mark.parametrize(
    879-    "path",
    880-    [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],

### Call 25

Command:
    uv run --group dev pytest -q tests/test_modules.py -k close_keys 2>&1 | tail -4
Exit: 0
Output:
    tests/test_modules.py:886: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_close_keys_are_config_keys - AssertionErro...
    1 failed, 155 deselected in 0.25s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_modules.py -k close_keys tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_land.py::test_land_by_auto_refuses_a_change_that_sets_a_close_key tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it 2>&1 | tail -4
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 159 deselected in 0.46s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_close_keys_are_config_keys tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_land.py::test_land_by_auto_refuses_a_change_that_sets_a_close_key tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it 2>&1 | tail -4
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 2.87s

### Call 28

Command:
    cat >> tests/test_land.py <<'EOF'


    @needs_uv
    def test_the_bases_cleanup_is_named_only_when_close_runs_it(tmp_path, capsys) -> None:
        """452 R8: the base's `close_cleanup` is named in the entries (`{id}` filled), `shown` and the
        question only while its `close_cleanup_runs` is true, and is never a signal; unset, or off,
        all three read as with no cleanup. `land-check` runs neither the deploy nor the cleanup."""
        root = _repo(tmp_path)
        _ready(root, "one", "one's")
        deploy = f"touch '{tmp_path}/deployed'"
        cleanup = f"touch '{tmp_path}/cleaned' {{id}}"
        head = f'[commands]\nland_deploy = "{deploy}"\n'

        def check(text: str) -> dict:
            _config(root, text)
            return _run(capsys, factory.landing.cmd_land_check, root, [])[1]

        plain = check(head)
        for text in (
            head + "close_cleanup_runs = true\n",
            head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = false\n',
            head + f'close_cleanup = "! {cleanup}"\n',
        ):
            out = check(text)
            assert (out["question"], out["shown"], out["batch"]) == (
                plain["question"],
                plain["shown"],
                plain["batch"],
            ), text
        out = check(head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = true\n')
        [entry] = out["batch"]
        number = entry["change"].split("-")[0]
        assert entry["cleanup"] == f"touch '{tmp_path}/cleaned' {number}"
        assert (entry["signals"], entry["signal_kinds"]) == (
            plain["batch"][0]["signals"],
            plain["batch"][0]["signal_kinds"],
        ), "never a signal"
        assert (
            f"  Deploy after its close: {deploy}\n"
            f"  Cleanup after its close: touch '{tmp_path}/cleaned' {number}"
        ) in out["shown"], out["shown"]
        clause = (
            f", each change's cleanup ({cleanup}) run from the main checkout as its close's last step"
        )
        assert "stopping at the first owed or failed" + clause in out["question"], out["question"]
        assert out["question"].replace(clause, "") == plain["question"]
        assert not (tmp_path / "deployed").exists() and not (tmp_path / "cleaned").exists()
    EOF
    cat >> tests/test_autopilot.py <<'EOF'


    def test_the_preview_question_names_the_cleanup(tmp_path, capsys, fake_sdlc, no_env) -> None:
        """452 R9: with the base branch's `close_cleanup_runs` true, the question names the cleanup
        right after `by=autopilot`, or after the deploy's clause when there is one; unset or off, it is
        as it was."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)

        def asked(config: str | None) -> str:
            if config is not None:
                _on_main(root, config, "config.toml")
            argv = ("preview", None, ["drafts"], 20.0, 6.0, 1)
            return _run(capsys, ap.cmd_autopilot, root, *argv)[1]["question"]

        unset = asked(None)
        cleanup = "[commands]\nclose_cleanup = '! sh cleanup.sh {id}'\n"
        assert asked(cleanup) == unset
        assert asked(cleanup + "close_cleanup_runs = false\n") == unset
        clause = (
            ", each landed change's cleanup (sh cleanup.sh {id}) run from the main checkout as its "
            "close's last step"
        )
        on = asked(cleanup + "close_cleanup_runs = true\n")
        assert "by=autopilot" + clause in on, on
        assert on.replace(clause, "") == unset
        both = asked(cleanup + "close_cleanup_runs = true\nland_deploy = 'make deploy {id}'\n")
        assert "the run ending at the first owed or failed" + clause in both, both
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_the_bases_cleanup_is_named_only_when_close_runs_it tests/test_autopilot.py::test_the_preview_question_names_the_cleanup 2>&1 | tail -8
Exit: 0
Output:
    E       AssertionError: Run autopilot toward theme:drafts "the drafts theme" (register) until $20.0 or 6.0 hours are spent, review debt reaches 12 or change risk 30, or you turn it off: it plans seeds from the register toward that goal with
    E       assert ('by=autopilot' + ", each landed change's cleanup (sh cleanup.sh {id}) run from the main checkout as its close's last step") in 'Run autopilot toward theme:drafts "the drafts theme" (register) until $20.0 or 6.0 hours are spe

    tests/test_autopilot.py:3387: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_bases_cleanup_is_named_only_when_close_runs_it
    FAILED tests/test_autopilot.py::test_the_preview_question_names_the_cleanup
    2 failed in 3.84s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_bases_cleanup_is_named_only_when_close_runs_it tests/test_autopilot.py::test_the_preview_question_names_the_cleanup tests/test_autopilot.py::test_the_preview_question_names_the_deploy tests/test_autopilot.py::test_the_skill_quotes_the_preview_question tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it 2>&1 | tail -15
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 5.11s

### Call 30

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    def test_land_batch_holds_a_change_that_sets_a_close_key(tmp_path, monkeypatch) -> None:
        """452 R10: a change whose `land-check` signals include `commands` is held for the person,
        never begun or landed, the hold naming the signal; the rest lands."""
        sets, plain = "008-sets", "009-plain"
        state = {"changes": {n: {"worktree": str(tmp_path)} for n in (sets, plain)}}
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
        batch = [
            {"change": sets, "signal_kinds": ["commands"], "signals": [said],
             "commands": [{"key": "commands.land_deploy", "base": "unset",
                           "lands": '"make deploy {id}"'}]},
            {"change": plain, "signal_kinds": [], "signals": []},
        ]  # fmt: skip
        outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
        calls: list[list[str]] = []

        def step(main, argv, cwd):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, [sets, plain])
        why = f"it sets what a close runs: only the person's yes lands it: {said}"
        assert got["held"] == {sets: why}, got["held"]
        begun = next(c for c in calls if c[:2] == ["train", "--begin"])
        assert "008" not in begun and "009" in begun, begun
        assert got["landed"] == [plain]
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py::test_land_batch_holds_a_change_that_sets_a_close_key 2>&1 | tail -4
Exit: 0
Output:
    tests/test_autopilot.py:3416: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_land_batch_holds_a_change_that_sets_a_close_key
    1 failed in 0.40s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_land_batch_holds_a_change_that_sets_a_close_key tests/test_autopilot.py::test_autopilot_holds_a_change_the_probe_flags 2>&1 | tail -4
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.12s

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_deploy.py")
    t = p.read_text(encoding="utf-8")
    old = "def _owe(root: Path, change: str, entry: dict) -> None:\n"
    assert old in t
    t = t.replace(old, "def _owe(root: Path, change: str, entry: dict | None) -> None:\n")
    anchor = "\n\ndef test_a_dropped_change_runs_no_deploy_and_is_never_refused("
    new = '''

    @pytest.mark.parametrize("entry", [None, {"state": "failed", "exit": 4, "line": "x", "at": "t"}])
    def test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing(
        tmp_path, capsys, monkeypatch, entry
    ) -> None:
        """452 R14 (nit 2026-12-18-23): a close that stopped before its deploy left it `pending`; with
        that entry since removed or marked failed, the rerun reports `ran: false` with why, and runs
        nothing."""
        root = _repo(tmp_path, _script(tmp_path, ""))
        tree, branch = _shipped(root)
        code, out = _close(tree, capsys, monkeypatch)
        assert code == 3 and _record(root)[branch]["state"] == "pending", out
        _owe(root, branch, entry)
        code, out = _close(root, capsys, monkeypatch)
        assert code == 0, out
        assert out["deploy"] == {
            "command": f'sh "{tmp_path}/deploy.sh" 001',
            "ran": False,
            "why": "its record holds no pending deploy",
        }
        assert "deploy" not in out["done"] and _log(tmp_path) == []
    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_deploy.py -k rerun_with_no_pending 2>&1 | tail -4
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 33, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'

    24 deselected in 0.07s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k rerun_with_no_pending 2>&1 | tail -4
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 24 deselected in 1.94s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k rerun_with_no_pending 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_deploy.py::test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing[None]
    FAILED tests/test_deploy.py::test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing[entry1]
    2 failed, 24 deselected in 1.92s

### Call 35

Command:
    git diff --quiet -- scripts/closing.py && git status --short
Exit: 0
Output:
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/landing.py
     M tests/test_autopilot.py
     M tests/test_deploy.py
     M tests/test_land.py
     M tests/test_modules.py
    ?? .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets/

### Call 36

Command:
    grep -n "deploy" scripts/sdlc.py | grep -i "needs\|status\|total\|section" | head -15
Exit: 0
Output:
    4778:    """One open deploy as close's refusal and `status` say it: the change, its state, what the
    4797:    """Every open deploy as `status` and the board show it (448 R11): `change`, its entry's
    13965:    print(f"\n■ Needs you: {len(recs) + len(closing) + len(deploys)}")

### Call 37

Command:
    sed -n 13955,13985p scripts/sdlc.py; grep -n "land_deploy" docs/REFERENCE.md | head -5; grep -n "^## Configuration\|^### .*onfiguration" docs/REFERENCE.md
Exit: 0
Output:
        indent = " " * 30
        for rec in recs + closing:
            lines = _change_lines(rec, a) if rec in recs else [_close_line(rec, a)]
            for line in lines:
                print(line)
            needs = ", ".join(rec.get("needs") or []) or f"stage {rec.get('stage') or '?'}"
            step = decide_step(rec)
            print(f"{indent}needs you: {needs}" + (f"  {step}" if step else ""))
        if tildes and tildes[-1] == "needs-you":
            print(STATUS_TILDE)


    def _alive(a: dict, ready: list[dict]) -> list[str]:
        """Every change still open by name: `analyze()`'s open ones and those in `ready` but dropped."""
        return [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
            r["branch"] for r in ready if r["kind"] != "dropped"
    39:land_deploy = "make deploy {id}"            # unset by default: close runs it from the main checkout after a change lands
    129:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
    147:`commands.land_deploy` names a landed change's deploy, `{id}` its number. Unset by default, and
    22:## Configuration: `.sdlc/config.toml`

### Call 38

Command:
    sed -n '/^## docs-name/,/^## needs-you/p' .sdlc/work/452-*/checks.md | awk '/^```sh/{p=1;next} /^```/{p=0} p' > /tmp/452-check1.sh && sed -n '/^## needs-you/,$p' .sdlc/work/452-*/checks.md | awk '/^```sh/{p=1;next} /^```/{p=0} p' > /tmp/452-check2.sh && sh /tmp/452-check1.sh && echo one-ok && sh /tmp/452-check2.sh && echo two-ok
Exit: 0
Output:
    one-ok
    two-ok

### Call 39

Command:
    git show HEAD:docs/REFERENCE.md > /tmp/452-ref-before.md && sed 's#docs/REFERENCE.md#/tmp/452-ref-before.md#' /tmp/452-check2.sh > /tmp/452-check2-before.sh && ! sh /tmp/452-check2-before.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 40

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_land.py tests/test_autopilot.py tests/test_deploy.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_land.py tests/test_autopilot.py tests/test_deploy.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    6 files already formatted

### Call 41

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 452 > /tmp/452-check.out 2>&1; echo "exit $?"; tail -40 /tmp/452-check.out
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/452-train-questions-name-the-host-commands-a-batch-sets/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 42

Command:
    grep -E "passed|failed|error" /tmp/452-check.out | grep -v "Validation passed" | tail -5
Exit: 0
Output:
    All checks passed!
    6996 passed, 69 skipped in 529.47s (0:08:49)

### Call 43

Command:
    uv run --group dev pytest -q tests/test_land.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what"
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 279 deselected in 9.31s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview or probe_flags"
Exit: 75
Output:
    452-train-questions-name-the-host-commands-a-batch-sets: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 45

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview or probe_flags"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 122 deselected in 1.00s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_close_keys_are_config_keys tests/test_deploy.py
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed in 11.80s

### Call 47

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_land.py tests/test_autopilot.py tests/test_deploy.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_land.py tests/test_autopilot.py tests/test_deploy.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    6 files already formatted

### Call 48

Command:
    sh /tmp/452-check1.sh && sh /tmp/452-check2.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 49

Command:
    git diff --quiet -- scripts/closing.py scripts/sdlc.py
Exit: 0
Output:
    (Bash completed with no output)

