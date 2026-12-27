# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f807caf4-2b61-4364-be04-a92995e81d8a
Task: land-review

### Call 1

Command:
    ls .sdlc/work/603-setup-asks-about-pr-landing .sdlc/work/603-setup-asks-about-pr-landing/build; cat .sdlc/work/603-setup-asks-about-pr-landing/intent.md; cat .sdlc/work/603-setup-asks-about-pr-landing/checks.md; git diff 6ffbdb38c066871fcf4c72c5c98e768360728f97...HEAD --stat
Exit: 0
Output:
     .../runs/spec-writer.sessions                      |    1 +
     .../603-setup-asks-about-pr-landing/runs/step.md   |    6 +
     .sdlc/work/603-setup-asks-about-pr-landing/spec.md |  133 ++
     AGENTS.md                                          |    4 +-
     README.md                                          |    3 +
     docs/CONTRIBUTING.md                               |    9 +-
     docs/PROCESS.md                                    |    2 +-
     docs/REFERENCE.md                                  |   37 +-
     scripts/closing.py                                 |   91 +-
     scripts/sdlc.py                                    |   52 +-
     scripts/trackers/github.py                         |   85 +-
     skills/setup/SKILL.md                              |   19 +-
     skills/setup/drafts.md                             |   22 +
     tests/conftest.py                                  |   40 +
     tests/test_modules.py                              |    2 +
     tests/test_pull_request.py                         |  207 +++
     tests/test_readiness.py                            |   45 +
     tests/test_setup_lifecycle.py                      |   33 +
     tests/test_skills.py                               |   11 +-
     68 files changed, 3924 insertions(+), 44 deletions(-)

### Call 2

Command:
    cat .sdlc/work/603-setup-asks-about-pr-landing/build/round-2.gate.md; cat .sdlc/work/603-setup-asks-about-pr-landing/build/land-accept.md; git log --oneline -3; git status --short | head; cat .sdlc/work/603-setup-asks-about-pr-landing/spec.md | sed -n 1,133p
Exit: 0
Stages: 0 0
Output:
    - **Making `git.land` default to null, as `attribution` does.** Every reader of `cfg["git"]["land"]` would see a new value: close, release, the train, `_base_land()` and `config`'s output. Reading the file for this one question touches none
    - **Reading the facts inside `readiness` (`readiness --land`).** `readiness` is in `READ_ONLY` and `ALLOW_RULES`, so GitHub would be read unasked in any session, which is what 532 R16 guards. Step 0 would also pay for the network on every r
    - **Counting committers from the local clone (`git log --since`).** It costs no network, but it is only as current as the last fetch, and it counts emails, so one person with two addresses counts twice. GitHub's list is the remote's own, by
    - **Moving the register in the same run, behind setup's yes.** The register move has its own question, refusals and pull request (`register.md`, 589). Setup's yes would then approve filing issues it never showed.
    - **Writing `land = "pr"` before the register moves.** Closes would propose while `/sdlc:idea` and `/sdlc:bug` still commit to the base branch. That is the stranded commit `pr-check`'s `register` line exists to stop.
    - **Asking on the local tracker too.** `pr` needs the GitHub tracker, so it would offer something `pr-check` refuses.
    - **The subtraction: no key at all, landing chosen from branch protection.** The plugin would choose a host's way of working from a guess, and classic protection can't be read without admin rights. The question takes one answer from the per
    - **Keeping Step 6's `pr-check` offer beside the question.** That would be two ways to the same choice, one of them a bare mention nobody acts on, which is the failure the intent names.

    ## Verification

    - `./check.sh` is green: ruff, the format check, pytest (all of R1 to R7's tests, and the existing `pr-check`, readiness, setup-lifecycle and skills tests unchanged but for R7's rename) and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_pull_request.py -k "land or nudge or pr_check"` passes.
    - `checks.md`'s four sections (R8 to R12) each exit 0 when `/sdlc:ship` reruns them.
    - Run from this repo's main checkout: `uv run --quiet --script scripts/sdlc.py readiness`. This repo is on `target = "github"` with no `land` line, so a healthy result lists `{"name": "land", "status": "missing", "detail": "not chosen: …"}`
    - **The person's checks:**
      - `uv run --quiet --script scripts/sdlc.py pr-check --setup` reads GitHub with your `gh` login, and prints `facts` for this repo's base branch, a `recommend`, and `assumed: {}`.
      - After landing, run `/sdlc:setup` here and answer the question. That is this repo's own `land` choice, which nothing in this change makes for it.
      - The setup case (`sdlc.py run-cases`) is a paid run and is yours to start.

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py readiness 2>&1 | tail -30; echo ---; uv run --quiet --script scripts/sdlc.py pr-check --setup 2>&1 | tail -60; echo exit $?; for c in 1 2 3 4 5; do :; done
Exit: 0
Output:
        {
          "name": "land_deploy",
          "state": "met"
        }
      ],
      "facts": {
        "requires_pr": false,
        "protected": false,
        "organisation": true,
        "authors": 1,
        "capped": true,
        "why": {},
        "base": "main",
        "days": 90
      },
      "recommend": null,
      "recommend_why": "a full page of commits leaves the team's size unknown",
      "assumed": {}
    }
    exit 0

### Call 4

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -p no:cacheprovider tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_pull_request.py -k "land or nudge or pr_check" -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 82%]
    ...............                                                          [100%]
    87 passed in 17.79s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py readiness 2>&1 | grep -n -B2 -A3 '"land"\|complete'; for f in checks; do :; done; sed -n '/^## /,$p' .sdlc/work/603-setup-asks-about-pr-landing/checks.md | awk '/^```sh/{f=1;next}/^```/{f=0}f' > /tmp/603checks.txt; wc -l /tmp/603checks.txt
Exit: 0
Output:
    1-{
    2-  "ready": true,
    3:  "complete": false,
    4-  "unset": [
    5-    "commands.build",
    6-    "commands.scan"
    --
    118-    },
    119-    {
    120:      "name": "land",
    121-      "status": "missing",
    122-      "detail": "not chosen: setup asks whether changes land through pull requests",
    123-      "required": false
          29 /tmp/603checks.txt

