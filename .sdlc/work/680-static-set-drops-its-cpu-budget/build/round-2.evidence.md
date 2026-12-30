# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3f7cd210-ed4b-4e95-92a8-51aa4239820f
Task: rework

### Call 1

Command:
    sed -n 205,220p docs/CONTRIBUTING.md; git grep -n "5 s\b\|under 5" -- docs README.md AGENTS.md | grep -i static
Exit: 0
Stages: 0 0
Output:
    Before any pytest run or remote gate, every form of `./check.sh` but `--rest` and `--failed` with
    named ids runs `pytest --static` (646): only the tests `STATIC` in `tests/static_gate.py` names,
    the skills' budgets, AGENTS.md's shape and the term scan, which read files alone and take about
    2 s, so a change rebased past one of them is red in seconds rather than at the end of the suite.
    Under `--remote` its red starts no remote: it exits 75 with the line a remote that couldn't run
    prints, naming the local gate, so no gate record says `Remote:` for a run that never started, and
    the factory's fallback runs the local gate, whose own static step decides the attempt. A test in
    the set takes no fixture, and `tests/test_static_gate.py` holds the set's run under 5 s.

    The tests marked `browser` drive the board's page in Chromium through Playwright, which is in the
    `dev` group and nowhere else: no plugin script declares or imports it, so it never reaches a host.
    Install the browser once with `uv run --group dev playwright install --only-shell chromium`.
    Without it those tests skip, with the reason in `pytest -rs`, and `./check.sh` stays green; CI's
    Linux job installs it, so they always run there. With `SDLC_BROWSER=required` in the environment,
    as on every shard of the remote gate, a browser test that can't start Chromium fails instead.
    docs/CONTRIBUTING.md:213:the set takes no fixture, and `tests/test_static_gate.py` holds the set's run under 5 s.

### Call 2

Command:
    git grep -n -iE "static.{0,80}(budget|[0-9] s\b|cpu)|(budget|cpu).{0,80}static" -- docs README.md AGENTS.md tests/*.py check.sh plugins .sdlc/*.md | grep -v "stays_under\|under_their_budgets\|skills' budgets\|budgets and shape"; echo exit=$?; uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:79:./check.sh                                    # ruff, the formatter check, pytest --static, pytest -n "${SDLC_CPUS:-auto}" --dist worksteal, claude plugin validate --strict
    exit=0
    23 passed in 3.15s

### Call 3

Command:
    ls .sdlc/work/680-*/build/
Exit: 0
Output:
    base-shots.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

