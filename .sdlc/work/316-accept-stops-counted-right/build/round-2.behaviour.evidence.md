# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 15eaf38f-9a07-4952-b931-e95976f73f36
Task: review

### Call 1

Command:
    cd .sdlc/work/316-accept-stops-counted-right; ls . build reviews/*; git -C ../../.. log --oneline -8
Exit: 0
Output:
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
    9557a43a Close 310-gate-faster
    d3a7487f The train reads git once per question, and the slow and drifted tests are pruned
    23e893be File 2026-12-08-19
    93faea67 File 2026-12-08-18
    431b017c Close 312-split-sdlc-py
    36c48af1 sdlc.py's self-contained jobs move into modules of their own

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/316-accept-stops-counted-right; W=.sdlc/work/316-accept-stops-counted-right; cat $W/intent.md $W/plan.md $W/build/round-2.gate.md $W/build/round-2.md $W/reviews/round-1/behaviour.md $W/reviews/round-1/verified.md; ls $W/checks.md $W/spec.md $W/decisions.md; git status --short; git log --oneline main..HEAD
Exit: 0
Output:
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept
    - KEPT: docs: C1: docs/REFERENCE.md:1668-1672: say that a train loop's or autopilot's attempt recorded before it had a `By:` line can't be told from a person's, and is counted

    ## Notes

    - I read `git diff` (tests excluded), `intent.md`, `plan.md`, the builder's report, the `accept_stops` and `pipeline` text in `docs/REFERENCE.md`, and `landing_accepts()` and its caller. I ran no tests and not the gate.
    - **Why it's kept:** `landing_accepts()` skips an attempt only when it carries one of the three `By:` lines. Before this change, `cmd_accept()` passed no `By:` line for loop runs, so older train and autopilot attempts are still counted. The
    - The same section already says how records from before a line existed are read (`Waited:`, `DEPTH:`, `unreviewed=`), and the intent asks REFERENCE.md to say which attempts count. The fix is one clause and needs no code change.
    - The clause should cover only the train loop's and autopilot's attempts. `precheck` attempts already have their own line, so the sentence shouldn't suggest older ones are miscounted.
    - `build/round-1.gate.md` opens with `GATE: PASS`. Its first attempt failed, which the builder's report puts down to `test_each_command_sits_beside_its_handler[factory]` and says it fixed. I only read the start of that file, so I haven't ta
    ls: .sdlc/work/316-accept-stops-counted-right/checks.md: No such file or directory
    ls: .sdlc/work/316-accept-stops-counted-right/decisions.md: No such file or directory
    ls: .sdlc/work/316-accept-stops-counted-right/spec.md: No such file or directory
     M docs/REFERENCE.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/factory_records.py
     M tests/test_land.py
     M tests/test_modules.py
    ?? .sdlc/work/316-accept-stops-counted-right/

### Call 3

Command:
    git diff -- docs/REFERENCE.md scripts/factory_records.py; cat .sdlc/work/316-accept-stops-counted-right/build/round-2.files | head -30
Exit: 0
Output:
    -    """How many attempts in `LAND_ACCEPT`'s `text` the landing ran, each a stop for the person:
    +    """How many attempts in `LAND_ACCEPT`'s `text` a person ran, each a stop for the person:
         every `## Attempt` section but those carrying `PRECHECK_BY` (308), which the build's `precheck`
    -    ran, or held, with no one asked. The output under an attempt is indented, so a line of it never
    -    reads as the marker."""
    +    ran, or held, with no one asked, and `TRAIN_BY` or `AUTOPILOT_BY` (316), which a loop ran
    +    unasked. The output under an attempt is indented, so a line of it never reads as a marker."""
    +    unasked = {PRECHECK_BY, TRAIN_BY, AUTOPILOT_BY}
         sections = re.split(r"(?m)^## Attempt ", text)[1:]
    -    return sum(1 for s in sections if PRECHECK_BY not in s.splitlines())
    +    return sum(1 for s in sections if not unasked & set(s.splitlines()))


     def ready_waits(text: str) -> dict[str, list[tuple[datetime, datetime]]]:
    676b1f225f7ce1c04aa90d46c1ed63dacf141e5888c2584edc0d8aad12651a5a  docs/REFERENCE.md
    2e8a4b89faec1c39f723190329c898952f0355c5eb93b5d5c6cf40840024cd56  plugins/factory/scripts/factory.py
    3319347775bb97268b11405d2e1c01c7814fca72d7201f93047553ab21a674c8  plugins/factory/scripts/landing.py
    ae6e88cb3272cf8417394d805537e8b0ba078c88d5d9b52d66371657d82875b2  scripts/factory_records.py
    c6f84eb4ba0cab12987e6267f2411cdf2ccfee92625d5ac76d07570c5952d7ef  tests/test_land.py
    8c65465b2b988c808d1908c68d1b92b4f7c2da165f3457f724dbebb8da25abd1  tests/test_modules.py

### Call 4

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python -c "
    import importlib.util
    s = importlib.util.spec_from_file_location('fr', 'scripts/factory_records.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    old = '## Attempt 1\n\nVerdict: PASS\n'
    marked = ''.join(f'## Attempt {n}\n\n{by}\nVerdict: PASS\n\n' for n, by in enumerate(['By: precheck', 'By: train', 'By: autopilot'], 2))
    print('unmarked', m.landing_accepts(old))
    print('marked', m.landing_accepts(marked))
    print('both', m.landing_accepts(old + '\n' + marked))
    "
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unmarked 1
    marked 0
    both 1

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 60.85s (0:01:00)

