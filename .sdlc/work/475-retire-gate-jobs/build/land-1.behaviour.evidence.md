# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4d7de85b-57da-4958-8f21-52d025945b49
Task: land-review

### Call 1

Command:
    cd .sdlc/work/475-retire-gate-jobs && ls; cat intent.md | head -60; ls build; git diff 1f7e2f56f0a4a015ba8410f4009ac2e4157a7260...HEAD --stat | tail -30
Exit: 0
Output:
     .../475-retire-gate-jobs/runs/spec-questions.md    |   40 +
     .../475-retire-gate-jobs/runs/spec-writer.sessions |    1 +
     .sdlc/work/475-retire-gate-jobs/runs/step.md       |    6 +
     .sdlc/work/475-retire-gate-jobs/spec.md            |  269 +++
     AGENTS.md                                          |   17 +-
     docs/REFERENCE.md                                  |   25 +-
     plugins/factory/MACHINE.md                         |    5 +-
     plugins/factory/README.md                          |   22 +-
     plugins/factory/scripts/factory.py                 |  128 +-
     plugins/factory/scripts/parking.py                 |   22 +-
     scripts/sdlc.py                                    |   25 +-
     tests/test_factory_agent.py                        |   20 -
     tests/test_factory_gate.py                         |   28 +-
     tests/test_factory_loop.py                         |    1 -
     tests/test_factory_park.py                         |   21 +
     tests/test_factory_ui.py                           |    2 +-
     tests/test_hand_gate.py                            |   45 +-
     tests/test_machine.py                              |  103 +-
     tests/test_modules.py                              |    2 +
     57 files changed, 3654 insertions(+), 242 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/475-retire-gate-jobs && cat .sdlc/work/475-retire-gate-jobs/checks.md; grep -n "gate.jobs\|gate_jobs" -r scripts plugins/factory/scripts .sdlc/deprecations.toml | head -40; tail -20 .sdlc/work/475-retire-gate-jobs/build/land-1.md
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6504:    queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    plugins/factory/scripts/factory.py:6521:        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
    I resolved the one conflict in `plugins/factory/README.md`, in the passage on how a gate waits for cores. I ran no tests, since the edit is prose only.

    **What each side had**
    - **475 (this change)** rewrote the sentence to drop "under the default `gate_jobs`", because the factory no longer reads that key.
    - **479 (the base side)** left the sentence as it was and added a new one. It says a check inside an agent's session is the exception: no step ahead that waits for cores holds anything back from it, since the session waiting on the check ma

    **How I combined them**
    - I took 475's wording, "so a gate on its fixed weight never starts ahead of it".
    - I kept 479's exception sentence after it, unchanged.
    - Both changes keep what their specs ask for. No `gate_jobs` mention remains in the conflicted passage, and 479's added sentence is intact.

    I found no leftover conflict markers in the file. I noticed nothing else to flag.

    ## Evidence

    ```
    $ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md
    ```

### Call 3

Command:
    sed -n 290,310p plugins/factory/scripts/factory.py; sed -n 12550,12565p scripts/sdlc.py; grep -rnE '_gate_jobs\(|_gate_jobs_warning|DEFAULTS\["gate_jobs"\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\(.gate_jobs.' scripts plugins/factory/scripts; grep -rnE '\[.gate_jobs.\]' scripts plugins/factory/scripts | grep -v 'machine\["gate_jobs"\]'; grep -c gate-jobs .sdlc/deprecations.toml
