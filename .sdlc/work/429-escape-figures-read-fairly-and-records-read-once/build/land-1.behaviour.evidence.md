# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2cddd006-7072-442b-a5ad-099f63f19fd9
Task: land-review

### Call 1

Command:
    ls .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/ .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/build && cat .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/intent.md && git diff --stat 76adf4c68f5bc535d40a72e6c5ec5f4ed075a50d...HEAD
Exit: 0
Output:
     .../runs/mend-causes                               |    1 +
     .../runs/mended                                    |    1 +
     .../runs/resolver.sessions                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/spec-draft.md                             |  137 ++
     .../runs/spec-questions.md                         |   14 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  137 ++
     docs/REFERENCE.md                                  |   27 +-
     scripts/retro.py                                   |  239 ++-
     scripts/sdlc.py                                    |   93 +-
     skills/retro/SKILL.md                              |   28 +-
     tests/test_bugs.py                                 |  222 ++-
     tests/test_factory_eval.py                         |   39 +
     tests/test_retro.py                                |  179 ++
     48 files changed, 4170 insertions(+), 36 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once/.sdlc/work/429-escape-figures-read-fairly-and-records-read-once && cat checks.md build/land-1.md build/land-1.gate.md | head -120; cat reviews/round-1/behaviour.md
Exit: 0
Output:
    VERDICT: PASS

    The spec names no command a person would run, so I ran the closest path: the change's own tests for each new reading. These cover the by-close escape rate, the 28-day version horizon, the `names` reading of findings, and the retro memo. The

    ## Notes
    - **Spec path:** none. The new readings live in `bugs_retro()`, `render_report()` and `retro()`, so the tests are the closest exercise.
    - **Gate:** the gate record `build/round-1.gate.md` for this round reads `GATE: PASS` (`./check.sh`, exit 0). I did not rerun it.
    - **Run first, then quoted:** two commands were blocked and didn't run on the first try.
      - Two shell calls exited 75 because the machine's slots stayed short; the same `grep` ran on a later try.
      - One `pytest` call was refused because a hook changed its input. I reissued it unchanged and it ran.
    - **Check *Escape findings read by names*:** I expect it to pass. In `docs/REFERENCE.md` and `skills/retro/SKILL.md`, I counted one hit each for "each finding marked `names` when the bug" and for `on_paths` followed by "shares a file". The
    - **Check *Profile recorded*:** I expect it to fail. I ran its awk pipeline on `notes.md` and it exited 0, which passes. The pipeline needs `### Before` and `### After` headings, each followed by a `| **total**` row, under `## Git reads per
    - **Pre-run state:** nothing in the worktree was changed by me.

    ## Evidence

    ```
    $ uv run --group dev pytest tests/test_bugs.py -q -k "by_close or horizon or version or names or fixed_bug or older or report_names or without_two" -n 1
    $ uv run --group dev pytest tests/test_retro.py -q -k "memo or evidence_runs or retro_commit_never" -n 1
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once && uv run --group dev pytest -q -n 1 tests/test_bugs.py tests/test_retro.py -k "by_close or horizon or version or names or older or memo or by_hand or zero or trend"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................................................................   [100%]
    70 passed in 91.22s (0:01:31)

### Call 4

Command:
    grep -c 'names. when the bug' docs/REFERENCE.md skills/retro/SKILL.md; awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"])}'; echo $?
Exit: 0
Output:
    docs/REFERENCE.md:1
    skills/retro/SKILL.md:1
    0

## Run 2

Session: 8e26030e-1d84-4715-a222-96a9938d30ec
Task: land-mend
Replaced: 4d0fea0b8d3bb129

### Call 1

Command:
    awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"])}'; echo $?
Exit: 0
Output:
    0

### Call 2

Command:
    cd .sdlc/work/429-escape-figures-read-fairly-and-records-read-once && ls . build reviews 2>/dev/null; cat intent.md | head -80; git diff --stat 76adf4c68f5bc535d40a72e6c5ec5f4ed075a50d...HEAD | tail -20
Exit: 0
Output:
     .../runs/mend-causes                               |    1 +
     .../runs/mended                                    |    1 +
     .../runs/resolver.sessions                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/spec-draft.md                             |  137 ++
     .../runs/spec-questions.md                         |   14 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  137 ++
     docs/REFERENCE.md                                  |   27 +-
     scripts/retro.py                                   |  239 ++-
     scripts/sdlc.py                                    |   93 +-
     skills/retro/SKILL.md                              |   28 +-
     tests/test_bugs.py                                 |  222 ++-
     tests/test_factory_eval.py                         |   39 +
     tests/test_retro.py                                |  179 ++
     48 files changed, 4170 insertions(+), 36 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once && cat .sdlc/work/429-*/checks.md; sed -n 1,60p .sdlc/work/429-*/build/land-1.gate.md; git status --short | head
