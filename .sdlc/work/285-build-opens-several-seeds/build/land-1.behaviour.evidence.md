# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 619adb9e-f0d8-472f-9e41-8b624f161945
Task: land-review

### Call 1

Command:
    ls .sdlc/work/285-build-opens-several-seeds .sdlc/work/285-build-opens-several-seeds/build; git diff --stat b88d72f7bfaef008e34ff9fa5549feea2e71ef29...HEAD | tail -30
Exit: 0
Output:
     .../work/285-build-opens-several-seeds/runs/mended |    1 +
     .../runs/resolver.sessions                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../runs/spec-draft.md                             |  194 ++
     .../runs/spec-questions.md                         |   11 +
     .../runs/spec-writer.sessions                      |    1 +
     .../285-build-opens-several-seeds/runs/step.md     |    6 +
     .sdlc/work/285-build-opens-several-seeds/spec.md   |  194 ++
     AGENTS.md                                          |   18 +-
     docs/REFERENCE.md                                  |    5 +-
     plugins/factory/README.md                          |   22 +-
     plugins/factory/scripts/factory.py                 |  431 +++-
     plugins/factory/skills/build/SKILL.md              |   94 +-
     scripts/sdlc.py                                    |    8 +-
     tests/test_factory_seed.py                         |  471 +++-
     tests/test_nits.py                                 |   24 +
     52 files changed, 5039 insertions(+), 177 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/285-build-opens-several-seeds/.sdlc/work/285-build-opens-several-seeds && cat build/land-1.gate.md | head -30; cat build/land-1.md | head -60; ls checks.md 2>&1; sed -n 1,80p spec.md
Exit: 0
Output:
    R7. `start` refuses, writing no `shown`, while a nit in the group is missing from the drafts' `Nits taken in:` line: the draft intent's `## Approach` for a Tier 1, the spec draft's `## Requirements` for a Tier 2. It reads the line with `tak

    R8. `open-seed` writes the change's `intent.md` with these lines:
    - `idea:`: the group's ideas and bugs, bare for one (`idea: <id>`, as today) and a list for several (`idea: [<a>, <b>]`). With none, it stays as `new` wrote it.
    - `fixes:`: every bug, as a list.
    - `closes:`: R1's numbers together.
    - `origin:`: `host` when any entry is `host`.

    A nit goes on neither `idea:` nor `fixes:`. Check: `test_open_seed_writes_a_group_on_idea_fixes_and_closes` covers two ideas, a bug with an idea, and a group of nits alone. It reads the lines with `frontmatter_list()`-style text, never YAML

    R9. Before `new`, `open-seed` checks that every id is still open: each idea and bug against `status --json`'s items, and each nit against `sdlc.py nits` (`building` and `taken_by` null). It runs `nits` only when the group has a nit. If one

    R10. With `worktree_setup` shown, `open-seed` runs it once, right after `opened` is written and the worktree is found:
    - It runs from the main checkout, through `_sh()`, with `{worktree}` and `{main}` filled by `_fill()`.
    - It writes `setup` in the seed folder before the run starts, so a rerun never runs it again.
    - It reports `setup` (`command`, `exit`, the output's last 300 characters) and `setup_ok`.

    A non-zero exit, a timeout (`SETUP_TIMEOUT`) or an `OSError` is reported and never stops the opening. `seed`, `agent <lead> --task spec`, `start` and `seed --discard` never run it. Check: `test_worktree_setup_runs_once_after_new_and_never_b

    R11. `open-seed` refuses and runs nothing while `autopilot_running()` is true. Check: `test_open_seed_refuses_under_autopilot`, with autopilot's run lock held and its marker set.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/285-build-opens-several-seeds && uv run --group dev pytest tests/test_factory_seed.py tests/test_nits.py -q -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .................................................................        [100%]
    65 passed in 6.36s

