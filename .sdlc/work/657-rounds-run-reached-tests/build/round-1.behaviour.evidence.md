# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7831dd98-e642-4cd0-bea7-1d7b33622af6
Task: review

### Call 1

Command:
    cd .sdlc/work/657-rounds-run-reached-tests && ls -R . | head -50; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -40; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    A round gate (`./check.sh --round`, locally or `--remote`) narrows by file group alone:
    `round_gate.deselect()` (`tests/round_gate.py:62-81`, called from `tests/conftest.py:157-169`)
    leaves out only the `tmp_path` tests of the three files in `TRIGGERS` when `SDLC_CHANGED` names
    none of their triggers. Nothing selects per test. So a round runs a median 0.70 of the suite
    whatever the change touched.

    A measurement over 87 changes and 178 round attempts (556-644) mapped each of the suite's 11,096
    tests to the files it reads (coverage contexts per test, and an audit hook on file opens in-process
    and in Python children). Selecting, within today's `--round`, only the tests whose mapped files
    meet the change's paths takes the median to 0.60: 4-shard billed time 27.1 to 21.0 minutes a run,
    wall 7.3 to 5.7, about $9.6 a window, and a local round about 1.5-2 minutes shorter. It escaped
    nothing today's `--round` doesn't: every red round was still caught, and the landing tip, which
    stays full, is where the rest surface (17 of 19 red tips were base drift, train interactions or
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/657-rounds-run-reached-tests && W=.sdlc/work/657-rounds-run-reached-tests; sed -n 30,200p $W/spec.md; echo ======; cat $W/checks.md; echo =====; head -30 $W/build/round-1.gate.md; cat $W/build/round-1.files; git status --short | head
Exit: 0
Output:
    6f17c0a2d9b65fea991c35f406fa773f8c83d21da9acf12e2c844104b2544089  check.sh
    dfd9ad55147f513ac3494402b283ddecf9c765d9c69a0021132e919ae61d0a14  docs/CONTRIBUTING.md
    9984515a4d4b83465c267b436b68a970af255d6bfd47537a08cfb85e849db933  tests/conftest.py
    115109f04ffd973a2b813149881ee3e26ff13b7f67bb0ca3e8925c98422d8d64  tests/impact_gate.py
    73138506ee8e6e598114987fa7bc865766238accf12f44ba4b107962d45dced2  tests/impact_map.py
    609c6c39f0bb037c1a8211f68bf0414a13a91008670a1bf5be8156cdd4ec3cf6  tests/remote_gate.py
    59eb8f1b5cf1dcbd5242e05bd2e164f40df1d3934191377fc6ad315c66db8228  tests/round_gate.py
    5d55009885e9a8ce8822b06c98b7b46e8b334cedbacf17fab0f338793da512b5  tests/test_impact_gate.py
    1cee78b23e30f44e6c52ceb132a533c0b813360668af20e17b510f5497cd99b2  tests/test_remote_gate.py
    d86ca77736d9d03ebcf6d2f191bb4f873cf7a79190412bbd7070c9a043c5491e  tests/test_round_gate.py
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     M check.sh
     M docs/CONTRIBUTING.md
     M tests/conftest.py
     M tests/remote_gate.py
     M tests/round_gate.py
     M tests/test_remote_gate.py
     M tests/test_round_gate.py
    ?? .sdlc/work/657-rounds-run-reached-tests/

### Call 3

Command:
    ls tests/impact_*.py tests/test_impact_gate.py; git log --oneline -3; SDLC_BASE=$(git merge-base HEAD main 2>/dev/null); echo base=$SDLC_BASE
    export SDLC_BASE
    grep -hv '^[[:space:]]*#' check.sh .github/workflows/gate.yml | grep -cF impact_map
    cat tests/conftest.py tests/remote_gate.py | grep -cE "import impact_map|from impact_map|impact_map(\.py)?[\"']"
    git diff --stat "$SDLC_BASE" -- .github/workflows/gate.yml pyproject.toml uv.lock
    grep -E '^[[:space:]]*(import|from) ' tests/impact_gate.py | grep -vxE '(from __future__ import annotations|import (datetime as dt|json|os|re|subprocess|static_gate)|from pathlib import Path)'
    for f in check.sh tests/round_gate.py tests/remote_gate.py .sdlc/config.toml; do grep -cE 'impact_map\.py build|impact-map\.json' $f; done
    grep -qzE 'a[[:space:]]+round[[:space:]]+leaves[[:space:]]+out[[:space:]]+more[[:space:]]+\(657\):[[:space:]]+after[[:space:]]+the[[:space:]]+`TRIGGERS`[[:space:]]+leave-out,[[:space:]]+every[[:space:]]+test[[:space:]]+none[[:space:]]+of[[:space:]]+whose[[:space:]]+reads[[:space:]]+the[[:space:]]+round.s[[:space:]]+changed[[:space:]]+paths[[:space:]]+hold\.[[:space:]]+The[[:space:]]+map,[[:space:]]+`impact-map\.json`' docs/CONTRIBUTING.md; echo c1=$?
    grep -qzE 'A[[:space:]]+round[[:space:]]+whose[[:space:]]+impact[[:space:]]+map[[:space:]]+narrows[[:space:]]+it[[:space:]]+here[[:space:]]+\(657,[[:space:]]+\*The[[:space:]]+gate\*[[:space:]]+above:[[:space:]]+`impact-map\.json`,[[:space:]]+rebuilt[[:space:]]+by[[:space:]]+`tests/impact_map\.py[[:space:]]+build`' docs/CONTRIBUTING.md; echo c2=$?
Exit: 0
Output:
    tests/impact_gate.py
    tests/impact_map.py
    tests/test_impact_gate.py
    b19b9cd0 Close 653-chromium-on-the-browser-shard
    5f59c54c Only the shard that runs the browser tests installs Chromium
    82a93312 Close 652-checks-written-to-run-unattended
    base=b19b9cd0b762ecdb8ddd4a9476c0a37e12039ee2
    0
    0
    2
    2
    1
    1
    c1=0
    c2=0

### Call 4

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_impact_gate.py tests/test_remote_gate.py tests/test_round_gate.py 2>&1 | tail -8; grep -c . tests/test_impact_gate.py; ls "$(git rev-parse --git-common-dir)/impact-map.json" 2>&1
Exit: 1
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 29%]
    ........................................................................ [ 58%]
    ........................................................................ [ 88%]
    .............................                                            [100%]
    245 passed in 86.70s (0:01:26)
    404
    ls: <path-to-clone>/.git/impact-map.json: No such file or directory

### Call 5

Command:
    SDLC_CHANGED=README.md SDLC_FORK=$(git merge-base HEAD main) uv run --group dev pytest --round --collect-only -q -p no:cacheprovider 2>&1 | tail -3; uv run --group dev python tests/impact_map.py --help 2>&1 | head -8
Exit: 0
Output:
    tests/test_work_folder.py::test_the_base_branch_is_resolved_once_per_checkout

    10107/11218 tests collected (1111 deselected) in 9.11s
    usage: impact_map.py build