Exit: 0
Output:
    # exploits on the strongest; the other reviewers (`SCALED`) on `sonnet` at either depth and tier,
    # since a light round on `haiku` passed what its landing then kept (README, *Why these defaults*);
    # the resolver on `sonnet`, since merging two finished changes is narrower work than building one,
    # the key as one it doesn't read.
    RETIRED_KEYS: dict[str, dict[str, str | None]] = {}
    # A top-level key of the base branch's `.sdlc/factory.toml` the factory is dropping or has dropped
    # (357): what replaces it, the release that stops reading it, and the value that makes its line a
    # no-op. One entry per key the factory is dropping (a deprecation table of its own while it still
    # reads the key) or has dropped (its `REMOVED_KEYS`), which it may outlive: an entry stays here past
    # its `until`, so drift reports the key as `breaking` once the factory no longer reads it
    # (`_factory_drift()`), and is dropped by hand in a later release. Pinned by
    # `tests/test_machine.py`.
    FACTORY_KEYS: dict[str, dict] = {
        "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},
    }
    # What the script reads from each template, so a host's override that lacks one would be misread.
    # Frontmatter keys, `## ` headings and literal placeholders; a template with nothing read has no
    # entry.
    TEMPLATE_READS: dict[str, dict[str, tuple[str, ...]]] = {
    0

### Call 4

Command:
    d=$(mktemp -d) && cd "$d" && git init -q . && git -c user.email=a@b -c user.name=a commit -q --allow-empty -m i && mkdir .sdlc && printf 'gate_jobs = 3\n' > .sdlc/factory.toml && git add -A && git -c user.email=a@b -c user.name=a commit -q -m c && uv run --quiet --script <path-to-clone>/.claude/worktrees/475-retire-gate-jobs/plugins/factory/scripts/factory.py config 2>&1 | head -30
Exit: 0
Output:
          "code"
        ],
        "rounds": 2,
        "chosen": false
      },
      "models": {},
      "mode": "auto",
      "land": {
        "auto": true,
        "batch": 5,
        "moves": 3,
        "behind": 20,
        "probe": null
      },
      "ui": {
        "serve": null,
        "url": "http://127.0.0.1:{port}",
        "pages": [
          "/"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/475-retire-gate-jobs

### Call 5

Command:
    uv run --group dev pytest tests/test_machine.py tests/test_hand_gate.py tests/test_modules.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 40%]
    ........................................................................ [ 50%]
    ........................................................................ [ 61%]
    ........................................................................ [ 71%]
    ........................................................................ [ 81%]
    ........................................................................ [ 91%]
    ...........................................................              [100%]
    707 passed in 130.34s (0:02:10)

### Call 6

Command:
    d=$(mktemp -d) && cd "$d" && git init -q . && git -c user.email=a@b -c user.name=a commit -q --allow-empty -m i && mkdir .sdlc && printf 'gate_jobs = 3\n' > .sdlc/factory.toml && git add -A && git -c user.email=a@b -c user.name=a commit -q -m c && uv run --quiet --script <path-to-clone>/.claude/worktrees/475-retire-gate-jobs/plugins/factory/scripts/factory.py config 2>&1 | grep -n -i -B1 -A2 'gate_jobs'
Exit: 0
Output:
    48-    "slots": 10,
    49:    "gate_jobs": 1,
    50-    "gate_weight": 7
    51-  },
    --
    81-  "warnings": [
    82:    "gate_jobs is no longer read (.sdlc/factory.toml on main, line 1: gate_jobs = 3): [machine] slots sets the machine's budget, and a gate on its fixed weight takes the plugin's share of it; remove the line"
    83-  ]
    84-}
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/475-retire-gate-jobs

## Run 2

Session: a3e8cd16-c1a4-423e-b50d-393fe9d669a2
Task: land-mend
Replaced: d52bfe868fed116a

### Call 1

Command:
    grep -rnE '_gate_jobs\(|_gate_jobs_warning|DEFAULTS\["gate_jobs"\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\(.gate_jobs.' scripts plugins/factory/scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    grep -rnE '\[.gate_jobs.\]' scripts plugins/factory/scripts | grep -v 'machine\["gate_jobs"\]'
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    grep -c gate-jobs .sdlc/deprecations.toml
Exit: 0
Output:
    0

### Call 4

