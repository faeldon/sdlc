# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: daf305d8-1446-4946-9756-ec30efee5d9e
Task: build

### Call 1

Command:
    ls .sdlc/work/507-docs-point-at-the-code/ && cat .sdlc/work/507-docs-point-at-the-code/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Splitting `AGENTS.md` into a second map, such as `plugins/factory/AGENTS.md`.** `.claude/CLAUDE.md` imports only the root file, and `sdlc.py context` would list the new file as one more context doc on every factory diff. That adds a doc
    - **Cutting only the factory paragraph, with no cap.** It would be back in six months: 27 of 117 changes edited the map. A cap per paragraph without a cap on the section would let the factory regrow as six 30-line paragraphs, so R1 has both
    - **Pointing REFERENCE.md at constants instead of listing their members.** A host reading the reference can't readily read `metrics.py`. Keeping the list and pinning it costs one test and keeps the doc readable.
    - **Generating the lists into the docs from the code.** That needs a build step for prose people read on GitHub and in an installed copy. A pin fails the gate just as surely, and needs nothing new.
    - **The subtraction: deleting the tests that pin `AGENTS.md`'s phrases**, which make text hard to move. Without them, nothing stops a rule being dropped without a word. Moving them to where the detail lives keeps the guarantee and frees the
    - **Moving the cut detail into `factory.py`'s docstring.** It is already long and covers what the script writes. The README's *Mechanism* already says most of the same, and each module's docstring is already its own rules.
    - **A general check that every count word in the docs matches a constant.** Prose counts ("three files", "five steps") mostly count things the code holds no list for, so the check would be noise. Its pins go only where a list exists (R7 to

    ## Verification

    - `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict` all pass. Expect the new tests in `tests/test_feature_map.py`, `tests/test_modules.py`, `tests/test_metrics.py` and `tests/test_factory_docs.py` t
    - `uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_metrics.py tests/test_factory_docs.py tests/test_skills.py tests/test_factory_seed.py tests/test_host_cases.py`: every test that pins a doc passes.
    - `uv run --quiet --script scripts/sdlc.py accept NNN`: each `checks.md` section (R3, R5, R6, R11, R12) exits 0. To see R3 do its job, take one backticked name out of the moved text and rerun; the section should exit 1 naming it.
    - `awk` over `AGENTS.md`, or R1's failure message, shows the section's line count, down from about 500 to 400 or fewer.
    - For the person: read the new map once in a fresh session (`claude --plugin-dir .claude/worktrees/NNN-slug`) and say whether it still reads as a map of the boundaries. Read the README's new section once as a host would. No unattended check

    ?? .sdlc/work/507-docs-point-at-the-code/
    0da8076f File 2026-12-21-2
    d82a6119 Retire 2026-10-24-6
    7236b28b Retire 2026-11-21-33

### Call 2

Command:
    ls .sdlc/work/507-docs-point-at-the-code/runs && wc -l AGENTS.md plugins/factory/README.md docs/REFERENCE.md && grep -n '^## \|^\*\*' AGENTS.md | head -60 && awk '/^## Architecture/{a=1} /^## Invariants/{a=0} a' AGENTS.md | wc -l && echo $SDLC_CPUS
Exit: 0
Output:
    108:**Numbering: `ids_mode()`.** It follows the tracker, and never falls back from one scheme to the
    115:**Trackers: `tracker()`.** Each is `scripts/trackers/<name>.py`, loaded only when `archive.target`
    123:**Writes before a WAIT.** Eight, each a named exception to confirm-before-writing: ship's `base` and
    147:**Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every
    173:**Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `stage: dropped` and commits
    178:**Releasing: `unreleased()`.** `closed_changes()` is the one walk over landed changes, each
    185:**Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
    211:**The board: `scripts/board.py`.** It writes nothing, `stage:` included, serves `127.0.0.1`
    234:**The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one register of change requests.
    249:**Intake: `recorded_issues()`.** Each issue the repo records has exactly one record (an entry's
    255:**Metrics: `scripts/metrics.py`.** Close's `measure` step writes a change's numbers as `Sdlc-*`
    262:**Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
    283:**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    306:**Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
    318:**Ship.** Context docs are checked at ship, not close: `sdlc.py context` lists them, and ship
    336:**The skills' cases: `evals/`.** A `claude plugin eval` suite in this plugin's repo, or a host's
    351:**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    546:## Invariants the tests enforce
         500
    1

### Call 3

Command:
    grep -n '^#' plugins/factory/README.md && ls plugins/factory/scripts/ && grep -rn 'AGENTS.md\|AGENTS\b' tests/*.py | grep -v '^\s*#' | head -60
Exit: 0
Output:
    tests/test_modules.py:585:    """312 R12: AGENTS.md's *Modules loaded by path* names the three modules, and AGENTS.md
    tests/test_modules.py:588:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_modules.py:599:        assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"
    tests/test_modules.py:884:    """292 R10: the factory README and AGENTS.md name `evidence.py` and leave its rules to its
    tests/test_modules.py:887:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:941:    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
    tests/test_modules.py:942:    and `host_env()`, AGENTS.md `git_env()` too, and leave the park's rules to the module's
    tests/test_modules.py:945:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:952:    assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"
    tests/test_modules.py:1011:    """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
    tests/test_modules.py:1014:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:1067:# AGENTS.md's names for core's copies.
    tests/test_modules.py:1075:    """491 R11: the factory README and AGENTS.md name `machine_pool.py` and leave the machine's
    tests/test_modules.py:1078:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:2695:    """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT (251 R17: with
    tests/test_modules.py:2699:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_preflight.py:126:    (root / "scripts" / "AGENTS.md").write_text("the scripts\n", encoding="utf-8")
    tests/test_preflight.py:167:    assert "scripts/AGENTS.md" in [d["path"] for d in out["context"]["docs"]]
    tests/test_readiness.py:252:    assert item["status"] == "missing" and "no CLAUDE.md or AGENTS.md" in item["detail"]
    tests/test_readiness.py:253:    (root / "AGENTS.md").write_text("# agents\n", encoding="utf-8")

### Call 4

Command:
    grep -rln '"AGENTS.md"\|AGENTS.md"' tests/*.py; grep -rn 'ROOT / "AGENTS.md"\|AGENTS_MD\|"AGENTS.md")' tests/*.py
Exit: 0
Output:
    tests/test_modules.py:588:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_modules.py:887:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:945:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:952:    assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"
    tests/test_modules.py:1014:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:1078:    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py:2699:    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    tests/test_preflight.py:126:    (root / "scripts" / "AGENTS.md").write_text("the scripts\n", encoding="utf-8")
    tests/test_readiness.py:253:    (root / "AGENTS.md").write_text("# agents\n", encoding="utf-8")
    tests/test_readiness.py:366:    (root / "AGENTS.md").unlink()
    tests/test_sdlc.py:1896:    (root / "AGENTS.md").write_text(
    tests/test_sdlc.py:1899:    (root / "lib" / "AGENTS.md").write_text("# lib agents\n", encoding="utf-8")
    tests/test_sdlc.py:1901:    (root / "src" / "api" / "AGENTS.md").write_text(
    tests/test_setup_lifecycle.py:597:    (root / "AGENTS.md").write_text(
    tests/test_setup_lifecycle.py:621:    assert after.pop("AGENTS.md").startswith("# Guide"), "the context doc is left"
    tests/test_setup_lifecycle.py:1195:    (bare / "AGENTS.md").write_text("# Guide\n", encoding="utf-8", newline="\n")
    tests/test_setup_lifecycle.py:1196:    _git(bare, "add", "AGENTS.md")
    tests/test_setup_lifecycle.py:1199:    (bare / "AGENTS.md").write_text("# Guide\n\nMy own line.\n", encoding="utf-8", newline="\n")
    tests/test_skills.py:2064:                ROOT / "AGENTS.md"):  # fmt: skip
    tests/test_skills.py:2214:    agents = " ".join((ROOT / "AGENTS.md").read_text(encoding="utf-8").split())

### Call 5

Command:
    sed -n 575,610p tests/test_modules.py; echo ----; sed -n 875,1100p tests/test_modules.py; echo ----; sed -n 2690,2720p tests/test_modules.py
Exit: 0
Output:
                     "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/"):  # fmt: skip
            assert name in agents, name
        updates = agents[agents.index("**Updates:") :]
        updates = " ".join(updates[: updates.index("\n\n")].split())
        assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates
        # 251 R17: the marker also holds ship's review rounds, and a deep diff's blobs are said.
        assert "review rounds" in updates and "hash-object -w" in updates
        reads = agents[agents.index("**The factory:") :]
        reads = reads[: reads.index("\n\n")]
        assert "AUTOPILOT_STATE" in reads and "AUTOPILOT_RUN_LOCK" in reads


    # ---------------------------------------------------------------- 291: what a held change waits on


    RUN = "a" * 64
    HELD_TEXTS = ["HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n", "HELD: 7\n", "SINCE: x\n", "",
                  "HELD:  \n", "prose\nHELD: 012,  13 \n",
                  f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {RUN}\n",
                  f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: spec\nRUN: {RUN}\n",

### Call 6

Command:
    sed -n 300,330p tests/test_factory_docs.py; sed -n 370,395p tests/test_factory_docs.py; echo ----; sed -n 1440,1465p tests/test_factory_seed.py; echo ----; sed -n 905,940p tests/test_host_cases.py; echo -----; sed -n 2050,2080p tests/test_skills.py; sed -n 2205,2230p tests/test_skills.py
Exit: 0
Output:
                assert phrase not in flat, f"{rel}: {phrase}"
        decide = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "carried to the landing" in decide
        agents = " ".join((ROOT / "AGENTS.md").read_text(encoding="utf-8").split())
        assert "a READY decision that leaves an open default it may not carry to the landing" in agents


    STOP_NIT = (
        "A nit that says a later run would stop on it (a reply a mend can't fix, or a refusal a later "
        "step would hit) is never minor: it is carried to `notes.md`, at least as a seed."
    )


    def test_a_nit_that_predicts_a_stop_is_never_minor() -> None:
        """423: the approver and the arbiter say, in the same words, that a nit predicting a stopped
        run is carried to `notes.md`; the approver never files it as a nit or drops it."""
        for name in ("approver", "arbiter"):
            flat = " ".join((FACTORY / "agents" / f"{name}.md").read_text(encoding="utf-8").split())
            assert STOP_NIT in flat, name
        flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())

### Call 7

Command:
    sed -n 1511,1623p plugins/factory/README.md
Exit: 0
Output:
    The landing's own code (`land`, `land --close`, `land-check` and `land-verdicts`, the one place
    the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    binds to a live view of its own names; its docstring says where the line between the two falls.
    It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
    whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
    needn't be. The train (`train`, its state, its tip's gate and its `--run` loop) and `resolve`, the
    code that moves a host's branches, live in `scripts/train.py`, loaded and bound the same way and
    listed in this repo's `[review] sensitive` too; it commits nothing, leaving every commit to
    `landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in
    `scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
    `factory.py`, but for its records' names, read in `run_records.py`. Each docstring is its module's
    rules: change a rule
    there, not here.

    ## License

    MIT. The agents adapt material from [Agent Skills](https://github.com/addyosmani/agent-skills) by
    Addy Osmani, under MIT: see `NOTICE`. The loop's shape is the idea behind zazencodes' "Software
    Factory for Claude Code"; no text of it is used, since it carries no license.

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/507-docs-point-at-the-code/plugins/factory/scripts && for f in run_state train evidence machine_pool landing autopilot patch_round; do echo "=== $f"; python3 -c "import ast,sys;print(ast.get_docstring(ast.parse(open('$f.py').read())))"; done
Exit: 0
Output:
    what earlier rounds settled (`settled()`), the untouched changes (`_untouched()`), the cheap nits a
    rework is handed (`cheap_nits()`), whether the approver's reply disagrees with itself
    (`decision_preamble()`), the open defaults a READY may not carry to the landing (`uncarried()`),
    an ESCALATE with no reason the script reads (`unreasoned()`), and the gate as it stands
    (`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`), read with
    `parking.py`'s reader, and an agent step's park under memory held outside the factory (`PARKED:
    agent`, 468), read once the step is chosen, in front of it (`_agent_park()`,
    `_read_agent_park()`). A reviewer reply unrun by memory held outside the factory gets one fresh
    `review`, recorded as `<role> <round> outside` in `runs/mended`, before it spends its mend. What
    a round changed (`reworked()`) and a round only answers wrote (`answer_round()`) are
    `factory.py`'s, since it reads them too. It decides from the rounds alone, reading no state file
    but `runs/mended`, the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of
    `decisions.md` or `spec.md`, a stop), the vouched `runs/unrun` (a reviewer reply whose session
    couldn't run its commands for the machine's room, never counted, 419), the vouched
    `build/land-accept.md` and whether `checks.md` exists (whether
    `precheck` has recorded an attempt on the build as it stands, `prechecked()`, 308), the vouched
    answered records (`build/round-<N>.answered.md`) and the vouched
    directed records (`build/round-<N>.directed.md`, each direction of the person's and each answer a
    ...
    </persisted-output>

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/507-docs-point-at-the-code && git log --diff-filter=A --format=%h -n 5 -- '.sdlc/work/*/checks.md' | head -3 | while read h; do git show --stat --format=%s $h | grep checks.md; done; git branch --list main; git merge-base HEAD main
Exit: 0
Output:
     .sdlc/work/503-remove-older-deploy-shim/checks.md  |  24 +
     .sdlc/work/495-one-record-reader/checks.md         |   45 +
     .sdlc/work/502-tests-that-can-fail/checks.md       |   35 +
    + main
    0da8076f6015a4207dfeb33bdc439e44e71c3142

### Call 10

Command:
    h=$(git log --diff-filter=A --format=%h -n 1 -- '.sdlc/work/495-one-record-reader/checks.md'); git show $h:.sdlc/work/495-one-record-reader/checks.md
Exit: 0
Output:
    ```

    ## The docstrings name the one reader

    R9: the module's docstring says how `factory.py` finds it, `factory.py`'s names it, and no factory
    script says the module keeps a copy; only an edit undoing those docstrings could fail it.

    ```sh
    grep -q sdlc_path scripts/run_records.py && grep -q run_records plugins/factory/scripts/factory.py && ! git grep -n -E "run_records[^\n]*(keeps a copy|keeps copies|copies)" -- plugins/factory/scripts
    ```

    ## The map names the one reader

    R10: AGENTS.md, the reference and the factory's README name `scripts/run_records.py`, and
    AGENTS.md says every factory command needs its own `sdlc` through `sdlc_path()`, one mention more
    than the base's one; only a revert of the docs could fail it.

    ```sh
    test "$(grep -l "run_records.py" AGENTS.md docs/REFERENCE.md plugins/factory/README.md | wc -l | tr -d ' ')" -eq 3 && test "$(grep -c sdlc_path AGENTS.md)" -ge 2
    ```

### Call 11

Command:
    grep -n '^READY_CAUSES\|^IDLE_CAUSES\|^USE_STEPS\|^LANDED_GATES\|^LEAD_PARTS' -A6 scripts/metrics.py; grep -n '^READY_SPLIT\|^IDLE_SPLIT' -A4 scripts/retro.py; grep -n 'wait_\|idle_\|five fields\|five every' docs/REFERENCE.md | head -40
Exit: 0
Output:
    88:idle_minutes = 30                           # the default: a longer wait is the person away, not answering
    2438:- **response**: time waiting on the person, up to `metrics.idle_minutes`;
    2700:`ready_wait` by what it waited on, as fields right after it: `wait_checks` (its acceptance
    2702:`wait_asked` (a question naming the change, the landing's included, while it waited for your
    2703:answer), `wait_train` (any landing train under way, from the train log in the git common dir,
    2704:`sdlc-factory-trains.jsonl`), `wait_pool` and `wait_memory` (a factory step waiting for the
    2705:machine's slots, or for cores when admitted by measured fit, or for memory, from its `runs/machine-waits.jsonl`), `wait_gate` (the hand gate
    2706:running, its `Seconds:` lines), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines)
    2707:and `wait_rest`, the minutes the others leave, so they add up to `ready_wait`. A moment two of the timed ones share counts
    2711:carries the five fields every split has had (`process.lead.ready_causes`); `wait_gate` came
    2712:later, and `wait_pool` and `wait_memory` later still, so each of their shares is taken only over
    2716:splits `idle` the same way, as fields right after `idle=`: `idle_decide` (a run that starts
    2719:`idle_asked` (a question naming the change, while it waited for your answer), `idle_pool` and
    2720:`idle_memory` (a step waiting for the machine's slots, or for cores when admitted by measured fit,
    2722:`runs/machine-waits.jsonl`), `idle_gate` (the round gates running, the `Seconds:` lines of
    2723:`build/round-<N>.gate.md` for the rounds up to the one that made it ready), `idle_slot` (their
    2725:are the rows', so none counts twice) and `idle_rest`, the minutes the others leave, so they add up
    2730:`Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
    2731:over the changes whose line carries the five every idle split has had (`process.lead.idle_causes`),
    2732:`idle_pool`'s and `idle_memory`'s over the lines that carry them, and the report names them after

### Call 12

Command:
    sed -n 2690,2740p docs/REFERENCE.md; grep -n 'Sdlc-Use\|gate=\|Sdlc-Lead\|lead=' docs/REFERENCE.md | head -30; grep -n 'def test_docs_name_the_use_record' -A30 tests/test_metrics.py
Exit: 0
Output:
    2794-    text it was written as, so an all-digit class keeps its leading zero."""
    2795-    back = metrics.parse_trailers(
    2796-        "Close 001-reopen-drafts\n\nSdlc-Machine: cores=8 mem_gb=16 arch=arm64 class=01234567"
    2797-    )
    2798-    assert back["machine"] == {"cores": 8, "mem_gb": 16, "arch": "arm64", "class": "01234567"}
    2799-
    2800-
    2801-def test_the_machine_line_names_only_what_was_read() -> None:
    2802-    """372 R1: the line names the facts read, in order, never a missing one as 0, and a class only
    2803-    when all three are known; with none known there is no line."""
    2804-    full = metrics.machine_trailer({"cores": 8, "mem_gb": 16, "arch": "arm64"})
    2805-    cls = metrics.machine_class(8, 16, "arm64")
    2806-    assert full == f"Sdlc-Machine: cores=8 mem_gb=16 arch=arm64 class={cls}"
    2807-    partial = metrics.machine_trailer({"cores": 8, "mem_gb": None, "arch": "arm64"})
    2808-    assert partial == "Sdlc-Machine: cores=8 arch=arm64"
    2809-    assert "=0" not in partial and "class=" not in partial
    2810-    assert metrics.machine_trailer({"cores": None, "mem_gb": 16, "arch": None}) == (
    2811-        "Sdlc-Machine: mem_gb=16"
    2812-    )
    2813-    assert metrics.machine_trailer({"cores": None, "mem_gb": None, "arch": None}) is None

### Call 13

Command:
    sed -n 2186,2200p docs/REFERENCE.md; echo ----; sed -n 2478,2492p docs/REFERENCE.md; echo ----; sed -n 2676,2690p docs/REFERENCE.md; echo -----; sed -n 2738,2770p docs/REFERENCE.md
Exit: 0
Output:
    admitted (`admitted`, `fit` or `weight`). `cpu` is a
    lower bound: a process orphaned or left in the background isn't counted. An agent session's row
    covers the session and the commands it ran. Per command, each Bash call adds a `command` row
    (`Sdlc-Use: command`) and a UI review's screenshots a `shots` row, and the session's own `agent`
    row has `weight` 0, its `nested` the weight its commands take though no caller held it, and its
    `cpu` still includes its commands', which their `command` rows count again: size `[machine] slots`
    from the `command` line, not the `agent` one. A step that never held its slots writes none, a
    change with no `runs/` folder gets none (a `check` on a change built by hand leaves it as it was), and where the
    platform has no such accounting (Windows) none is written. On the line, `wall` and `cpu`
    are the step's seconds summed, `share` the core-seconds it was given, `slots` the slot-seconds it
    held and `peak_mb` the largest peak, left out when unknown, never 0. Steps are never summed into
    one another: a check inside an agent's session is in both. When building them fails, they are
    left out and `Sdlc-Coverage` gains ` use=failed`. A `Close` commit without any was closed before
    use was recorded, or had none: unmeasured, never a use of 0. The retrospective's pipeline reads
    the rows as recorded (`pipeline.use`): per step its runs, the `cores` it used and the `share` it
    was given and `slots` it held (each over its wall time), `ratio` (cores over share), the largest
    `peak_mb`, and the changes it ran in, of `n`, so a host can see which kinds use more or less than
    they hold.

    What the change ran on goes on the line after `Sdlc-Lead`, on every `Close` and `Drop` commit:

### Call 14

Command:
    uv run --quiet --group dev python -c "
    import importlib.util,sys
    from pathlib import Path
    s=importlib.util.spec_from_file_location('rr','scripts/run_records.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    for k,v in vars(m).items():
      if k.isupper() and isinstance(v,Path) and v.parts and v.parts[0] in ('runs','build'): print(k,v.as_posix())
    "; sed -n 1050,1240p plugins/factory/README.md | grep -n '' | sed -n 1,200p | grep -E '^\d+:\s{0,8}(runs|build|[│├└ ])' | head -0; sed -n 1050,1075p plugins/factory/README.md
Exit: 0
Output:
                                    section a run, each shell call's command, exit and output's tail;
                                    build/round-<N>.behaviour.evidence.md and build/land-<n>…
                                    likewise for the behaviour check's and the landing's replies,
                                    each read only while the records ledger vouches for it
      build/round-<N>.files         what each round's build left, hashed by path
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
                                    record is, removed by the next attempt that isn't busy; or
                                    PARKED: agent, an agent step's under memory held outside the
                                    factory, removed as its session starts
      runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; for a hold
                                    whose yes approved the run, APPROVES: build or spec, RUN: its

### Call 15

Command:
    awk 'NR>=1050 && NR<=1240' plugins/factory/README.md | awk '/^```/{n++} n==1' | grep -oE '^  (runs|build)/[^ ]+' | sort -u; grep -n 'def test_the_readme_names_every_way' -B2 -A25 tests/test_factory_docs.py | tail -15
Exit: 0
Output:
      runs/spec-questions.md
      runs/step.md
      runs/stopped.md
      runs/unrecorded
      runs/unrun
    334-
    335-
    336-# ---------------------------------------------------------------- a person's direction (273)
    337-
    338-
    339-def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
    340-    """273 R9: the `direction` part and the builder's own file both say a direction that departs
    341-    from a numbered requirement is a blocking decision, `follow R<k> over R<n>` first, never an
    342-    edit of `spec.md`."""
    343-    part = factory._prompt_file("common")["direction"]
    344-    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    345-    section = builder.split("## Decisions that aren't yours", 1)[1].split("\n## ", 1)[0]
    346-    for text in (part, section):
    347-        assert "`follow R<k> over R<n>`" in text
    348-        assert "[blocking]" in text and "never edits spec.md" in text.replace("`", "")

### Call 16

Command:
    sed -n 1075,1240p plugins/factory/README.md
Exit: 0
Output:
    subscription it shows where the spend went, not a bill. A resumed builder's session reports its
    total so far, so a session counts once, at its last figure.

    All of it is committed with the change, at `/sdlc-factory:land` or `/sdlc:ship`, so history keeps
    how the change was made. `findings.md` is written by `factory.py carry` at the approve step, and
    rewritten by a rerun, which replaces only the sections a factory role raised; `land --close` adds
    its landing rounds' findings the same way, each `Class:` naming its landing round, and commits it
    with no `Sdlc-Findings` trailer, so `/sdlc:retro` compares the two ways of building from one
    record without counting the agents' review as yours.
    Since it is public, every record is filed in a form the repo's own scan accepts: this machine's
    paths as marks (`<path-to-clone>`, `<home>`), the change's own folder by its full name, and any
    other shape the scan refuses, such as a test fixture's change cited by its bare number in
    quoted output, as a placeholder (the number in `<` and `>`). The approver's step stops the change
    when its folder still holds such a line (one written by hand, or filed before this rule), naming the
    file and line; `factory.py defuse NNN` rewrites it the same way.
    `/sdlc:close` counts from it what the run cost in rework (rounds after the first, red gates,
    `CHANGES` verdicts, the changes the arbiter dropped, an `ESCALATE`, a default you overturned at
    ship), so a factory change and one built by hand are measured the same way.

    ## Configuration: `.sdlc/factory.toml`

### Call 17

Command:
    sed -n 1,40p tests/test_feature_map.py; sed -n 200,230p tests/test_feature_map.py; sed -n 355,375p tests/test_feature_map.py
Exit: 0
Output:
    )
            "the note the exemption names is gone: drop the exemption"
        )


    def test_agents_md_fits_100_columns() -> None:
        """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
        lines = _text(ROOT / "AGENTS.md").splitlines()
        assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []


    def test_tell_and_amend_are_on_both_maps() -> None:
        """378 R16: the person's write mid-run, `tell`, and the spec's second fixed edit, `amend`,
        each have an entry in the feature map and a place on the process map."""
        entries = _entries()
        [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
        calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
        for term in ("tell", "amend"):
            assert term in entries, term
            assert term in calls, term

### Call 18

Command:
    grep -n '^RUN_STATE_PY\|^FACTORY_SCRIPTS\|^MACHINE_PY\|^ROOT\b\|^FACTORY_DIR\|^def _module_doc' tests/test_modules.py
Exit: 0
Output:
    22:ROOT = Path(__file__).resolve().parents[1]
    30:RUN_STATE_PY = ROOT / "plugins" / "factory" / "scripts" / "run_state.py"
    35:MACHINE_PY = ROOT / "plugins" / "factory" / "scripts" / "machine_pool.py"
    548:def _module_doc(path: Path) -> str:
    1291:FACTORY_SCRIPTS = [

### Call 19

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_the_readme_names_cores_reads_of_the_factory tests/test_modules.py::test_agents_md_names_every_state_write 2>&1 | grep -E 'Error|assert|passed|failed' | head -20
Exit: 0
Output:
    >       assert len(longest) <= MAP_BLOCK_LINES, (
    E       AssertionError: '**The factory: `plugins/factory/`.** `sdlc-factory`, optiona' runs to 194 lines, past 30: move its detail where its pointer leads
    E       assert 194 <= 30
    tests/test_feature_map.py:385: AssertionError
            assert len(modules) > 1, modules
    >           assert path.name in agents, f"AGENTS.md doesn't name {path.name}"
    E           AssertionError: AGENTS.md doesn't name run_state.py
    E           assert 'run_state.py' in '# AGENTS.md\n\nThis file provides guidance to coding agents, Claude Code included, when working with code in this\nre...  matching `LICENSE`.\n\nTests load `scripts/sdlc.py` by path with `importlib`, si
    tests/test_modules.py:1096: AssertionError
    >       assert f"\n{CORES_READS_HEADING}\n" in mechanism, "the section isn't under ## Mechanism"
    E       AssertionError: the section isn't under ## Mechanism
    E       assert "\n### What sdlc reads and writes of the factory's\n" in "\n`scripts/factory.py` does what isn't left to a model: which change a session is in and whether its\nstage allows th...its records' names, read in `run_records.py`. E
    tests/test_modules.py:2732: AssertionError
    3 failed, 1 passed in 23.66s

### Call 20

Command:
    sed -n 351,400p AGENTS.md
Exit: 0
Output:
    (`instructions()`, 434), autopilot's state and run lock in
    the git common dir (`AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`) and its run's report folder,
    `.sdlc/reports/autopilot/<id>/` (its costs,
    `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), a seed group's
    private folder, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards (`seed_drafts()`), and
    the base branch's `[ui]` and the screenshot sets under
    `.sdlc/reports/shots/<change>/`, for ship's UI review (`_ui_at()`, `_current_shots()`), and its
    skill folders' names and `factory.py`'s `@command` names, as text, for the retrospective's `surface`
    (`COMMAND_RE`), never running `factory.py`: each reads the other's files with copies of its parsing
    (`risk_paths()` and the regexes included), pinned by tests, but for a run's records: those are
    read in `scripts/run_records.py` alone, which both scripts load, the factory through
    `sdlc_path()`, so every factory command, not only `fresh`, `upgrade` and the landing, needs the
    `sdlc` of its own version beside it and runs no command without it; and no other core file names a
    record (`tests/test_modules.py`). Agents that judge have no Write; only the builder and the resolver
    edit (the builder's sub-agents only `Agent(Explore, Plan)`; the resolver, a train conflict's own
    agent, only the files the conflict names, which `resolve --continue` checks), and no agent commits.
    `factory.py agent` is the one place the factory runs `claude`, and `factory.py gate` and `check`,
    through one function (`_run_check()`), the only places it runs a host's command, the base branch's
    `[commands] check` (or its `round_check` for a build round's gate, told `SDLC_CHANGED` and
    `SDLC_FORK`, which `child_env()` strips from every other child), and `[commands] build` for

### Call 21

Command:
    sed -n 400,545p AGENTS.md
Exit: 0
Output:
    `decision_preamble()`), or none at all (`unanswered()`), a READY decision
    that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no
    reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of
    backticks is read unwrapped, `unwrapped()`, in `run_records.py`), or a
    `verified.md` the script can't read, is the one stop a run mends, once a round for each role, a
    landing round counting as its own (`agent --task mend` or
    `--task land-mend`, recorded in `runs/mended`); a reply still unread after its mend is a `reask`
    stop, one fresh session of that role a round, the landing's counted apart, run only behind the
    person's yes (`--task reask` or `--task land-reask`, recorded there too, `reasked()`), and after it
    `hand`, shipped by hand. No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`); the build's own `precheck` step runs them under the
    build's yes, before `stage: test`, only when every command passes the read-only list (autopilot's
    bar), else records a held attempt, and never a landing step (`cmd_precheck()`, in `landing.py`), so
    the landing's question shows them passed and `land-check` gives no risk signal for them (D3);
    `accept` stays never pre-approved. Only the current
    `decision.md` is ever a run's decision: an ESCALATE sent back for another build (`restart_state()`,
    `cmd_restart()`) is kept as
    `decision-<n>.md`, never written over, and its new run counts its rounds from the round its
    `build/round-<R>.restart.md` names. The eval and the review write only under `.sdlc/reports/`, and
    never the register.

### Call 22

Command:
    mkdir -p /tmp/sdlc507 && cat > /tmp/sdlc507/factory_para.md <<'EOF'
    **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    `yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, nor `sdlc` runs
    `factory.py`: each reads the other's files with copies of its parsing, pinned by tests, and the
    factory README's *What sdlc reads and writes of the factory's* lists all `sdlc` touches. A run's
    records are the exception, read in `scripts/run_records.py` alone, which both scripts load, the
    factory through `sdlc_path()`, so every factory command needs the `sdlc` of its own version beside
    it. Agents that judge have no Write; only the builder and the resolver edit (the resolver only the
    files a train conflict names), no agent commits, and no agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place the factory
    runs `claude`, and `_run_check()` (`gate`, `check`) the one place it runs a host's command, but for
    `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose
    `SDLC-PROBE:` line is a signal alone. Every child gets `child_env()`, built on `host_env()`, and
    every git call `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship`
    and `close`, so a host's deploy runs only through close; a batch lands as a train (`train.py`),
    which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps.
    No agent edits an approved spec: `move` and `amend` are its only edits, each a fixed one on the
    person's answer; `tell` and `instruct` are the person's writes, each refused in an agent's session.
    A gate, build or accept record is a verdict only while the records ledger vouches for it
    (`vouched()`). The landing's WAIT approves itself only when no change carries a risk signal,
    recorded as `Sdlc-Landed: by=auto`, never as the person's. Every heavy step holds its weight of
    `[machine] slots`, on locks in the git common dir, never `sdlc.lock`. The factory's one hook is
    `SessionStart` on `compact`. The eval and the review write only under `.sdlc/reports/`, and never
    the register. `landing.py`, `train.py`, `patch_round.py`, `autopilot.py`, `evidence.py`,
    `parking.py`, `holding.py`, `machine_pool.py` and `run_state.py` are each loaded by path and bound
    to `factory.py`'s names, each one's docstring its rules, and the README's *Mechanism* names each;
    `STEPS` and the README's table bound every step.

    **Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
    approves a bounded run in which intents are opened and specs copied and built on unseen. Its state
    (`AUTOPILOT_STATE`) and run lock (`AUTOPILOT_RUN_LOCK`) are in the git common dir, and each step is
    a subprocess told by `AUTOPILOT_RUN_ENV`, which `factory.py` takes out of its own env as it starts
    (`take_markers()`), as it does `TRAIN_RUN_ENV`, so no host command, `sdlc.py`, git hook or agent it
    starts sees either; only `loop_env()` gives them back, to a loop's own children. `--by autopilot`
    is refused to every process but those children (`autopilot_running()`), and no skill but its own
    names it (`test_only_autopilot_names_by_autopilot`): a guard against inheriting the marker by
    accident, not a boundary against a same-user process that sets it on purpose. Its calls are always
    its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and `person` that no reader folds
    into either, `→ decided by autopilot:` on the ledger (`DECIDED_AUTOPILOT`, never `DECIDED`), and
    `opened_by: autopilot` on an intent. It never upgrades a change, moves a requirement, runs cases,
    reasks an agent, starts a session on Fable, opens or steps a patch round (`NO_PATCH_AUTOPILOT`),
    marks a change urgent or runs a check the read-only list refuses. It holds (`hold_causes()`) what
    touches `[autopilot] guards` (unset, the docs and `[review] irreversible` and `sensitive`) or the
    running plugin's own code whatever `guards` says (`own_paths()`), and ends a run whose own code
    changes under it (`code_changed()`). Its budgets, its limits and `enabled` are the base branch's
    `[autopilot]`, fixed at `--begin`. Its docstring and the factory README's *Autopilot* say the rest.
    EOF
    cd <path-to-clone>/.claude/worktrees/507-docs-point-at-the-code && python3 - <<'PY'
    from pathlib import Path
    p = Path("AGENTS.md"); text = p.read_text(encoding="utf-8")
    start = text.index("**The factory: `plugins/factory/`.**")
    end = text.index("\n\n## Invariants the tests enforce")
    new = Path("/tmp/sdlc507/factory_para.md").read_text(encoding="utf-8").rstrip("\n")
    p.write_text(text[:start] + new + text[end:], encoding="utf-8", newline="\n")
    PY
    git diff --stat; awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 6, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
     plugins/factory/README.md | 54 +++++++++++++++++++++++++++++++++++++++++++++++
     tests/test_feature_map.py | 27 ++++++++++++++++++++++++
     tests/test_modules.py     | 51 ++++++++++++++++++++++++++++++++++++--------
     3 files changed, 123 insertions(+), 9 deletions(-)
    AGENTS.md: 12

### Call 23

Command:
    python3 --version && python3 - <<'PY'
    from pathlib import Path
    p = Path("AGENTS.md"); text = p.read_text(encoding="utf-8")
    start = text.index("**The factory: `plugins/factory/`.**")
    end = text.index("\n\n## Invariants the tests enforce")
    new = Path("/tmp/sdlc507/factory_para.md").read_text(encoding="utf-8").rstrip("\n")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text[:start] + new + text[end:])
    PY
    git diff --stat AGENTS.md
Exit: 0
Output:
    Python 3.9.18
     AGENTS.md | 234 ++++++++++++--------------------------------------------------
     1 file changed, 44 insertions(+), 190 deletions(-)

### Call 24

Command:
    cat > /tmp/sdlc507/run_check.py <<'PY'
    import re, subprocess, sys
    from pathlib import Path
    text = Path(".sdlc/work/507-docs-point-at-the-code/checks.md").read_text(encoding="utf-8")
    name = sys.argv[1]
    section = text.split(f"\n## {name}\n", 1)[1].split("\n## ", 1)[0]
    block = section.split("```sh\n", 1)[1].split("\n```", 1)[0]
    sys.exit(subprocess.run(["sh", "-c", block]).returncode)
    PY
    python3 /tmp/sdlc507/run_check.py "Every name the factory paragraph held is still said"
Exit: 1
Output:
    not said anywhere: `--task land-mend`
    not said anywhere: `--task land-reask`
    not said anywhere: `Agent(Explore, Plan)`
    not said anywhere: `RECORDS_LEDGER`
    not said anywhere: `build/*.evidence.md`
    not said anywhere: `plugins/factory/scripts/evidence.py`
    not said anywhere: `plugins/factory/scripts/holding.py`
    not said anywhere: `plugins/factory/scripts/machine_pool.py`
    not said anywhere: `plugins/factory/scripts/parking.py`
    254 of 263 spans found

### Call 25

Command:
    grep -n 'plugins/factory/scripts' docs/*.md | head; grep -n 'land-mend\|land-reask\|RECORDS_LEDGER\|evidence.md\|Explore' plugins/factory/README.md | head -20
Exit: 0
Output:
    docs/CONTRIBUTING.md:350:| `plugins/factory/scripts/landing.py` | the factory's landing, its one place that commits, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py
    docs/CONTRIBUTING.md:351:| `plugins/factory/scripts/train.py` | the landing train and `resolve`, the code that moves a host's branches, loaded and bound as `landing.py` is and listed in `[review] sensitive` too; it commits nothing |
    docs/CONTRIBUTING.md:352:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    293:The builder may start read-only `Explore` and `Plan` sub-agents of its own while it plans or
    694:  session ran, from its own stream, into the reply's evidence record (`build/round-<N>.evidence.md`
    1055:  build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
    1057:                                build/round-<N>.behaviour.evidence.md and build/land-<n>…
    1160:                                and its ## Evidence; build/patch-<k>.evidence.md its record

### Call 26

Command:
    sed -n 330,360p docs/CONTRIBUTING.md; sed -n 285,300p plugins/factory/README.md; grep -n 'mend' plugins/factory/README.md | head -40
Exit: 0
Output:
    808:options and its recommendation, each option under its line with its pros and cons and why the
    833:  (`factory.py amend`, below). Approving something kept outside
    886:sent (a rework, a fix, an answer, a mend), and when no builder step is ahead (a build waiting
    939:checkable>`. When your answer starts with those words, `verdicts` names `amend` (after a `move`,
    940:before an `upgrade`), and `factory.py amend` makes one fixed edit to `spec.md`. It adds one line
    945:stands. Only your answer amends the spec: never an agent, never the supervisor's own reading, and
    1036:recommends, naming why, when the approver wrote `## Reconsider the approach`, the rounds ran out,
    1038:recommendation otherwise. After that yes, the person-only `factory.py fable NNN` (refused in an
    1091:  runs/never-ran.jsonl          one JSON line for each citation a mend's stop refused as never
    1092:                                ran: the mend, the reply, the citation, its shape and the calls
    1143:                                mend, rerun or land
    1165:  build/patch-<k>.amended       the paths a landing took into the change's commit: its first
    1166:                                commit, or an amend of a put-back change's
    1168:  runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
    1177:                                STEP: mend and its ROLE: while agent --task mend runs
    1181:                                agent, gate, check, precheck, tell, move, amend, upgrade,
    1315:blocking = 3                               # a blocking call answered with its recommendation
    1460:held as `a requirement only the person adds: D<n>`, and a run that names `amend`; and a blocking
    1461:call with no recommendation, or one recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    1546:`patch`, `patch-fix`, `patch-review` and `patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's

### Call 27

Command:
    f=/tmp/sdlc507/readme_flat.txt; tr -s '[:space:]' ' ' < plugins/factory/README.md > $f; for p in 'SDLC_FORK' 'refuse while held' 'second `--run`' 'read_upgrade()' 'counted as a restart' 'AGENT_SESSION_ENV' "person's-write row" 'orienting.md' 'SESSION_PROMPTS' 'command-timeout' 'CLAUDE_CODE_SHELL_PREFIX' 'parse_trailers' 'write-spec`)' 'cmd_urgent()' 'CONTRACT:' 'digests' '--seeds' 'git_env()' 'restart.md` names' 'resolve --continue` checks' 'records ledger' 'no longer runs `base`' 'register_only()' 'refused push' 'never sent to an agent' 'how-to-check' 'tell it from its child'; do printf '%s: ' "$p"; grep -o -- "$p" $f | wc -l; done
Exit: 0
Output:
    orienting.md:        2
    SESSION_PROMPTS:        1
    command-timeout:        2
    CLAUDE_CODE_SHELL_PREFIX:        4
    parse_trailers:        0
    write-spec`):        1
    cmd_urgent():        0
    CONTRACT::        1
    digests:        0
    --seeds:        1
    git_env():        0
    restart.md` names:        0
    resolve --continue` checks:        0
    records ledger:       13
    no longer runs `base`:        0
    register_only():        0
    refused push:        1
    never sent to an agent:        0
    how-to-check:        5
    tell it from its child:        0

### Call 28

Command:
    for p in 'def read_upgrade' 'def register_only' 'def git_env' 'def cmd_urgent' 'def code_changed' 'def restart_state' 'AGENT_SESSION_ENV =' 'def _run_loop' 'def cmd_upgrade'; do echo "== $p"; grep -rn -A8 "$p" scripts plugins/factory/scripts | head -12; done 2>/dev/null | cut -c1-200
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py-1614-    state.pop("ended", None)
    plugins/factory/scripts/autopilot.py-1615-    state.pop("code_changed", None)  # read again: the code as it is now, against `--begin`'s
    plugins/factory/scripts/autopilot.py-1616-    state["cancel"] = False
    plugins/factory/scripts/autopilot.py-1617-    running: dict = {}
    plugins/factory/scripts/train.py:1831:def _run_loop(main: Path) -> int:
    plugins/factory/scripts/train.py-1832-    """Read the train, take the step it names, read again: until `done`, or the first stop
    plugins/factory/scripts/train.py-1833-    (R4), a cancel between steps (R7), or the same step named twice with nothing changed. With
    == def cmd_upgrade
    scripts/sdlc.py:3093:def cmd_upgrade(root: Path, ident: str) -> int:
    scripts/sdlc.py-3094-    """Upgrade a Tier 1 change to Tier 2 in its own checkout: `tier: 2`, `stage: plan` and
    scripts/sdlc.py-3095-    `updated:` edited in place by `stamp_shipped`'s rule, every other byte of `intent.md` kept,
    scripts/sdlc.py-3096-    and `spec.md` and `plan.md` scaffolded from the templates `new` uses, only where missing: a
    scripts/sdlc.py-3097-    file there already is `kept`, never written over. Refused, writing nothing, on the base
    scripts/sdlc.py-3098-    branch, for an id this checkout's branch doesn't name, a change already at Tier 2, or one at
    scripts/sdlc.py-3099-    any stage but `plan` or `build`. The factory runs it, through `factory.py upgrade`, once the
    scripts/sdlc.py-3100-    person's answer to a blocking decision says so; it is one-way, and there is no downgrade."""
    scripts/sdlc.py-3101-    home = main_root(root)
    plugins/factory/scripts/factory.py:7054:def cmd_upgrade(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py-7055-    """Upgrade a Tier 1 change to Tier 2 during its run, once the person's answer to a blocking
    plugins/factory/scripts/factory.py-7056-    decision said so: refused unless `verdicts` names `upgrade`. Writes

### Call 29

Command:
    f=/tmp/sdlc507/readme_flat.txt; for p in 'instruct --hook' '--by autopilot' 'by=auto' 'upgraded once' 'restart.md' 'resolve --continue' 'decision-<n>.md'; do echo "== $p"; grep -o -- ".\{200\}$p.\{250\}" $f | head -2; done
Exit: 0
Output:
    == instruct --hook
    ork, in three parts: your ranked instructions, where things stand, and what's next for you. A context summary cuts a skill's text, so the one hook in the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's start af
    == --by autopilot
    he same commands the build skill runs (`AUTOPILOT_STEPS`), a change waiting at `stage: plan` until every change it `depends_on` has its `Close` commit, a Tier 2's spec drafted and copied (`write-spec --by autopilot`); asks the planner for t
    the goal's open outcomes, else the writer's, else `none`), the seed's `origin:`, its number in the heading and `opened_by: autopilot`; and lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`), waiting
    == by=auto
    or not reading, the base branch's deploy, a config of its own that sets what a close runs, undone notes, nits to file, a hold autopilot recorded in its `runs/autopilot.md`), recorded as `Sdlc-Landed: by=auto` on the change's commit and neve
    raiser's first option (`answer --by autopilot`), each ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's `escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's `- SHOWN:`
    == upgraded once
    rewrites `plan.md` against the approved spec, and builds to it. Round P is gated, reviewed against the spec and decided like any, its round limit counted from P. Nothing is moved by hand. A change is upgraded once and never back, and `fresh
    == restart.md
    calated change at `stage: test` asks once more, and on your yes (`yes, <words>` adds your own direction) `factory.py restart` keeps the old `decision.md` as `decision-<n>.md`, writes `build/round-<R>.restart.md` and sets `stage: build`. A f
    s that are yours, each one's options under it decision.md opens DECISION: READY or DECISION: ESCALATE decision-<n>.md an escalated run's decision, kept as it was when it was sent back build/round-<N>.restart.md RESTART: decision-<n>.md, and
    == resolve --continue
     change's intent | only those files | | `approver` | READY or ESCALATE, for the person at ship | no | Only the builder and the resolver edit, the resolver only the files a conflict names: `factory.py resolve --continue` refuses a resolution
    == decision-<n>.md
    back.** `/sdlc-factory:build NNN` on an escalated change at `stage: test` asks once more, and on your yes (`yes, <words>` adds your own direction) `factory.py restart` keeps the old `decision.md` as `decision-<n>.md`, writes `build/round-<R
    EPT: and - DROPPED: lines, one per change asked for, by its id decisions.md the ledger of the calls that are yours, each one's options under it decision.md opens DECISION: READY or DECISION: ESCALATE decision-<n>.md an escalated run's decis

### Call 30

Command:
    grep -n 'sensitive' .sdlc/config.toml; grep -n 'autopilot' docs/CONTRIBUTING.md | head -5
Exit: 0
Output:
    37:sensitive = [
    353:| `plugins/factory/scripts/autopilot.py` | autopilot, its state, its loop, its holds and its budgets, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |

### Call 31

Command:
    sed -n 37,50p .sdlc/config.toml && python3 /tmp/sdlc507/run_check.py "Every name the factory paragraph held is still said"
Exit: 0
Output:
    sensitive = [
      ".claude-plugin/",
      ".claude/settings.json",
      "scripts/trackers/",
      "check.sh",
      ".github/workflows/",
      "scripts/closing.py",
      "plugins/factory/scripts/landing.py",
      "plugins/factory/scripts/autopilot.py",
      "plugins/factory/scripts/train.py",
    ]
    # What setup copies into a host: a revert here never reaches a host that already ran setup.
    irreversible = ["defaults/", "templates/"]

    263 of 263 spans found

### Call 32

Command:
    grep -n '^FACTORY = ' tests/test_skills.py; sed -i.bak '' /dev/null 2>/dev/null; true
Exit: 0
Output:
    20:FACTORY = ROOT / "plugins" / "factory"

### Call 33

Command:
    grep -n 'def _note_cause\|def _take_hold' scripts/*.py plugins/factory/scripts/*.py; grep -rnE "core's cop(y|ies)|the board's copy|board's pinned copy" tests/*.py | cut -c1-220
Exit: 0
Output:
    scripts/sdlc.py:4601:def _note_cause(common: Path, token: <redacted>, cause: str) -> None:
    scripts/sdlc.py:4614:def _take_hold(common: Path, hold: dict) -> tuple[str | None, int | None]:
    plugins/factory/scripts/machine_pool.py:181:def _note_cause(where: Path, token: <redacted>, cause: str) -> None:
    plugins/factory/scripts/machine_pool.py:244:def _take_hold(where: Path, hold: dict) -> tuple[str | None, int | None]:
    tests/test_board.py:174:    """105 R8: `decisions` ticks a superseded default, so the board's copy of the ledger pattern,
    tests/test_board.py:868:    the board's pinned copy of the paused steps."""
    tests/test_factory_decisions.py:2593:    about versions reads: the line regex, `read_ledger()`'s other keys, core's copies, and the
    tests/test_factory_gate.py:340:    yielded (0.0 for none), read back by the core's copy; a landing gate's record too."""
    tests/test_land.py:2426:    """230 R9: core's copy of the factory's `Nits taken in:` reader, which `inbox-commit` asks
    tests/test_modules.py:231:# 500 R5: the round's neighbours that stay in `factory.py`: the record readers core's copies are
    tests/test_modules.py:1067:# AGENTS.md's names for core's copies.
    tests/test_modules.py:2560:    writes the look answers core's copies read, and the kept default's."""
    tests/test_machine.py:170:    """357 R10: the factory's `key_line()` and core's copy give the same line, or None."""
    tests/test_records_ledger.py:5:tested where it is written. Its writers are pinned here to core's copies in `run_records.py`
    tests/test_records_ledger.py:216:    R11: one is `factory.py`'s writer and the other core's copy, under the same lock."""
    tests/test_records_ledger.py:232:# ---------------------------------------------------------------- R8: core's copy is pinned

### Call 34

Command:
    for loc in test_board.py:1:8 test_board.py:170:185 test_board.py:862:880 test_board.py:3134:3146 test_factory_decisions.py:2590:2605 test_factory_gate.py:336:350 test_land.py:2424:2436 test_modules.py:228:236 test_modules.py:2556:2568 test_machine.py:168:176 test_records_ledger.py:1:12 test_records_ledger.py:212:240; do f=${loc%%:*}; r=${loc#*:}; echo "=== $f $r"; sed -n "${r%%:*},${r#*:}p" tests/$f; done
Exit: 0
Output:
        argv = [sys.executable, str(script)]
        places = [str(root), str(folder)]
        writers = [(factory.__file__, "a"), (sdlc.__file__, "b")]
        kids = [subprocess.Popen([*argv, str(path), *places, mark, "50"]) for path, mark in writers]
        assert [k.wait(timeout=120) for k in kids] == [0, 0]
        rows = _rows(root)
        assert len(rows) == 100
        want = {factory._record_digest(mark * 200 + str(i)) for mark in ("a", "b") for i in range(50)}
        assert {r["sha256"] for r in rows} == want


    # ---------------------------------------------------------------- R8: core's copy is pinned


    @pytest.mark.portable
    def test_the_ledger_writer_is_pinned_to_core(tmp_path) -> None:
        """R8: `sdlc.py`'s `_vouch()` and `factory.py`'s write the same line for the same record, and
        each reads the other's as vouched."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME

### Call 35

Command:
    grep -n 'LEDGER_RE\|PAUSED\|paused' scripts/board.py | head; grep -n 'PAUSED\|def paused' scripts/run_records.py scripts/sdlc.py | head -5; grep -n 'def nits_taken_in\|def patch_state\|def patch_asks\|def read_patch_ask\|patch_state\|def _vouch' scripts/sdlc.py scripts/run_records.py | head; grep -n 'def ledger_line' scripts/run_records.py
Exit: 0
Output:
    94:# A pause (`run_records.PAUSES`, `factory.py`'s) keeps the position it paused at; `done`, and
    919:    paused = step in sdlc.run_records.PAUSES
    921:    at = AT.get(after) if paused else AT.get(step)
    936:        state = "done" if i < at else "todo" if i > at else "paused" if paused else "current"
    963:        "paused": paused, "stopped": False, "problems": [], "moves": None, "early": early,
    989:    `paused`,
    996:    its paused build track (112 R13)."""
    1005:    step = {"name": "spec", "state": "paused" if waits else "current",
    1009:        "paused": waits, "stopped": False, "problems": [], "moves": None, "early": None,
    1033:        "paused": False, "stopped": False, "problems": [], "moves": None, "early": None,
    scripts/sdlc.py:4927:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    scripts/sdlc.py:11019:def nits_taken_in(folder: Path, ids: list[str]) -> list[str]:
    scripts/run_records.py:1148:def _vouched_record(folder: Path, rel: str, ledger: Path | None) -> str | None:
    scripts/run_records.py:1303:    of `factory.py`'s `patch_state()`, pinned; None with none, or with no ledger (456 R4)."""
    2634:def ledger_line(change: str, record: str, text: str) -> str:

### Call 36

Command:
    sed -n 1298,1306p scripts/run_records.py; grep -n 'run_records\.\(LEDGER\|reading\|open_ledger\)' scripts/board.py | head -3; sed -n 11019,11024p scripts/sdlc.py
Exit: 0
Output:
        return done


    def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
        """The newest patch round whose ask record `ledger` vouches for, `{round, state, why}`: a copy
        of `factory.py`'s `patch_state()`, pinned; None with none, or with no ledger (456 R4)."""
        found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
        for k in sorted((int(m.group(1)) for m in found if m), reverse=True):
            name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
    def nits_taken_in(folder: Path, ids: list[str]) -> list[str]:
        """Those of `ids` the change in `folder` takes in, by id on a `Nits taken in:` line
        (`taken_lines()`) in `NIT_SECTIONS`, in `ids`' order, each matched whole, so `2026-11-17-1` is
        never named by `2026-11-17-11`: never an id in prose. As `factory.named_nits()` reads it."""
        named = "\n".join(
            taken_lines(_nit_section((folder / f).read_text(encoding="utf-8"), heading))

### Call 37

Command:
    grep -n 'assumed' scripts/board.py | head -5; grep -n 'def confirmed_defaults\|def open_ledger\|def reading\b\|def reading(' scripts/run_records.py
Exit: 0
Output:
    991:def reading(folder: Path, ledger: Path | None = None) -> dict:
    1335:def open_ledger(folder: Path) -> dict:
    1377:def confirmed_defaults(folder: Path) -> set[str]:

### Call 38

Command:
    grep -rn '"assumed"' scripts/*.py | head -5; sed -n 1335,1340p scripts/run_records.py
Exit: 0
Output:
    scripts/run_records.py:1014:    found = {"decision": None, "reconsider": False, "pending": [], "assumed": [],
    scripts/run_records.py:1066:            found["pending" if m.group(4) == "blocking" else "assumed"].append(item)
    scripts/run_records.py:1343:    found: dict = {"assumed": [], "blocking": [], "problems": []}
    scripts/run_records.py:1365:            found["assumed"].append(item | {"options": options, "why": why, "line": i + 1})
    scripts/run_records.py:1503:        "assumed": assumed, "cost": cost(folder), "reconsider": read["reconsider"],
    def open_ledger(folder: Path) -> dict:
        """The ledger's lines still open, as ship reads them (254): `assumed`, each unticked default
        as `{"id", "by", "text", "options", "why", "line"}` (`sub_lines()`, `line` from 1), `blocking`,
        each unticked blocking line as `{"id", "by", "text", "line"}`, and `problems`: `GARBLED_LEDGER`
        for an open box that won't read, a line for each open blocking line (ship's yes can't answer
        one), or a file that won't read. A look or finding line is never listed, open or not, nor is

### Call 39

Command:
    cat > /tmp/sdlc507/nit.py <<'PY'
    from pathlib import Path
    EDITS = {
        "tests/test_board.py": [
            ("The board reads every open change as `status` does, and a factory run's files with copies of\n"
             "`factory.py`'s parsing, pinned here. It writes nothing, and serves only a change's own files.",
             "The board reads every open change as `status` does, and a factory run's files through\n"
             "`run_records.py`, the one reader both scripts load. It writes nothing, and serves only a\n"
             "change's own files."),
            ("so the board's copy of the ledger pattern,\n    unedited,",
             "so the board, reading the ledger through\n    `run_records.py`'s pattern, unedited,"),
            ("from\n    the board's pinned copy of the paused steps.",
             "from\n    `run_records.py`'s `PAUSES`, which the board reads."),
            ("`sdlc.py`'s reading of a stop in `runs/land-step.md` is a pinned copy of the factory's,",
             "`run_records.py`'s reading of a stop in `runs/land-step.md`, the one reader,"),
        ],
        "tests/test_factory_decisions.py": [
            ("`read_ledger()`'s other keys, core's copies, and the",
             "`read_ledger()`'s other keys, `run_records.py`'s readers, and the"),
        ],
        "tests/test_factory_gate.py": [
            ("read back by the core's copy;", "read back by `run_records.py`;"),
        ],
        "tests/test_land.py": [
            ("core's copy of the factory's `Nits taken in:` reader,",
             "`sdlc.py`'s `nits_taken_in()`, its copy of the factory's `Nits taken in:` reader,"),
        ],
        "tests/test_modules.py": [
            ("the record readers core's copies are\n# pinned to",
             "the record readers `run_records.py`'s\n# copies are pinned to"),
            ("`_note_cause()` and `_take_hold()` as\n# AGENTS.md's names for core's copies.",
             "`_note_cause()` and `_take_hold()` as\n# the README's names for `sdlc.py`'s copies (507)."),
            ("writes the look answers core's copies read,",
             "writes the look answers `run_records.py` reads,"),
        ],
        "tests/test_machine.py": [
            ("the factory's `key_line()` and core's copy give", "the factory's `key_line()` and `sdlc.py`'s copy give"),
        ],
        "tests/test_records_ledger.py": [
            ("Its writers are pinned here to core's copies in `run_records.py`\nand `sdlc.py`'s hand gate",
             "Its writers are pinned here to `run_records.py`'s `ledger_line()`,\nthe one reader, and `sdlc.py`'s hand gate"),
            ("the other core's copy, under", "the other `sdlc.py`'s `_vouch()`, under"),
            ("R8: core's copy is pinned", "R8: `sdlc.py`'s writer is pinned"),
        ],
    }
    for rel, pairs in EDITS.items():
        p = Path(rel); text = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert text.count(old) == 1, (rel, old)
            text = text.replace(old, new)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print("ok")
    PY
    python3 /tmp/sdlc507/nit.py && grep -rnE "core's cop(y|ies)|the board's copy|board's pinned copy" tests/*.py; awk 'length > 100 {print FILENAME":"FNR}' tests/test_board.py tests/test_records_ledger.py tests/test_machine.py tests/test_land.py tests/test_modules.py tests/test_factory_decisions.py
Exit: 0
Output:
    ok
    tests/test_board.py:374
    tests/test_board.py:406
    tests/test_board.py:4062
    tests/test_board.py:6328
    tests/test_land.py:397
    tests/test_land.py:1311
    tests/test_land.py:2426
    tests/test_land.py:3604
    tests/test_land.py:3687
    tests/test_land.py:3909
    tests/test_modules.py:232
    tests/test_modules.py:2881
    tests/test_factory_decisions.py:176
    tests/test_factory_decisions.py:497
    tests/test_factory_decisions.py:1151
    tests/test_factory_decisions.py:1234
    tests/test_factory_decisions.py:1708
    tests/test_factory_decisions.py:2593

### Call 40

Command:
    grep -n 'line-length' pyproject.toml; sed -n 2425,2428p tests/test_land.py; sed -n 231,233p tests/test_modules.py; sed -n 2592,2594p tests/test_factory_decisions.py
Exit: 0
Output:
    28:line-length = 100
    def test_core_reads_nits_taken_in_as_the_factory_does(tmp_path) -> None:
        """230 R9: `sdlc.py`'s `nits_taken_in()`, its copy of the factory's `Nits taken in:` reader, which `inbox-commit` asks
        before it retires a nit, reads every one of the factory's cases as the factory does."""
        ids = [e["id"] for e in sdlc.parse_entries(REGISTER)]
    # 500 R5: the round's neighbours that stay in `factory.py`: the record readers `run_records.py`'s
    # copies are pinned to and the gate reads, the worktree's tree, the round's config and gate command, and the
    # two adapters.
        """274 R2: ` @ <version>` on a decided line changes nothing any reader that doesn't know
        about versions reads: the line regex, `read_ledger()`'s other keys, `run_records.py`'s readers, and the
        upgrade and move answers."""

### Call 41

Command:
    uv run --group dev ruff check tests && uv run --group dev ruff format --check tests
Exit: 0
Output:
    All checks passed!
    180 files already formatted

### Call 42

Command:
    uv run --group dev pytest -q -n 1 tests/test_feature_map.py tests/test_modules.py tests/test_factory_docs.py tests/test_skills.py tests/test_factory_seed.py tests/test_host_cases.py tests/test_nothing_local.py tests/test_records_ledger.py tests/test_machine.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 15%]
    ........................................................................ [ 20%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 62%]
    ........................................................................ [ 67%]
    ........................................................................ [ 72%]
    ........................................................................ [ 77%]
    ........................................................................ [ 83%]
    ........................................................................ [ 88%]
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    ..................                                                       [100%]
    1386 passed in 236.27s (0:03:56)

### Call 43

Command:
    sed -n 1,40p tests/test_metrics.py | grep -n 'import\|^ROOT\|retro\|metrics =\|def _load' 
Exit: 0
Output:
    8:from __future__ import annotations
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:from datetime import UTC, datetime, timedelta
    16:from pathlib import Path
    18:import pytest
    20:ROOT = Path(__file__).resolve().parents[1]
    21:_spec = importlib.util.spec_from_file_location("sdlc_metrics_test", ROOT / "scripts" / "metrics.py")
    22:metrics = importlib.util.module_from_spec(_spec)

### Call 44

Command:
    sed -n 20,40p tests/test_metrics.py; grep -n 'retro' tests/test_metrics.py | head -5; grep -rn 'spec_from_file_location.*retro' tests/*.py | head -3
Exit: 0
Output:
    SENTINEL = "words only the person typed"
    T0 = datetime(2026, 10, 1, 9, 0, tzinfo=UTC)
    CFG = {"idle_minutes": 30, "stop_allowance": 1}


    def _at(minutes: float) -> str:
        return (T0 + timedelta(minutes=minutes)).isoformat().replace("+00:00", "Z")


    def user(t: float, text: object, branch: str = BRANCH, **kw) -> dict:
        return {"type": "user", "timestamp": _at(t), "gitBranch": branch, "message": {"content": text},
                **kw}  # fmt: skip


    673:    """190 R11: the retro's WAIT asks the approval and then the rating in one dialog; the answer
    677:        cmd(0, "sdlc:retro"),
    2653:    """360 R11: one `Sdlc-Use` line per step, in the retrospective's step order then any other
    2655:    the order is a copy of `retro.WAIT_STEPS`, pinned."""
    2676:    assert metrics.USE_STEPS == sdlc.retro.WAIT_STEPS
    tests/test_retro.py:28:    spec = importlib.util.spec_from_file_location("sdlc_retro", ROOT / "scripts" / "sdlc.py")

### Call 45

Command:
    grep -n '^sdlc\b\|^    sdlc =\|sdlc = \|def _sdlc' tests/test_metrics.py | head; sed -n 2660,2680p tests/test_metrics.py
Exit: 0
Output:
            "gate": {"runs": 1, "wall": 99.5, "cpu": 640.49, "share_s": 1194.0, "slots_s": 398.0,
                     "peak_kb": 300 * 1024},
        }  # fmt: skip
        lines = metrics.use_trailers(by_step)
        assert lines == [
            "Sdlc-Use: gate runs=1 wall=100 cpu=640 share=1194 slots=398 peak_mb=300",
            "Sdlc-Use: agent runs=2 wall=1200 cpu=241 share=3601 slots=1200 peak_mb=512",
            "Sdlc-Use: odd-step runs=1 wall=1 cpu=0 share=1 slots=1 peak_mb=2",
        ], lines
        back = metrics.parse_trailers("\n".join(lines))["use"]
        assert back["gate"] == {"runs": 1, "wall": 100, "cpu": 640, "share": 1194, "slots": 398,
                                "peak_mb": 300}  # fmt: skip
        assert set(back) == {"gate", "agent", "odd-step"}
        assert metrics.use_trailers({}) == []
        sdlc = _sdlc_module("sdlc_use_order")
        assert metrics.USE_STEPS == sdlc.retro.WAIT_STEPS


    @pytest.mark.portable
    def test_use_trailer_leaves_unknown_peak_out() -> None:

### Call 46

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts 2>&1 | grep -E '^E |passed|failed' | head
Exit: 0
Output:
    E           AssertionError:  the five fields every split has had
    E           assert [] == ['checks', 'a...slot', 'rest']
    E
    E             Right contains 5 more items, first extra item: 'checks'
    E             Use -v to get more diff
    1 failed, 1 passed in 0.33s

### Call 47

Command:
    grep -n 'carries the five fields every split has had\|the five every idle split has had' docs/REFERENCE.md; sed -n 2710,2712p docs/REFERENCE.md; sed -n 2730,2732p docs/REFERENCE.md
Exit: 0
Output:
    2711:carries the five fields every split has had (`process.lead.ready_causes`); `wait_gate` came
    2731:over the changes whose line carries the five every idle split has had (`process.lead.idle_causes`),
    of 0. The retrospective gives each cause's share of `ready_wait` over the changes whose line
    carries the five fields every split has had (`process.lead.ready_causes`); `wait_gate` came
    later, and `wait_pool` and `wait_memory` later still, so each of their shares is taken only over
    `Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
    over the changes whose line carries the five every idle split has had (`process.lead.idle_causes`),
    `idle_pool`'s and `idle_memory`'s over the lines that carry them, and the report names them after

### Call 48

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.20s

### Call 49

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts 2>&1 | grep -E '^E  |^tests.*Error|passed|failed' | head -4
Exit: 75
Output:
    507-docs-point-at-the-code: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 50

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts 2>&1 | grep -E '^E  |^tests.*Error|passed|failed|slots' | head -4
Exit: 0
Output:
    E       AssertionError: `build`, `gate`, `check`, `precheck`, `accept`, `agent`
    E       assert ['build', 'ga...ept', 'agent'] == ['gate', 'bui...ept', 'agent']
    E
    E         At index 0 diff: 'build' != 'gate'

### Call 51

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts 2>&1 | grep -E '^E  |passed|failed|slots' | head -4
Exit: 0
Output:
    E       AssertionError: , written by `land --close` from the passing gate that covered the change: `full` (`check` ran on its own stacked commit), `reused` (its round gate passed on the tree that lands, and nothing ran), `rest` (`commands.l
    E       assert ['full', 'reu...ains', 'none'] == ['full', 'reu...rain', 'none']
    E
    E         At index 3 diff: 'trains' != 'train'

### Call 52

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts 2>&1 | grep -E '^E  |passed|failed|slots' | head -4
Exit: 0
Output:
    E       AssertionError: queued=<m> idle=<m> agents=<m> ready_wait=<m> landing=<m>
    E       assert ['queued', 'i...t', 'landing'] == ['queued', 'a...t', 'landing']
    E
    E         At index 1 diff: 'idle' != 'agents'

### Call 53

Command:
    git diff --stat docs/REFERENCE.md && uv run --group dev pytest -q -p no:xdist tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts
Exit: 0
Output:
     docs/REFERENCE.md | 10 ++++++----
     1 file changed, 6 insertions(+), 4 deletions(-)
    ..                                                                       [100%]
    2 passed in 0.10s

### Call 54

Command:
    sed -n 1,40p tests/test_factory_docs.py | grep -n '^import\|^from\|^factory\|^ROOT'; uv run --group dev pytest -q -p no:xdist tests/test_factory_docs.py::test_the_readme_names_every_run_record 2>&1 | grep -E '^E  |passed|failed|slots' | head -4
Exit: 0
Output:
    8:from __future__ import annotations
    10:from pathlib import Path
    12:import pytest
    13:from factory_helpers import (
    E       NameError: name 're' is not defined. Did you forget to import 're'
    1 failed in 0.11s

### Call 55

Command:
    sed -n 8,12p tests/test_factory_docs.py
Exit: 0
Output:
    from __future__ import annotations

    from pathlib import Path

    import pytest

### Call 56

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_docs.py::test_the_readme_names_every_run_record 2>&1 | grep -E '^E  |passed|failed|slots' | head -4
Exit: 0
Output:
    E       AssertionError: the README's tree leaves out ['AUTOPILOT_NOTES (runs/autopilot.md)', 'HAND_GATE (build/gate.md)', 'LAND_ACCEPT (build/land-accept.md)', 'LAND_STEP (runs/land-step.md)', 'LAND_TIMES (runs/land-times.jsonl)', 'LAND_TRA
    E       assert not ['AUTOPILOT_NOTES (runs/autopilot.md)', 'HAND_GATE (build/gate.md)', 'LAND_ACCEPT (build/land-accept.md)', 'LAND_STEP (runs/land-step.md)', 'LAND_TIMES (runs/land-times.jsonl)', 'LAND_TRAIN (runs/land-train.md)', ...]
    1 failed in 0.10s

### Call 57

Command:
    for n in AUTOPILOT_NOTES HAND_GATE LAND_ACCEPT LAND_STEP LAND_TIMES LAND_TRAIN MACHINE_USE MACHINE_WAITS MENDED MEND_CAUSES READY_WAITS; do ln=$(grep -n "^$n = " scripts/run_records.py | cut -d: -f1); echo "=== $n"; sed -n "$((ln-6)),${ln}p" scripts/run_records.py | grep -E '^#|^[A-Z_]+ = ' ; done
Exit: 0
Output:
    # requirement's.
    REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    # The mends `agent` filed: `<role> <round>` for a build's, `<role> land-<n>` for a landing's.
    MENDED = Path("runs") / "mended"
    === MEND_CAUSES
    # The person's words for a revised spec draft, in `decisions.md`: `R<k>` ids of their own, never a
    # requirement's.
    REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    # The mends `agent` filed: `<role> <round>` for a build's, `<role> land-<n>` for a landing's.
    MENDED = Path("runs") / "mended"
    # Each mend's cause (290): its `MENDED` line, a space, then its causes `,`-joined.
    MEND_CAUSES = Path("runs") / "mend-causes"
    === READY_WAITS
    WAITS_RE = re.compile(r"^WAITS: (.+?)\s*$")
    # Each landing step's time, a row as the next step replaces it (`_record_land()`), amended into the
    # change's commit with the rest of its records: what the board's typical landing times read.
    LAND_TIMES = Path("runs") / "land-times.jsonl"
    # What a ready change waited on, for close's split of `ready_wait` (308): `precheck`'s rows in the
    # change's folder, and every train's span in the git common dir.
    READY_WAITS = Path("runs") / "ready-waits.jsonl"

### Call 58

Command:
    awk 'length > 100 {print FILENAME":"FNR": "length}' plugins/factory/README.md | head; uv run --group dev pytest -q -p no:xdist tests/test_factory_docs.py 2>&1 | tail -2
Exit: 0
Output:
    plugins/factory/README.md:66: 109
    plugins/factory/README.md:85: 113
    plugins/factory/README.md:125: 159
    plugins/factory/README.md:126: 101
    plugins/factory/README.md:127: 104
    plugins/factory/README.md:129: 103
    plugins/factory/README.md:207: 111
    plugins/factory/README.md:209: 120
    plugins/factory/README.md:220: 106
    plugins/factory/README.md:256: 129
    .....................................                                    [100%]
    37 passed in 3.12s

### Call 59

Command:
    python3 - <<'PY'
    import re
    from pathlib import Path
    code = "\n".join(p.read_text(encoding="utf-8") for d in ("scripts", "plugins/factory/scripts") for p in Path(d).rglob("*.py"))
    SPAN = re.compile(r"`((?:[a-z_]+\.)?[A-Z][A-Z0-9]*_[A-Z0-9_]*)`")
    for doc in ("AGENTS.md", "docs/REFERENCE.md", "plugins/factory/README.md"):
        spans = sorted(set(SPAN.findall(Path(doc).read_text(encoding="utf-8"))))
        bad = []
        for s in spans:
            mod, _, name = s.rpartition(".")
            if not re.search(rf"(?<![\w]){re.escape(name)}(?![\w])", code):
                bad.append(s); continue
            if mod:
                files = [p for d in ("scripts","plugins/factory/scripts") for p in Path(d).rglob(f"{mod}.py")]
                if not files or not any(re.search(rf"(?<![\w.]){re.escape(name)}\s*[:=]", f.read_text(encoding="utf-8"), re.M) for f in files):
                    bad.append(s + " (module)")
        print(doc, len(spans), bad)
    PY
Exit: 0
Output:
    AGENTS.md 32 ['READS_CONFIG']
    docs/REFERENCE.md 13 []
    plugins/factory/README.md 30 []

### Call 60

Command:
    grep -rn '^READS_CONFIG' tests/ | head -2
Exit: 0
Output:
    tests/test_skills.py:93:READS_CONFIG = {

### Call 61

Command:
    grep -n '`metrics.READY_CAUSES`\|READY_CAUSES' docs/REFERENCE.md plugins/factory/README.md AGENTS.md | head -3; grep -n '`[a-z_]*\.[A-Z][A-Z_]*`' docs/REFERENCE.md plugins/factory/README.md AGENTS.md | head -5
Exit: 0
Output:
    (Bash completed with no output)

### Call 62

Command:
    grep -no '`[a-z_]*\.\?[A-Z][A-Z0-9]*_[A-Z0-9_]*`' docs/REFERENCE.md | head -13
Exit: 0
Output:
    350:`VIRTUAL_ENV`
    354:`VIRTUAL_ENV`
    354:`VIRTUAL_ENV`
    361:`SDLC_CPUS`
    372:`CLAUDE_CODE_SHELL_PREFIX`
    376:`CLAUDE_CODE_SHELL_PREFIX`
    398:`SDLC_CPUS`
    403:`SDLC_CPUS`
    411:`SDLC_CPUS`
    432:`SLOT_WAIT`
    514:`SDLC_CHANGED`
    514:`SDLC_FORK`
    523:`SDLC_CHANGED`

### Call 63

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_feature_map.py::test_agents_md_architecture_stays_a_map
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.48s

### Call 64

Command:
    sed -n 432p docs/REFERENCE.md
Exit: 0
Output:
    `SLOT_WAIT` (an hour): past it a build round's gate parks the change on `memory` (held by `other

### Call 65

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does 2>&1 | grep -E '^E  |passed|failed|slots' | head -3
Exit: 0
Output:
    E       AssertionError: no script spells ['docs/REFERENCE.md: `SLOT_WAITS`']
    E       assert not ['docs/REFERENCE.md: `SLOT_WAITS`']
    1 failed in 1.46s

### Call 66

Command:
    git diff --stat docs/REFERENCE.md && uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does
Exit: 0
Output:
     docs/REFERENCE.md | 10 ++++++----
     1 file changed, 6 insertions(+), 4 deletions(-)
    .                                                                        [100%]
    1 passed in 1.58s

### Call 67

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_skills.py::test_no_doc_says_any_default_escalates 2>&1 | grep -E '^E  |passed|failed|slots' | head -3
Exit: 0
Output:
    E       assert 'a READY decision that leaves an open default it may not carry to the landing' in "`scripts/factory.py` does what isn't left to a model: which change a session is in and whether its stage allows the s...skill folders' names a
    1 failed in 0.14s

### Call 68

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_skills.py::test_no_doc_says_any_default_escalates
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.10s

### Call 69

Command:
    cat >> .sdlc/work/507-docs-point-at-the-code/checks.md <<'EOF'

    ## The pins on the map still exist

    R5: each test that pinned a phrase of the factory paragraph is still defined, moved to where its
    text lives or left on the map, never deleted; only a revert that drops one could fail it.

    ```sh
    for t in test_seed_commands_are_documented test_no_doc_says_any_default_escalates test_land_runs_the_train_unattended test_the_docs_name_the_landing_probe test_the_docs_point_to_the_evidence_module test_the_docs_point_to_the_parking_module test_the_docs_point_to_the_holding_module test_the_docs_point_to_the_machine_pool_module test_agents_md_names_every_state_write test_the_readme_names_cores_reads_of_the_factory; do grep -rq "def $t(" tests || { echo "missing: $t"; exit 1; }; done
    ```

    ## The invariants and the import are unchanged

    R6: `AGENTS.md` from `## Invariants the tests enforce` to its end, and `.claude/CLAUDE.md`, are the
    base branch's byte for byte; only an edit of the policy or the import could fail it.

    ```sh
    base="$(git merge-base HEAD main)" && git show "$base:AGENTS.md" | sed -n '/^## Invariants the tests enforce$/,$p' > "${TMPDIR:-/tmp}/sdlc507-base-invariants" && sed -n '/^## Invariants the tests enforce$/,$p' AGENTS.md | cmp -s - "${TMPDIR:-/tmp}/sdlc507-base-invariants" && rm -f "${TMPDIR:-/tmp}/sdlc507-base-invariants" && git diff --quiet "$base" -- .claude/CLAUDE.md
    ```

    ## No test calls a moved name a copy

    R11 (nit 2026-12-20-40): no test's prose calls a name "core's copy" or "the board's copy" now that
    `run_records.py` is the one reader, and the board's tests say they read through it; only a revert
    of the rewording could fail it.

    ```sh
    ! grep -rnE "core's copy|core's copies|the board's copy|board's pinned copy" tests/*.py && head -5 tests/test_board.py | grep -q "run_records.py"
    ```

    ## Only docstrings change in the scripts

    R12: every `.py` file the change touches outside `tests/` parses to the same tree on the base
    branch and here once docstrings are taken out; only an edit of code could fail it.

    ```sh
    python3 - "$(git merge-base HEAD main)" <<'PY'
    import ast, subprocess, sys

    def stripped(text):
        tree = ast.parse(text)
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                body = node.body
                if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
                    node.body = body[1:] or [ast.Pass()]
        return ast.dump(tree)

    base = sys.argv[1]
    names = subprocess.run(["git", "diff", "--name-only", base, "--", "*.py"], capture_output=True,
                           text=True, check=True, encoding="utf-8").stdout.split()
    names += subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "--", "*.py"],
                            capture_output=True, text=True, check=True, encoding="utf-8").stdout.split()
    changed = []
    for name in sorted(set(n for n in names if not n.startswith("tests/"))):
        old = subprocess.run(["git", "show", f"{base}:{name}"], capture_output=True, text=True,
                             encoding="utf-8")
        new = open(name, encoding="utf-8").read() if __import__("os").path.exists(name) else None
        if old.returncode != 0 or new is None or stripped(old.stdout) != stripped(new):
            changed.append(name)
    for name in changed:
        print(f"code changed: {name}")
    sys.exit(1 if changed else 0)
    PY
    ```
    EOF
    for s in "The pins on the map still exist" "The invariants and the import are unchanged" "No test calls a moved name a copy" "Only docstrings change in the scripts" "Every name the factory paragraph held is still said"; do printf '%s: ' "$s"; python3 /tmp/sdlc507/run_check.py "$s" >/dev/null; echo $?; done; git status --short
Exit: 0
Output:
    The invariants and the import are unchanged: 0
    No test calls a moved name a copy: 0
    Only docstrings change in the scripts: 0
    Every name the factory paragraph held is still said: 0
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_gate.py
     M tests/test_feature_map.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_records_ledger.py
     M tests/test_skills.py
    ?? .sdlc/work/507-docs-point-at-the-code/

### Call 70

Command:
    python3 /tmp/sdlc507/run_check.py "Every name the factory paragraph held is still said"
Exit: 1
Output:
    not said anywhere: `Agent(Explore, Plan)`
    262 of 263 spans found

### Call 71

Command:
    uv run --quiet --script scripts/sdlc.py accept 507
Exit: 0
Output:
          "command": "! grep -rnE \"core's copy|core's copies|the board's copy|board's pinned copy\" tests/*.py && head -5 tests/test_board.py | grep -q \"run_records.py\"",
          "exit": 0,
          "passed": true,
          "seconds": 0.2,
          "left": [],
          "output": ""
        },
        {
          "name": "Only docstrings change in the scripts",
          "command": "python3 - \"$(git merge-base HEAD main)\" <<'PY'\nimport ast, subprocess, sys\n\ndef stripped(text):\n    tree = ast.parse(text)\n    for node in ast.walk(tree):\n        if isinstance(node, (ast.Module, ast.ClassDef, ast.
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 72

Command:
    awk '/^## Architecture$/{a=1} /^## Invariants the tests enforce$/{a=0} a' AGENTS.md | wc -l; git grep -n "factory paragraph" -- docs README.md plugins/factory/README.md AGENTS.md | head
Exit: 0
Output:
         354

### Call 73

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 507
Exit: 1
Output:
       --> tests/test_factory_docs.py:333:14
        |
    332 |     paths = [m.group(1) for m in re.finditer(r"^  (\S+)", tree, re.M)]
        -     named = [re.compile("".join(".+" if part.startswith("<") else re.escape(part)
        -                                 for part in re.split(r"(<[^>]+>)", p) if part))  # fmt: skip
        -              for p in paths]
    333 +     named = [
    334 +         re.compile(
    335 +             "".join(
    336 +                 ".+" if part.startswith("<") else re.escape(part)
    337 +                 for part in re.split(r"(<[^>]+>)", p)
    338 +                 if part
    339 +             )
    340 +         )  # fmt: skip
    341 +         for p in paths
    342 +     ]
    343 |     records = {
        |

    1 file would be reformatted, 433 files already formatted

### Call 74

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check . && uv run --group dev pytest -q -p no:xdist tests/test_factory_docs.py::test_the_readme_names_every_run_record
Exit: 0
Output:
    435 files already formatted
    All checks passed!
    .                                                                        [100%]
    1 passed in 0.09s

### Call 75

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 507
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/507-docs-point-at-the-code/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 76

Command:
    git grep -n -l "patch_round.py" -- docs README.md plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    AGENTS.md
    docs/CONTRIBUTING.md
    plugins/factory/README.md

### Call 77

Command:
    ! git grep -n -E "five fields every split|the five every idle split" -- docs plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

