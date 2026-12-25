# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f7a2b2ba-15e2-4f4d-9df5-29e2414207c0
Task: land-review

### Call 1

Command:
    ls .sdlc/work/564-bisect-by-failing-tests .sdlc/work/564-bisect-by-failing-tests/build; cat .sdlc/work/564-bisect-by-failing-tests/intent.md; git diff 2040b4821d5da353614ed4e7a336fccf71c0bf56...HEAD --stat
Exit: 0
Output:
     plugins/factory/README.md                          |   23 +-
     plugins/factory/scripts/factory.py                 |   44 +-
     plugins/factory/scripts/landing.py                 |   11 +-
     plugins/factory/scripts/train.py                   |   99 +-
     plugins/factory/skills/land/SKILL.md               |   20 +-
     scripts/retro.py                                   |    8 +-
     scripts/run_records.py                             |    6 +-
     scripts/sdlc.py                                    |    4 +
     tests/conftest.py                                  |   39 +-
     tests/failed_gate.py                               |   87 +
     tests/test_config_resolution.py                    |   16 +
     tests/test_factory_gate.py                         |   37 +
     tests/test_failed_gate.py                          |  124 ++
     tests/test_land.py                                 |   47 +-
     tests/test_modules.py                              |    4 +
     tests/test_retro.py                                |   20 +
     tests/test_round_gate.py                           |  121 +-
     tests/test_train.py                                |  232 +++
     tests/test_train_lifecycle.py                      |    2 +
     66 files changed, 4336 insertions(+), 68 deletions(-)

### Call 2

Command:
    cat .sdlc/work/564-bisect-by-failing-tests/checks.md; cat .sdlc/work/564-bisect-by-failing-tests/build/land-1.gate.md | head -30; git diff 2040b48...HEAD -- check.sh tests/conftest.py; cat tests/failed_gate.py
Exit: 0
Output:
            return None, f"attempt {attempt}'s pytest summary names an error"
        ids = list(dict.fromkeys(m.group(1).strip() for x in tail if (m := FAILED_RE.match(x))))
        n, said = counts["failed"], f"{len(ids)} test id{'' if len(ids) == 1 else 's'}"
        if len(ids) != n:
            return None, f"attempt {attempt}'s tail names {said} for {n} failed"
        return ids, f"the {said} attempt {attempt} of the red gate names"


    def main() -> int:
        """One line on stderr saying which runs and why; 0 to run pytest on the ids alone, else 1."""
        ids, why = named(os.environ.get(GATE_ENV), os.environ.get(ATTEMPT_ENV))
        if ids is None:
            print(f"check.sh --failed: running the whole check: {why}", file=sys.stderr)
            return 1
        print(f"check.sh --failed: running pytest alone, on {why}", file=sys.stderr)
        return 0


    if __name__ == "__main__":
        sys.exit(main())

### Call 3

Command:
    d=$(mktemp -d) && T=tests/test_failed_gate.py && id=$(grep -m1 -oE '^def test_\w+' $T | cut -c5-) && printf '# Gate\n\n## Attempt 1\n\nVerdict: FAIL\n\nLast 80 lines of its output:\n\n    FAILED %s::%s - x\n    =========== 1 failed, 5 passed in 1.00s ===========\n' $T $id > $d/red.md && cat $d/red.md && SDLC_RED_GATE=$d/red.md SDLC_RED_ATTEMPT=1 SDLC_CPUS=2 timeout 300 ./check.sh --failed 2>&1 | tail -8; echo exit=${PIPESTATUS[0]}; SDLC_RED_GATE=$d/none SDLC_RED_ATTEMPT=1 python3 tests/failed_gate.py; echo $?; ./check.sh --bogus; echo $?; grep -n bisect -B3 .sdlc/config.toml
