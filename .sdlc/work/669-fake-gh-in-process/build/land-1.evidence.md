# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9214389e-803f-443a-90f0-dc7809f5d0ee
Task: train-resolve

### Call 1

Command:
    grep -n -B3 -A12 '^<<<<<<<\|^=======\|^>>>>>>>' pyproject.toml
Exit: 0
Output:
    41-  "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
    42-  "real_sessions: runs sweep's `claude agents --json` reading, which every other test stands in for (conftest.py)",
    43-  "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
    44:<<<<<<< HEAD
    45-  "real_processes: keeps real child processes, which test_train.py, test_land.py, test_factory_seed.py and test_factory_spike.py otherwise run in-process (tests/in_process.py); every marked test is named in REAL_PROCESS_TESTS",
    46:=======
    47-  "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    48-  "real_gh: runs gh as a real process, which every other test using the gh fixture or the remote gate's world answers in-process (tests/fake_gh.py)",
    49:>>>>>>> f34a0a38 (The tests' fake gh runs in the test's own process)
    50-]

### Call 2

Command:
    git show f8b6c30e195b812cf96a0d41924a65b92f7dfc69 -- pyproject.toml; git show f34a0a38ab4f23cf707e77b3667d62638544e918 -- pyproject.toml
Exit: 0
Output:
        Findings seen:
        - D1 (builder round 1): The spec's Verification says the `real_gh` set "collects to 16 items". It collects to 18: `test_a_failed_reading_is_said_and_kept` has four cases, the signal test three, and the merged pull request adoption test
        - D2 (builder round 1): The remote gate warned twice that the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets; raising it by about $90 would carry it there.
        - D3 (behaviour round 1): The build record says the `real_gh` set collects to 18 items, not the 16 the spec's Verification gives. Parametrized cases account for the difference, and the tests and the set are right.
        - D4 (test round 1): the spec says the `real_gh` set collects to 16 items. It collects to 18 (builder's `--collect-only -m real_gh` run). The spec's figure is wrong, not the tests.

        Refs #669
        Sdlc-Landed: by=person

    diff --git a/pyproject.toml b/pyproject.toml
    index b76adc68..5cec4fe5 100644
    --- a/pyproject.toml
    +++ b/pyproject.toml
    @@ -42,4 +42,5 @@ markers = [
       "real_sessions: runs sweep's `claude agents --json` reading, which every other test stands in for (conftest.py)",
       "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
       "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    +  "real_gh: runs gh as a real process, which every other test using the gh fixture or the remote gate's world answers in-process (tests/fake_gh.py)",
     ]

### Call 3

Command:
    grep -c '^<<<<<<<\|^=======\|^>>>>>>>' pyproject.toml; python3 -c "import tomllib;print(len(tomllib.load(open('pyproject.toml','rb'))['tool']['pytest']['ini_options']['markers']))"
Exit: 0
Output:
    0
    7

