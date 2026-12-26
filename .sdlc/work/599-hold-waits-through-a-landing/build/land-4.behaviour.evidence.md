# Evidence: reviews/land-4/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8373865b-e423-4de0-95b6-25b96ba64f47
Task: land-review

### Call 1

Command:
    ls .sdlc/work/599-hold-waits-through-a-landing .sdlc/work/599-hold-waits-through-a-landing/build; cat .sdlc/work/599-hold-waits-through-a-landing/intent.md; git diff e0ca2266dd8cb1968d522636f9913a17b634256c...HEAD --stat
Exit: 0
Output:
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |  10 +
     .../runs/machine-use.jsonl                         |  44 ++
     .../runs/machine-waits.jsonl                       |   1 +
     .../599-hold-waits-through-a-landing/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../599-hold-waits-through-a-landing/runs/step.md  |   6 +
     plugins/factory/README.md                          |   5 +-
     plugins/factory/scripts/holding.py                 |  34 +-
     tests/test_holding.py                              |  43 ++
     tests/test_modules.py                              |   2 +-
     tests/test_train_lifecycle.py                      |   3 +
     35 files changed, 1575 insertions(+), 8 deletions(-)

### Call 2

Command:
    git diff e0ca2266dd8cb1968d522636f9913a17b634256c...HEAD -- plugins tests; cat .sdlc/work/599-*/build/land-4.gate.md | head -30; ls .sdlc/work/599-*/checks.md
Exit: 1
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
    (eval):1: no matches found: .sdlc/work/599-*/checks.md

### Call 3

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "mid_rebase or no_branch_out" tests/test_train_lifecycle.py -k "mid_rebase or no_branch_out or MEMBER or member" -p no:cacheprovider 2>&1 | tail -8; grep -n "def current_branch\|def _all_checkouts" plugins/factory/scripts/factory.py
Exit: 0
Output:
    ................                                                         [100%]
    16 passed, 112 deselected in 3.39s
    975:def current_branch(root: Path) -> str:
    1005:def _all_checkouts(root: Path) -> list[Path]:

### Call 4

Command:
    sed -n 965,1030p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
        """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
        never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
        that is the file's text, read in place of this checkout's (`_run_fields()`). The base
        branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
        with git_memo():
            return _load_config(root, text)


    def _load_config(root: Path, text: str | None) -> tuple[dict, list[str]]:
        light = DEFAULTS["light"]
        cfg = {
            "reviewers": list(DEFAULTS["reviewers"]),
            "rounds": DEFAULTS["rounds"],
            # `chosen`: whether `[light] reviewers` was set, so a Tier 2's default isn't applied over
            # a host's own list (`light_reviewers()`).
            "light": {
                "reviewers": list(light["reviewers"]),

