# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ee7ffca-570d-4cf9-ada5-2427b31a651e
Task: review

### Call 1

Command:
    cd .sdlc/work/360-measure-step-cores && ls -R . && cat intent.md spec.md checks.md decisions.md && cat build/round-2.gate.md && cat notes.md
Exit: 1
Output:
    1. The change's `runs/machine-use.jsonl` holds one row for each gate, each `check` and each agent session, with plausible `cpu`/`wall` (for example, a gate using several cores and an agent session under one).
    2. Its `Close` commit carries `Sdlc-Use` lines.
    3. `/sdlc:retro` shows `pipeline.use` by step.

    This check is a paid run, so it is the person's and not a requirement's.

    ## Boundaries

    - **Always:** record a use row for every heavy step that has a change folder and ran on a platform with the accounting. Keep the kinds apart. State that `cpu` is a lower bound and `peak` is the largest single process's.
    - **Ask first:** any change to a weight, the share, the queue's order or admission, which is 2026-12-13-21's. Any per-command split of an agent session, which is 2026-12-13-20's. Measuring the hand gate.
    - **Never:** add a wait, a lock or a dependency to a step. Refuse or fail a step because measuring failed. Read a use row as a verdict. Write from the board, `status` or the retrospective. Change an existing `Sdlc-*` line.

    cat: checks.md: No such file or directory
    # Decisions

    - [ ] D1 (builder round 1, default): Write a use row only into a `runs/` folder the change already has, never creating one, so a `factory.py check` on a change built by hand writes nothing. Going ahead with this unless told otherwise.
      - OPTION: only into an existing `runs/` — keeps 155 R5 and 222 R14 and core's factory mark; a `check` on a hand change goes unmeasured
      - OPTION: always create `runs/` — every `check` is measured; a hand change then reads as a factory run, and the hand gate refuses it
      - OPTION: change core to mark a factory run by `decision.md` instead — measures everything; touches the hand gate, the board and `status`, which is out of this change's scope
      - WHY: R1 measures the factory's steps, and every factory step already has `runs/` by then; creating it would break the hand path that 155 R5 pins

### Call 2

Command:
    echo $SDLC_CPUS; git status --short; git log --oneline | head -5; cat .sdlc/work/360-measure-step-cores/reviews/round-1/behaviour.md
Exit: 0
Output:
    The end-to-end path does what the spec says for the steps I could run without a paid call. I found no failure.

    ## Notes

    - **checks.md:** the change has none, so there is no check to predict.
    - **End-to-end run:** I used a scratch repo in `/tmp` with a CPU-burning `[commands] check`, on macOS. My session sets `SDLC_MACHINE_HELD`, so I unset it for the run.
      - A `factory.py check` in a change with no `runs/` wrote no row. This is D1's default, still open in `decisions.md`.
      - With `runs/` present, `check` and a round's `gate` each added one row to `runs/machine-use.jsonl`. Each row had a non-zero `wall`, a `cpu` near 1 core, and `share`, `weight`, `nested`, `pool` and `peak_kb`.
      - After `sdlc.py ship` and `close`, the `Close` commit carried one `Sdlc-Use` line each for `gate` and `check`, in that order.
      - `sdlc.py retro` gave `pipeline.use` by step (cores, share, slots, ratio, `peak_mb`, `changes`, `n`), and per-change figures with `--metrics`.
      - The script's first `gate` exits 1 on purpose-independent grounds: no builder report existed yet. The second, with a report, passed.
    - **Not run end to end:** `gate --land`, `gate --land --build`, `accept`, `precheck` and an `agent` session (a paid model call). For these I rely on the change's tests and on the gate record `build/round-1.gate.md`, which is green. That rec
    - **Landing and the new file:** from reading `landing.py`, `_amend_record()` takes everything dirty in the change's folder into the commit, so rows written during a landing shouldn't block the close. I did not run a train.
    - **Stale wording, not a failure:** `factory.py`'s module docstring (about line 77) and `cmd_check()`'s docstring still say `check` "writes nothing". In a change with a `runs/` folder it now appends a use row.

    ## Evidence

    $ env -u SDLC_MACHINE_HELD -u SDLC_CPUS sh /tmp/use360.mEtKBp/e2e.sh "$PWD" /tmp/use360.mEtKBp
    $ git status --short

### Call 3

Command:
    cd .sdlc/work/360-measure-step-cores && cat spec.md | sed -n 1,200p