Exit: 0
Output:
        FAILED tests/test_failed_gate.py::test_a_record_whose_failed_lines_match_its_count_names_them - x
        =========== 1 failed, 5 passed in 1.00s ===========
    check.sh --failed: running pytest alone, on the 1 test id attempt 1 of the red gate names
    bringing up nodes...
    bringing up nodes...

    .                                                                        [100%]
    1 passed in 1.95s
    exit=
    check.sh --failed: running the whole check: couldn't read <tmp>/tmp.nhLKyXqi2t/none: [Errno 2] No such file or directory: '<tmp>/tmp.nhLKyXqi2t/none'
    1
    usage: ./check.sh [--round | --rest | --failed]
    2
    12-# without `check` in all on its tree.
    13-round_check = "./check.sh --round"
    14-land_rest = "./check.sh --rest"
    15:# A bisected prefix of a landing train whose tip's `check` was red: the tests that failed there,
    16-# when the red record names them, else the whole check (tests/failed_gate.py). Its pass only
    17:# settles the bisect: the tip, and whatever lands, is still gated by `check`.
    18:bisect_check = "./check.sh --failed"

### Call 4

Command:
    git diff 2040b48...HEAD -- plugins/factory/scripts/train.py plugins/factory/scripts/factory.py | head -330; SDLC_CPUS=2 uv run --quiet --group dev pytest -q -n 2 tests/test_train.py tests/test_failed_gate.py -k "bisect or failed" 2>&1 | tail -5
Exit: 0
Output:
    +    return command, dict(zip(factory.BISECT_ENV, told, strict=True)), _red_said(red)
    +
    +
     def leak_lines(root: Path, folder: Path) -> list[str]:
         """Each line the repo's leak scan refuses (`factory.forbidden_lines()`: a home path, a change
         cited by its bare number, a term of the main checkout's `.sdlc/terms.local`) in change
    @@ -1328,7 +1403,7 @@ def _read_gates(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
                     "exit": attempt["exit"], "prefix": train_live(state).index(name) + 1,
                     "file": f"{name}/{path.relative_to(folder).as_posix()}",
                     "scope": attempt["scope"], "command": attempt["command"],
    -                "reused": attempt["reused"],
    +                "reused": attempt["reused"], "bisects": attempt.get("bisects"),
                 })  # fmt: skip
                 if said := _gate_reused(state["gates"][-1]):
                     state["gate_reused"] = said  # said once, in the reading that first reads it
    bringing up nodes...
    bringing up nodes...

    ...............................                                          [100%]
    31 passed in 18.09s

### Call 5

Command:
    cat .sdlc/work/564-bisect-by-failing-tests/build/land-accept.md; grep -n "bisect" .sdlc/config.toml docs/REFERENCE.md | head
Exit: 0
Output:
    ## Attempt 3

    Verdict: PASS
    Build: 116377b2a0c5314c
    By: train

    - bisect_check is set: exit 0, passed
        (no output)
    - docs name bisect_check: exit 0, passed
        (no output)
    .sdlc/config.toml:15:# A bisected prefix of a landing train whose tip's `check` was red: the tests that failed there,
    .sdlc/config.toml:17:# settles the bisect: the tip, and whatever lands, is still gated by `check`.
    .sdlc/config.toml:18:bisect_check = "./check.sh --failed"
    docs/REFERENCE.md:33:bisect_check = "make failed"                # a red landing train's bisected prefixes, told the red
    docs/REFERENCE.md:725:nothing run (`Exit: leak`). `commands.bisect_check`, when you set it beside `check`, narrows a
    docs/REFERENCE.md:726:factory landing train's bisect: when the tip's `check` is red, each prefix below it that the reuse
    docs/REFERENCE.md:729:`Scope: bisect`. It is your contract to run what failed there, or all of `check` when it can't
    docs/REFERENCE.md:730:tell. Read from the base branch alone, a bisect's pass settles only which change is at fault and
    docs/REFERENCE.md:1515:arbitrate, close; while a train gates or builds at its tip, or at a bisected prefix, each change
    docs/REFERENCE.md:2624:cause (`gate`, `review`, `refusal`, `stop`), with a `total` and the changes with any; `bisections`,