Command:
    grep -rn 'gate_jobs' .sdlc/deprecations.toml scripts plugins/factory/scripts
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6464:def gate_turns(slots: int, gate_jobs: int) -> range:
    plugins/factory/scripts/factory.py:6465:    """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate on its fixed
    plugins/factory/scripts/factory.py:6466:    weight holds, so one such gate more than `gate_jobs` never starts; no config sets it, so the
    plugins/factory/scripts/factory.py:6469:    return range(0, min(slots, max(1, gate_jobs)))
    plugins/factory/scripts/factory.py:6472:def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
    plugins/factory/scripts/factory.py:6478:        return range(step_weight("gate", slots, gate_jobs) - 1, slots)
    plugins/factory/scripts/factory.py:6483:    kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True
    plugins/factory/scripts/factory.py:6491:        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
    plugins/factory/scripts/factory.py:6492:    turns = gate_turns(slots, gate_jobs)
    plugins/factory/scripts/factory.py:6504:    queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    plugins/factory/scripts/factory.py:6521:        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
    plugins/factory/scripts/factory.py:6528:            left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
    plugins/factory/scripts/factory.py:7117:def _use_text(kind: str, free: list[int], slots: int, gate_jobs: int) -> str:
    plugins/factory/scripts/factory.py:7122:    room = slot_range(kind, slots, gate_jobs)
    plugins/factory/scripts/factory.py:7137:    fds: list[int], queue: list[dict], mine: str, slots: int, gate_jobs: int, strict: bool
    plugins/factory/scripts/factory.py:7143:    plan = take_plan(queue, mine, set(free), slots, gate_jobs, strict)
    plugins/factory/scripts/factory.py:7198:    slots, jobs = machine["slots"], machine["gate_jobs"]
    plugins/factory/scripts/factory.py:10920:    weight = step_weight(kind, machine["slots"], machine["gate_jobs"])
    plugins/factory/scripts/factory.py:11012:    weight = step_weight("agent", machine["slots"], machine["gate_jobs"])
    plugins/factory/scripts/factory.py:12962:    weight = step_weight("accept", machine["slots"], machine["gate_jobs"])

### Call 5

Command:
    grep -n -i 'gate\|jobs\|slots' .sdlc/deprecations.toml; git diff 1f7e2f56f0a4a015ba8410f4009ac2e4157a7260...HEAD --stat -- .sdlc/deprecations.toml
Exit: 0
Output:
     .sdlc/deprecations.toml | 6 ------
     1 file changed, 6 deletions(-)

### Call 6

Command:
    git diff 1f7e2f56f0a4a015ba8410f4009ac2e4157a7260...HEAD -- .sdlc/deprecations.toml; sed -n 12550,12565p scripts/sdlc.py
Exit: 0
Output:
    -name = "gate-jobs"
    -remove_in = "1.16.0"
    -where = "plugins/factory/scripts/factory.py _gate_jobs, _machine; scripts/sdlc.py _machine_at"
    -test = "tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read"
    # the key as one it doesn't read.
    RETIRED_KEYS: dict[str, dict[str, str | None]] = {}
    # A top-level key of the base branch's `.sdlc/factory.toml` the factory is dropping or has dropped
    # (357): what replaces it, the release that stops reading it, and the value that makes its line a
    # no-op. One entry per key the factory is dropping (a deprecation table of its own while it still
    # reads the key) or has dropped (its `REMOVED_KEYS`), which it may outlive: an entry stays here past
    # its `until`, so drift reports the key as `breaking` once the factory no longer reads it
    # (`_factory_drift()`), and is dropped by hand in a later release. Pinned by
    # `tests/test_machine.py`.
    FACTORY_KEYS: dict[str, dict] = {
        "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},
    }
    # What the script reads from each template, so a host's override that lacks one would be misread.
    # Frontmatter keys, `## ` headings and literal placeholders; a template with nothing read has no
    # entry.
    TEMPLATE_READS: dict[str, dict[str, tuple[str, ...]]] = {