Exit: 0
Output:
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
        Validating plugin manifest: <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once/plugins/factory/.claude-plugin/plugin.json

        Provides:

          ❯ skills: sdlc-factory:autopilot
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/build/land-accept.md
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/costs.jsonl
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/land-step.md
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/land-times.jsonl
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/machine-use.jsonl
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/machine-waits.jsonl
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/reviewer-behaviour.sessions
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/reviewer-code.sessions
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/reviewer-docs.sessions
     M .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/runs/reviewer-test.sessions

### Call 4

Command:
    grep -n "names\|on_paths" docs/REFERENCE.md skills/retro/SKILL.md | head -30; grep -n -i "verification" -A25 .sdlc/work/429-*/spec.md | head -60
Exit: 0
Output:
    30-6. R6. A version is a `shown` row only once its newest change closed at least `ESCAPE_HORIZON_DAYS` before `today`. A younger version goes in `not_yet` with the date it reaches the horizon, and never gets a rate. A test with a version wh
    31-
    32-**A finding counts against an escape only when it names it (2026-12-10-3)**
    33-
    34-7. R7. Each finding on an escape's review gets `names`:
    35-   - true when the escaped bug's text cites the finding, which means its own id (`F<n>`) together with the introducing change's number or slug, or the finding's `Class:` quoted whole (case and whitespace folded);
    36-   - true when the finding's title, class, evidence or reason holds the bug's id;
    37-   - false when the bug's text was read and does neither;
    38-   - null when the bug's text couldn't be read.
    39-
    --
    129:## Verification
    130-
    131-- `./check.sh` should be green, with nothing skipped that was not skipped before.
    132-- `uv run --group dev pytest -q tests/test_bugs.py tests/test_retro.py tests/test_factory_eval.py tests/test_skills.py -n auto --dist worksteal` should pass, including R1–R14's new tests.
    133-- `uv run --group dev pytest -q tests/test_retro.py -p no:randomly --durations=0 -n 0`, run before and after, should show the summed durations recorded in `notes.md` dropping (R10).
    134-- `uv run --quiet --script scripts/sdlc.py retro --json` in this repo should give `bugs.rate.window` with the old `rate` equal to the 2026-12-11 report's figure over the same window, plus `by_close`, `older`, `by_version.shown`/`not_yet
    135-- The change's `checks.md` sections *Escape findings read by names* and *Profile recorded* should exit 0.
    136-- The person's check: read the rendered Escapes part of a report from `retro_report()` on this repo. Confirm the two readings' labels say which is which, the version table names its horizon, and the old figure reads as before.
    137-

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py retro --json > "${TMPDIR:-/tmp}/retro429.json"; echo $?; python3 -I -c "
    import json,sys,os
    d=json.load(open(os.environ.get('TMPDIR','/tmp')+'/retro429.json'))
    r=d['bugs']['rate']
    print(list(r))
    print(r['window'])
    print(r.get('by_close'))
    print(json.dumps(r.get('by_version'))[:800])
    "; git status --short | grep -v '.sdlc/work/429-escape-figures-read-fairly-and-records-read-once' | head
Exit: none (PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search)
Output:
    PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search

### Call 6

Command:
    uv run --group dev pytest -q tests/test_bugs.py tests/test_factory_eval.py -n "${SDLC_CPUS:-2}" --dist worksteal 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 57%]
    .....................................................                    [100%]
    125 passed in 36.56s

### Call 7

Command:
    grep -c "on_paths" docs/REFERENCE.md skills/retro/SKILL.md; grep -n "no finding that" skills/retro/SKILL.md | head -3; grep -n "marked \`names\`" docs/REFERENCE.md skills/retro/SKILL.md | head
Exit: 0
Output:
    docs/REFERENCE.md:1
    skills/retro/SKILL.md:2
    314:   - **no finding that `names` it**: the passes missed it, a class the review doesn't look for;
    docs/REFERENCE.md:1505:`findings.md` is in history, each finding marked `names` when the bug's text cites it (its id
    skills/retro/SKILL.md:115:  `findings.md`, each finding marked `names` when the bug's text cites it, by its id beside the

## Run 3

Session: fd42cf35-028d-4380-bcd1-5f1bb8059974
Task: land-reask
Replaced: 24304405cd910894

### Call 1

Command:
    cd .sdlc/work/429-escape-figures-read-fairly-and-records-read-once && ls && sed -n 1,80p intent.md && ls build reviews 2>/dev/null | head -30
Exit: 0
Output:
    ## Constraints

    - A memo lives for one `retro()` call only: nothing cached across calls or written to disk.
    - Figures from closed history keep their meaning where this change doesn't name a new reading.

    build:
    land-1.behaviour.evidence.md
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    reviews:
    land-1
    round-1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once && cat .sdlc/work/429-*/checks.md && grep -n "^- \*\*R\|^R[0-9]\|^[0-9]*\. " .sdlc/work/429-*/spec.md | head -30
