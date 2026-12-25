# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0eba90d2-0dec-4792-b5ef-09c1bcdfd605
Task: review

### Call 1

Command:
    cd .sdlc/work/572-landing-gate-runs-remote && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md; cat build/round-1.gate.md | head -40; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    Changed: 2bbd24c034625fc819e9a7a28e436f8f48f67f747873e839b6ed1ca16dc2081e
    Build: f52700e09f8eda7a
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 524.9
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
    8d11c8b1 File 2026-12-25-17
    1a26bf2f File 2026-12-25-16
    2dfe62a8 Close 567-remote-gate-holds-one-core
    50692b26 A round gate that runs on GitHub holds one core, not a gate's share
    9981ac1f Close 559-builder-check-counts-as-round-gate

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/572-landing-gate-runs-remote && git status --short | head -30; git diff HEAD --stat | tail -3; ls .sdlc/work/572-landing-gate-runs-remote/build; grep -n "land_remote\|bisect_remote" .sdlc/config.toml | head
Exit: 0
Output:
     M tests/test_config_resolution.py
     M tests/test_factory_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_remote_gate.py
     M tests/test_retro.py
     M tests/test_round_gate.py
     M tests/test_train.py
    ?? .sdlc/work/572-landing-gate-runs-remote/
     tests/test_round_gate.py             |  82 +++++++-
     tests/test_train.py                  | 138 +++++++++++++
     24 files changed, 1133 insertions(+), 146 deletions(-)
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    21:land_remote = "./check.sh --remote"
    24:# settles the bisect: the tip, and whatever lands, is still gated by `check` or `land_remote`.
    28:bisect_remote = "./check.sh --failed --remote"

### Call 3

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_remote_gate.py tests/test_round_gate.py -k "remote or failed or full" 2>&1 | tail -8; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_factory_gate.py tests/test_train.py tests/test_retro.py tests/test_land.py -k "remote" 2>&1 | tail -8; ./check.sh --remote --round; echo exit $?; git diff --quiet HEAD -- .github/workflows/gate.yml; echo gateyml $?
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 85%]
    ............                                                             [100%]
    84 passed in 27.82s
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 25.61s
    usage: ./check.sh [--round [--remote] | --remote | --rest | --failed [--remote]]
    exit 2
    gateyml 0

### Call 4

Command:
    sed -n 10,40p .sdlc/config.toml; for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md docs/CONTRIBUTING.md .sdlc/SDLC.md check.sh tests/remote_gate.py tests/failed_gate.py; do for t in land_remote bisect_remote 'Remote:' 75; do grep -qF -- "$t" $f || echo "$f lacks $t"; done; done; for f in docs/CONTRIBUTING.md .sdlc/SDLC.md; do tr -s '[:space:]' ' ' <$f | grep -c 'nothing runs the whole suite on macOS before a change lands'; done; tr -s '[:space:]' ' ' <.sdlc/SDLC.md | grep -c 'nothing lands gated on Linux alone'; sed -n '/^#### Checks only a person runs/,/^#/p' .sdlc/SDLC.md | grep -c 'check.sh --failed --remote\|check.sh --remote'; tr -s '[:space:]' ' ' <docs/CONTRIBUTING.md | grep -cF "every landing's \`./check.sh\` and a bisect's"
Exit: 0
Output:
    # The same bisect, tried first on the mirror (572): the failed ids alone there, read from the red
    # record here, else the whole of pytest there; on its 75, `bisect_check` here.
    bisect_remote = "./check.sh --failed --remote"

    [docs]
    # The invariants live in AGENTS.md under "Invariants the tests enforce". The root CLAUDE.md only
    # imports it (`@AGENTS.md`), so pinned here: the policy is the file that holds them.
    policy = "AGENTS.md"
    # A diff that changes what sdlc.py reads or does can make any of these false: the README (what a
    # user does), docs/REFERENCE.md (every key and default) and docs/CONTRIBUTING.md (how it's built).
    context = ["AGENTS.md", "README.md", "docs/REFERENCE.md", "docs/CONTRIBUTING.md"]

    [archive]
    # Numbered by GitHub issues on faeldon/sdlc, and archived to them.
    target = "github"
    1
    1
    0
    1
    0

### Call 5

Command:
    grep -c 'every landing runs `check`' .sdlc/config.toml; sed -n '/^#### Checks only a person runs/,/^#### [A-Z]/p' .sdlc/SDLC.md | grep -n 'remote'|head
Exit: 0
Output:
    0
    5:only at the person's prompt. So is any run of a remote gate against the real mirror
    6:(`./check.sh --round --remote`, `./check.sh --remote` or `./check.sh --failed --remote` with

