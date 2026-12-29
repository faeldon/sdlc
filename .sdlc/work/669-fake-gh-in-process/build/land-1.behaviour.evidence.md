# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a1cdfbe9-e629-43f7-b104-e6f5f4c6f397
Task: land-review

### Call 1

Command:
    ls .sdlc/work/669-fake-gh-in-process .sdlc/work/669-fake-gh-in-process/build; cat .sdlc/work/669-fake-gh-in-process/intent.md; git diff f8b6c30e195b812cf96a0d41924a65b92f7dfc69...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |   10 +
     .../work/669-fake-gh-in-process/runs/spec-draft.md |  183 ++
     .../669-fake-gh-in-process/runs/spec-questions.md  |   25 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/669-fake-gh-in-process/runs/step.md     |    6 +
     .sdlc/work/669-fake-gh-in-process/spec.md          |  183 ++
     docs/CONTRIBUTING.md                               |    4 +-
     pyproject.toml                                     |    1 +
     scripts/trackers/github.py                         |    2 +-
     tests/conftest.py                                  |  485 +----
     tests/fake_gh.py                                   |  618 ++++++
     tests/impact_gate.py                               |    1 +
     tests/test_adoption.py                             |    3 +
     tests/test_base_ci.py                              |    1 +
     tests/test_fake_gh.py                              |  342 ++++
     tests/test_pr_reading.py                           |    4 +
     tests/test_remote_gate.py                          |  208 ++-
     58 files changed, 4379 insertions(+), 483 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/669-fake-gh-in-process/.sdlc/work/669-fake-gh-in-process && cat build/land-1.md build/land-1.gate.md checks.md; cat reviews/round-1/behaviour.md; grep -n "^## \|^- \*\*R" spec.md | head -60
Exit: 0
Stages: 0 0
Output:
    - **`## No test renamed, merged or deleted`:** I expect it to pass. I ran its logic against the base, and it found no missing test names and no removed parametrize lines (the count was 0).
    - **`## CONTRIBUTING says where the fake answers`:** I expect it to pass. `docs/CONTRIBUTING.md` contains `Tracker._gh`, `real_gh` and `REAL_GH_TESTS`, once each.
    - **`## tests/remote_gate.py is unchanged`:** I expect it to pass. `git diff --quiet` against the base on that file exited 0.
    - **Not run by me:** the spawn-profiler re-measure (the build record's `PERSON:` item). The intent's last Outcome bullet needs it, and it is a figure a person checks.
    - **Gate:** I did not rerun it. Its record, `build/round-1.gate.md`, says `GATE: PASS` for `./check.sh --round --remote`.

    ## Evidence

    I ran two things, both in the foreground at one worker.

    - **`tests/test_fake_gh.py`:** all 11 tests passed. They cover the two transports answering alike, no `gh` process started, the stand-in answering only for the fixture's `gh`, a fault in the fake being an exit, threads sharing one state, ha
    - **`tests/test_remote_gate.py`, four selected tests:** 6 passed. They were the in-process and shim answers matching, a gate run starting no `gh` process, `test_every_gh_call_names_github_com`, and the signal test.

    I also checked the diff stat. The production edit is one line in `scripts/trackers/github.py`, the `readiness()` change. The other changes are in `tests/`, `pyproject.toml` and `docs/CONTRIBUTING.md`, which fits the spec's scope.
    16:## Requirements
    90:## Design
    134:## Contracts touched
    148:## Alternatives rejected
    150:- **Running the fake's script text in-process** by swapping `sys.argv`, the streams and `SystemExit`. Three test findings proposed it. It is unsafe because the board reads pull requests on a thread while another thread may hold the swap
    164:## Verification

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/669-fake-gh-in-process && git merge-base HEAD f8b6c30e195b812cf96a0d41924a65b92f7dfc69; B=f8b6c30e195b812cf96a0d41924a65b92f7dfc69; git diff --quiet $B -- tests/remote_gate.py; echo rg=$?; grep -cF 'Tracker._gh' docs/CONTRIBUTING.md; grep -cF real_gh docs/CONTRIBUTING.md; grep -cF REAL_GH_TESTS docs/CONTRIBUTING.md; git ls-tree --name-only $B tests/ | grep -E '^tests/test_[^/]*\.py$' | while read -r f; do git show "$B:$f" | grep -oE '^[[:space:]]*def test_[A-Za-z0-9_]+' | sed -E 's/^[[:space:]]*def //' | sort -u | while read -r n; do grep -qE "^[[:space:]]*def ${n}\(" "$f" || echo "gone $f::$n"; done; done; git diff $B -- 'tests/test_*.py' | grep -E '^-[^-]' | grep -cE 'parametrize|pytest\.param|ids='
    SDLC_CPUS=1 uv run --group dev pytest tests/test_fake_gh.py -q -p no:cacheprovider 2>&1 | tail -5
Exit: 0
Output:
    f8b6c30e195b812cf96a0d41924a65b92f7dfc69
    rg=0
    1
    1
    1
    0
    ...........                                                              [100%]
    11 passed in 1.43s

