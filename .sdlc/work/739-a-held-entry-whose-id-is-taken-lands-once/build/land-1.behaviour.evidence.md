# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9a8932ac-507d-497c-9f7d-babc3ad6f7b7
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/739-a-held-entry-whose-id-is-taken-lands-once; ls .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/ .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/build; cat .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/intent.md; cat .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/checks.md; git diff 9698041eee4ba6207bd568860602fa7ecc084bc5...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    9 +
     .../runs/spec-draft.md                             |  105 +
     .../runs/spec-questions.md                         |   13 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  105 +
     docs/REFERENCE.md                                  |   21 +-
     scripts/closing.py                                 |  123 +-
     scripts/land_change.py                             |   77 +-
     scripts/register_github.py                         |   27 +-
     skills/close/SKILL.md                              |    8 +-
     skills/close/pull-request.md                       |    9 +-
     tests/test_direct_landing.py                       |   24 +
     tests/test_pull_request.py                         |    4 +-
     tests/test_register_github.py                      |  333 ++-
     tests/test_register_lands.py                       |   89 +-
     57 files changed, 4016 insertions(+), 91 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/739-a-held-entry-whose-id-is-taken-lands-once; cat .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/build/land-1.md; cat .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/spec.md | sed -n 1,105p; 
    grep -qzE 'say[[:space:]]+`renumbered_note`[[:space:]]+as[[:space:]]+printed' skills/close/SKILL.md; echo $?
    grep -qzE 'the[[:space:]]+run[[:space:]]+filed[[:space:]]+under[[:space:]]+another[[:space:]]+id' skills/close/SKILL.md; echo $?
    grep -qzE 'the[[:space:]]+finish[[:space:]]+filed[[:space:]]+under[[:space:]]+another[[:space:]]+id' skills/close/pull-request.md; echo $?
    grep -qzE 'next[[:space:]]+free[[:space:]]+id[[:space:]]+however[[:space:]]+the[[:space:]]+change[[:space:]]+lands' docs/REFERENCE.md; echo $?
    grep -qzE 'however[[:space:]]+the[[:space:]]+change[[:space:]]+lands,[[:space:]]+and[[:space:]]+a[[:space:]]+rerun' docs/REFERENCE.md; echo $?
Exit: 0
Output:
    - **Leave the `Filed … as …` line in a PR or direct `Close` on issues.** It names an id chosen when the change was proposed, which the finish can change. That is the id the person is told and the entry doesn't have, which O2 rules out.

    ## Verification

    - `uv run --group dev pytest tests/test_register_github.py tests/test_register_lands.py tests/test_pull_request.py tests/test_direct_landing.py -q -n auto --dist worksteal`: all pass, R1–R12's new tests included. Before the change, R1–R7, R
    - `uv run --group dev pytest tests/test_adoption.py tests/test_archive.py -q -n auto`: they pass unchanged.
    - `uv run --factory accept` (or `/sdlc:ship`) runs `checks.md`'s `## Close names a held entry filed under another id`, which exits 0.
    - `./check.sh` exits 0: ruff, the format check, the static tests, the suite, and both validates.
    - The person's, optional, and not a requirement's check: on a scratch repo with `[register] backend = "issues"`, use a second clone to file an entry under the id a shipped change holds. Close with `land = "local"`, then repeat with `"pr"`,

    **Boundaries.**
    - *Always:* record a given id before the first register write. Apply the change's records before every plan. Rename only a clash seen before any post. Name every rename in the report.
    - *Asks first:* nothing new. Every write stays behind close's existing yes.
    - *Never:* record an id in `--check` or a proposal, replace a recorded id, give an id for a same-moment rename (that is the backend's, 737), read GitHub again when no held id clashes, or change a config key.

    0
    0
    0
    0
    0

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/739-a-held-entry-whose-id-is-taken-lands-once; cat .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/build/land-accept.md | head -20; timeout 800 uv run --group dev pytest tests/test_register_github.py tests/test_register_lands.py tests/test_direct_landing.py tests/test_pull_request.py -q -n ${SDLC_CPUS:-2} --dist worksteal 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    - Close names a held entry filed under another id: exit 0, passed, 0.0s
        (no output)

    ## Attempt 2

    Verdict: PASS
    Build: f8bda9bc022461c0
    By: train

    - Close names a held entry filed under another id: exit 0, passed, 0.0s
        (no output)
    ........................................................................ [ 47%]
    ........................................................................ [ 56%]
    ........................................................................ [ 65%]
    ........................................................................ [ 75%]
    .................s...................................................... [ 84%]
    ........................................................................ [ 94%]
    .............................................                            [100%]
    764 passed, 1 skipped in 413.19s (0:06:53)

