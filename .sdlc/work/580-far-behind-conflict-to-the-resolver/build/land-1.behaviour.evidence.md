# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 19174235-58b3-40b2-96e0-99cf4b955d02
Task: land-review

### Call 1

Command:
    ls .sdlc/work/580-*/ .sdlc/work/580-*/build 2>/dev/null; cat .sdlc/work/580-*/intent.md; cat .sdlc/work/580-*/spec.md 2>/dev/null | head -100; git diff 2412ab4795f23be966c705ad26cb42026671b1f5...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    8 +
     .../runs/spec-draft.md                             |   90 +
     .../runs/spec-questions.md                         |   24 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |   90 +
     plugins/factory/README.md                          |    5 +-
     plugins/factory/scripts/factory.py                 |   33 +-
     plugins/factory/scripts/landing.py                 |   38 +-
     plugins/factory/scripts/train.py                   |   48 +-
     plugins/factory/skills/land/SKILL.md               |   10 +-
     tests/test_factory_gate.py                         |   32 +
     tests/test_land.py                                 |  184 ++-
     tests/test_land_pr.py                              |   46 +
     tests/test_train_lifecycle.py                      |   14 +-
     49 files changed, 3075 insertions(+), 63 deletions(-)

### Call 2

Command:
    cat .sdlc/work/580-*/checks.md; tail -30 .sdlc/work/580-*/build/round-1.gate.md; grep -rnE "can't settle left out|left out of the train, as it was|leaves out one whose conflict git can't settle|never resolved by an agent" plugins/factory scripts docs README.md AGENTS.md; echo grep=$?; grep -n to_resolve plugins/factory/skills/land/SKILL.md | head -3
    export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_land_pr.py tests/test_train_lifecycle.py -k "behind or fresh or kept or close_subject or begin_move or reviewed_again or lifecycle" 2>&1 | tail -8
Exit: 0
Output:
        Plugin directory checks for <path-to-clone>/.claude/worktrees/580-far-behind-conflict-to-the-resolver/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    grep=1
    248:Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
    bringing up nodes...
    bringing up nodes...

    .........................................................                [100%]
    57 passed in 19.54s

### Call 3

Command:
    grep -nE "def test_(a_far_behind_change_git_cant_bring_up_stays|a_far_behind_conflict_is_reviewed|a_begin_move_refused|fresh_refuses_a_real|a_kept_far_behind|a_close_subject)" tests/*.py; git diff 2412ab4795f23be966c705ad26cb42026671b1f5...HEAD -- plugins/factory/scripts | head -250
Exit: 0
Output:
    +
    +
    +# What begin says of a far-behind change it keeps (580), after `fresh_branch()`'s words.
    +KEPT_FOR_THE_STACK = (
    +    ": left as it was for its first stack, where the landing agent resolves it and every reviewer "
    +    "at the run's depth reviews it again"
    +)


     def _back_to(mine: dict) -> str | None:
    @@ -736,7 +751,8 @@ def _train_reading(main: Path, cfg: dict, state: dict) -> int:
                 continue
             return stopping(
                 f"{name}'s worktree is gone while it waits on #{mine['proposed'].get('number')}, and "
    -            f"{base} has no Close {name}: /sdlc:close {name.split('-')[0]} by hand"
    +            f"{base} has no Close {name} that close proposed: /sdlc:close {name.split('-')[0]} by "
    +            "hand"
             )
         live = train_live(state)
         if not live:

