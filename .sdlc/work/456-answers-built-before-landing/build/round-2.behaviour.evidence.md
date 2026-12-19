# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8e7c8ca6-48db-4ab8-a633-cae38031acf5
Task: review

### Call 1

Command:
    cd .sdlc/work/456-answers-built-before-landing && ls . build reviews/* 2>/dev/null; cat spec.md | head -120
Exit: 0
Output:
      The change's own `factory.toml` is never read for it. Check: `tests/test_patch_round.py::test_a_review_is_due_on_a_sensitive_path_or_past_the_base_branchs_size`, which includes a change that raises its own limit.

    R14. `factory.py patch-verdicts <NNN> [--record]` names the round's next step, one of `PATCH_STEPS`: `build`, `gate`, `fix`, `review`, `mend`, `done` or `stop`.
    - **`done`** needs all of these: the report reads and its `## Evidence` holds (`evidence_problems()`); the gate's newest attempt is a vouched PASS; and, when a review is due, every reviewer's verdict is PASS.
    - **A `CHANGES` verdict** stops the round, with its change lines as the next round's `kept`. No arbiter runs.
    - **Other stops** are an unreadable reply after its one mend, an agent's edit of `decisions.md` or `spec.md` (`edit_problems()`), an unvouched record, and a third red gate.

      With `--record`, it writes `build/patch-<k>.done.md`, with a snapshot `build/patch-<k>.snapshot`, or `build/patch-<k>.stop.md` holding `WHY:`. Both are vouched. `PATCH_STEPS` are each a row of the factory README's patch table. Checks:
    - `tests/test_patch_round.py::test_patch_verdicts_walks_a_round_to_done_and_to_each_stop`
    - the table pinned by `tests/test_patch_round.py::test_every_patch_step_has_a_readme_row`

    R15. Once a patch round is `done`, `ask --answered`, `status` and the board read each answer its report says `BUILT` for as built. An answer it was sent but did not say `BUILT` for stays unbuilt. Check: `tests/test_patch_round.py::test_a_do

    R16. A whole patch round, through `done` or a stop, leaves `decision.md`, `spec.md`, the intent's `stage:` line and every archived `decision-<n>.md` byte-for-byte as they were. It starts no approver session. Check: `tests/test_patch_round.p

    R17. `land_unreviewed()` reads the newer of two snapshots: the newest complete build round's, and the newest `done` patch round's when that round was reviewed. A `done` patch round with no review leaves its paths in the `unreviewed` signal.

    R18. For a change a train put back, which keeps its landing commit, `land` amends a `done` patch round's paths into that commit with `_amend_record(also=…)`. The commit message gets a paragraph `Patched (patch-<k>): <ids, kept lines, or the

    **The landing never edits code**

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/456-answers-built-before-landing && grep -n "test_an_unbuilt_answer_is_a_signal" -r tests .sdlc/work/456-answers-built-before-landing/spec.md | head; grep -n "def unbuilt_signals" -A60 plugins/factory/scripts/landing.py | head -100; cat .sdlc/work/456-answers-built-before-landing/build/round-2.gate.md | head -20; git status --short | head
Exit: 0
Output:
    Seconds: 463.2
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/decided.md
     D plugins/factory/prompts/land-fix.md
     M plugins/factory/prompts/land-review.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py

### Call 3

Command:
    sed -n 5940,6080p tests/test_land.py
Exit: 0
Output:
        the call's overrides over it; a `keep` read made twice under one memo still runs once."""
        env_dir = str(tmp_path / "plugin-env")
        own = str(Path(env_dir) / "bin")
        monkeypatch.setattr(factory.sys, "prefix", env_dir)
        monkeypatch.setattr(factory.sys, "base_prefix", str(tmp_path / "base"))
        monkeypatch.setenv("PATH", os.pathsep.join([own, str(Path("/usr/bin"))]))
        monkeypatch.setenv("VIRTUAL_ENV", env_dir)
        seen: list[tuple[list[str], object]] = []

        def run(argv, **kwargs):
            seen.append((argv, kwargs.get("env")))
            return subprocess.CompletedProcess(argv, 0, b"" if "encoding" not in kwargs else "x\n", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        plain = factory.git_env()
        assert own not in plain["PATH"].split(os.pathsep) and "VIRTUAL_ENV" not in plain
        factory._git(tmp_path, "status")
        with factory.git_memo():
            factory._git(tmp_path, "rev-parse", "HEAD")
            factory._git(tmp_path, "rev-parse", "HEAD")

### Call 4

Command:
    cat .sdlc/work/456-answers-built-before-landing/checks.md
Exit: 0
Output:
    ```sh
    test ! -e plugins/factory/prompts/land-fix.md && cat plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py scripts/factory_records.py scripts/board.py plugins/factory/skills/land/SKILL.md
    ```

    ## AGENTS.md names the patch round

    R23: the map's autopilot sentence says autopilot never opens or steps a patch round; only a revert would drop the clause.

    ```sh
    grep -qF 'steps a patch round (`NO_PATCH_AUTOPILOT`)' AGENTS.md
    ```

    ## The skills and docs name the patch round

    R24: the build skill runs the round, the land skill asks for no code and sends a kept change back to it, decide's `rebuild` names it for a READY too, and the factory README and REFERENCE.md say so; each line only a revert would remove.

    ```sh
    grep -q '^## A patch round' plugins/factory/skills/build/SKILL.md && grep -q 'factory.py patch-verdicts <NNN> --record' plugins/factory/skills/build/SKILL.md && grep -q 'it never asks for' plugins/factory/skills/land/SKILL.md && grep -q 'wh
    ```

### Call 5

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_patch_round.py 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 9.22s

### Call 6

Command:
    ls plugins/factory/prompts/ | head -30; rg -c "unbuilt_row|unbuilt_hover" scripts/board.html; rg -c "NO_PATCH_AUTOPILOT" AGENTS.md; rg -c "^## A patch round|^### The patch round|never edits code" plugins/factory/skills/build/SKILL.md plugins/factory/README.md
Exit: 0
Output:
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-review.md
    mend.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md
    3
    1
    plugins/factory/README.md:2
    plugins/factory/skills/build/SKILL.md:1