Exit: 0
Output:
    ```sh
    awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"]
    ```
    22:1. R1. `bugs_retro()`'s `rate` gains a `by_close` reading for this window and the one before it. Its `escapes` count is every attributed bug, open or fixed and whenever reported up to today, whose introducing change (resolved by `introdu
    23:2. R2. `rate.window` gains `older`, the escapes reported in this window whose introducing change closed before the window began, and `unplaced`, those whose introducer isn't a closed change in history. A test with one escape reported in
    24:3. R3. The report's Escapes part names each reading: the existing row is labelled as counted by report date, and a line beneath it gives the by-close rate for this and the previous window, with how many of this window's escapes came from
    25:4. R4. The reported-window rate, its `previous`, its `trend`, `window.by_way`, the scorecard's `Escape rate` rows and `process.escapes` keep their meaning and values. Existing tests in `tests/test_bugs.py` and `tests/test_retro.py` that
    29:5. R5. `rate.by_version` gives, for each plugin version at close (`_plugin_version()`, `mixed` and `unrecorded` left out), the changes closed with it and the attributed bugs reported within `ESCAPE_HORIZON_DAYS` of their introducing chan
    30:6. R6. A version is a `shown` row only once its newest change closed at least `ESCAPE_HORIZON_DAYS` before `today`. A younger version goes in `not_yet` with the date it reaches the horizon, and never gets a rate. A test with a version wh
    34:7. R7. Each finding on an escape's review gets `names`:
    41:8. R8. A fixed bug's text is read from the register as the fixing change's own commit held it, where close had not yet retired the entry, and an open bug's from `bug_entries()`. A test with a fixed bug whose entry is missing at that comm
    42:9. R9. `on_paths` is kept as it is, and `_on_paths()` is unchanged, since the factory's `on_paths()` copy and its eval scoring stay pinned by `tests/test_factory_eval.py`. `docs/REFERENCE.md` and `skills/retro/SKILL.md` call it "shares a
    46:10. R10. Before any memo code, the build records in `notes.md`, under `## Git reads per retro()`, the git processes one `retro()` starts by calling function on a fixture of about ten factory changes, and `tests/test_retro.py`'s summed du
    47:11. R11. `sdlc.py` gains `git_memo()`, a context manager, and `_GIT_MEMO`, through which `_git()` keeps the answer of a read of refs and objects. The kept reads are `show` (not of an index path), `log`, `ls-tree`, `rev-parse`, `merge-bas
    51:12. R12. Host commands stay outside the memo: `_evidence()` runs each command with the memo suspended and emptied after (as `factory.py`'s `git_memo_off()`), and `cmd_retro_commit()` never opens one. A test whose stand-in command asserts
    52:13. R13. The memo changes no figure. On one fixture of hand-built and factory changes with escapes, `retro()` returns an equal dict and `retro_report()` byte-identical text with the memo open and with `sdlc.git_memo` replaced by a contex
    53:14. R14. A test counts the git processes `_git()` starts in one `retro()` on fixtures of N and N+k factory changes. It fails if the per-change increase exceeds the bound R10's after-profile sets, written into the test as a number. That b
    57:15. R15. `./check.sh` passes: ruff, the formatter check, the suite with `tests/test_windows.py` and `tests/test_nothing_local.py` included, and `claude plugin validate --strict`.
    120:- **Replacing the reported-window rate with the by-close one.** The scorecard's `Escape rate` row reads its `last` from the previous report by name, and hosts' pooled figures and every past report use the old meaning. A by-close rate fo
    127:- **Rewriting the reads as one `git cat-file --batch` stream.** It is larger and touches every reader. It stays open as a later change if R10's after-profile still shows per-change cost dominated by process starts.

### Call 3

Command:
    uv run --group dev pytest -q tests/test_bugs.py tests/test_factory_eval.py -n "${SDLC_CPUS:-2}" --dist worksteal
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 57%]
    .....................................................                    [100%]
    125 passed in 34.35s

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py retro --json > "${TMPDIR:-/tmp}/retro429.json"
Exit: none (PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search)
Output:
    PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search

### Call 5

Command:
    grep -c 'each finding marked `names` when the bug' docs/REFERENCE.md skills/retro/SKILL.md; grep -n 'no finding that `names` it' skills/retro/SKILL.md | head -3; grep -n '^## Git reads per retro\|^### Before\|^### After\|^| \*\*total\*\*' .sdlc/work/429-*/notes.md
Exit: 0
Output:
    docs/REFERENCE.md:1
    skills/retro/SKILL.md:1
    314:   - **no finding that `names` it**: the passes missed it, a class the review doesn't look for;
    3:## Git reads per retro()
    12:### Before
    28:| **total** | 297 | 562 |
    38:### After
    59:| **total** | 237 | 447 |