Exit: 0
Output:
    uv run --group dev pytest -q -m portable
    ```

    What a healthy result looks like:
    - `./check.sh` is green: ruff clean, formatting clean, every test passing, and `claude plugin validate --strict` OK.
    - The named suites pass, including each requirement's test listed above.
    - The `portable` run passes R5's test.

    The person's check, after landing: run a real factory build and landing on a machine that has the accounting (macOS or Linux). Then confirm:
    1. The change's `runs/machine-use.jsonl` holds one row for each gate, each `check` and each agent session, with plausible `cpu`/`wall` (for example, a gate using several cores and an agent session under one).
    2. Its `Close` commit carries `Sdlc-Use` lines.
    3. `/sdlc:retro` shows `pipeline.use` by step.

    This check is a paid run, so it is the person's and not a requirement's.

    ## Boundaries

    - **Always:** record a use row for every heavy step that has a change folder and ran on a platform with the accounting. Keep the kinds apart. State that `cpu` is a lower bound and `peak` is the largest single process's.
    - **Ask first:** any change to a weight, the share, the queue's order or admission, which is 2026-12-13-21's. Any per-command split of an agent session, which is 2026-12-13-20's. Measuring the hand gate.
    - **Never:** add a wait, a lock or a dependency to a step. Refuse or fail a step because measuring failed. Read a use row as a verdict. Write from the board, `status` or the retrospective. Change an existing `Sdlc-*` line.

### Call 4

Command:
    cd .sdlc/work/360-measure-step-cores && cat notes.md build/round-2.md build/round-2.gate.md build/round-2.files; ls /tmp/use360* 2>/dev/null | head
Exit: 0
Output:
        ✔ Validation passed
    91a3e51d49e2077a812a566528da772790f0b63b167f9aa4c40840a950b000d0  docs/FEATURES.md
    db76ff79b6c65d95c851c49a1960e7f52aa2957f0ddf5fc88a905350ef2a21ec  docs/REFERENCE.md
    aed9d29653dca8d927b1939d7321eb6bd8fcf362bcf19d4e9c1bc23f248db784  plugins/factory/README.md
    52c61b92813b5ec9f51d88cc81cdab881a978f754057e117e6e0a160612eb160  plugins/factory/scripts/factory.py
    4ca6d2ab6e766295acabd52b88202249f2b56c9d78360de8bc8dd07c7b0df3a6  scripts/closing.py
    33d23584d85831e1b431374dd30b538078dd4dcfb5053448ee29b07ce7308e97  scripts/factory_records.py
    da5157c1979bf1e36303d8ced75cff40ec462bb33e4478d722c8300f055018c9  scripts/metrics.py
    17ffb3037df9def222d165c01145e425b5cc5991c79d44252f3552c110b94e1f  scripts/retro.py
    603198b1a8f9f9e5cf2c5518da8464eaee2b39e746a2a6750c15c239a75e8350  tests/test_machine.py
    14522d8f91d17bc30bbd89902a46915609afd103729d1747bb9f7484e558c93b  tests/test_metrics.py
    ebee9d8c8c318fc1f68258e1c7787aa65e6d52427509d2ef2610ce3ba76dc68b  tests/test_modules.py
    c3e51e444ec3ce11a26bb133fe96f8c62208bbce17920f665accccb2d70b18bf  tests/test_retro.py
    close.txt
    e2e.sh
    gate.json
    host
    new.json
    retro.json

### Call 5

Command:
    git diff plugins/factory/scripts/factory.py plugins/factory/README.md docs/REFERENCE.md tests/test_machine.py
Exit: 0
Output:
    +    return write
    +
    +
    +def test_a_landing_build_is_its_own_step(tmp_path, capfd, monkeypatch) -> None:
    +    """360 R7: `gate --land --build` names its rows `build`, its wait's and its use's; the
    +    retrospective names `build` right after `gate`."""
    +    root = _burning_change(tmp_path, monkeypatch, "land-build")
    +    folder = root / ".sdlc" / "work" / NAME
    +    with _busy_for(root, 6, 0.6):
    +        STEPS["land-build"](root)
    +    capfd.readouterr()
    +    assert [r["step"] for r in _rows(folder)] == ["build"]
    +    assert [r["step"] for r in _use_rows(folder)] == ["build"]
    +    assert SDLC.retro.WAIT_STEPS[:2] == ("gate", "build")
    +
    +
    +@pytest.mark.portable
    +def test_resolve_records_hold_machine_use() -> None:
    +    """360 R8: a use row written mid-rebase is staged by `resolve --continue`."""
    +    assert factory.MACHINE_USE in factory.RESOLVE_RECORDS

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores && mktemp -d /tmp/use360r2.XXXXXX
Exit: 0
Output:
    /tmp/use360r2.rAJpag

### Call 7

Command:
    env -u SDLC_MACHINE_HELD -u SDLC_CPUS sh /tmp/use360.mEtKBp/e2e.sh "$PWD" /tmp/use360r2.rAJpag
Exit: 0
Output:
       "ratio": 0.14,
       "peak_mb": 10,
       "changes": 1,
       "n": 1
      },
      "check": {
       "runs": 1,
       "cores": 0.97,
       "share": 7.0,
       "slots": 7.0,
       "ratio": 0.14,
       "peak_mb": 9,
       "changes": 1,
       "n": 1
      }
     },
     "changes": 1,
     "n": 1
    }
    [{'check': {'runs': 1, 'cores': 0.97, 'share': 7.0, 'slots': 7.0, 'ratio': 0.14, 'peak_mb': 9}, 'gate': {'runs': 1, 'cores': 0.98, 'share': 7.0, 'slots': 7.0, 'ratio': 0.14, 'peak_mb': 10}}]

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py::test_no_accounting_writes_no_row_and_the_step_runs tests/test_machine.py::test_a_step_that_raises_is_still_measured tests/test_machine.py::test_measuring_never_changes_a_step
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 24.84s

### Call 9

Command:
    uv run --group dev python -c "import sys, pytest; sys.modules['resource'] = None; sys.exit(pytest.main(['-q', '-p', 'no:xdist', 'tests/test_machine.py::test_no_accounting_writes_no_row_and_the_step_runs', 'tests/test_machine.py::test_resolve_records_hold_machine_use']))"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.08s

### Call 10

Command:
    sed -n 70,85p plugins/factory/scripts/factory.py; git status --short
Exit: 0
Output:
    one change runs in its worktree, found from the main checkout when the supervisor runs there
    (`change_root()`).

    **Decisions that are a person's.** An agent that reaches a call it shouldn't make (a trade-off, a
    policy, scope) raises a `- DECISION: [blocking] ...` or `- DECISION: [default] ...` line in its
    reply. `decisions` gathers them into `decisions.md`; `verdicts` says `decide` while a blocking one
    is unanswered, and the session running the build, the only one that can talk to the person, asks
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/360-measure-step-cores/

