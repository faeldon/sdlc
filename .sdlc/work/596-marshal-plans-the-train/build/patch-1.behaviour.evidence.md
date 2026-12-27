# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c7822d93-d071-47fe-a2a4-f951f3c609f1
Task: patch-review

### Call 1

Command:
    cat .sdlc/work/596-marshal-plans-the-train/build/patch-1.md; git diff 4307e5c4e1012026a255ff8b44f666fdeed465b9 --stat; ls .sdlc/work/596-marshal-plans-the-train/build/; cat .sdlc/work/596-marshal-plans-the-train/build/patch-1.gate.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    Remote: round_remote
    Build: 0b52cae66426db2b
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 506.6
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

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

### Call 2

Command:
    git diff 4307e5c4e1012026a255ff8b44f666fdeed465b9 -- plugins/factory/scripts/train.py plugins/factory/README.md; cat .sdlc/work/596-marshal-plans-the-train/checks.md; uv run --group dev pytest -q -p no:xdist tests/test_train.py -k "fault or evidence" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ## marshal-docs

    R21: the factory README's agents table, models paragraph, landing paragraph and *Mechanism* name
    the marshal, and the land skill's Step 3, Step 4 and `resume.md` name its step and its cause; only
    an edit taking one out could fail it.

    ```sh
    r=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) && s=$(tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md) && m=$(tr -s '[:space:]' ' ' < plugins/factory/skills/land/resume.md) && step3=${s#*"## Step 3"} && step3=${step3%%"
    ```

    ## round-diffs-cite-d1

    R22: `_round_diffs()`'s docstring says each done round's own diff is carried by 581's D1, in
    place of R15's, and why, and no longer cites R15 for that rule; only a revert could fail it.

    ```sh
    f=plugins/factory/scripts/train.py && d=$(awk '/^def _round_diffs\(/{on=1} on{print} on&&/"""$/{exit}' "$f" | tr -s '[:space:]' ' ') && printf '%s' "$d" | grep -qF "by 581's D1, in place of R15's diff from the first train round's \`BASE-TRE
    ```
    ...........                                                              [100%]
    11 passed, 418 deselected in 41.09s

### Call 3

Command:
    ls plugins/factory/agents/marshal.md plugins/factory/prompts/marshal.md tests/prompts/marshal-fault.txt; git status --short | head -20; f=plugins/factory/agents/marshal.md && t=$(tr -s '[:space:]' ' ' < "$f") && for s in "Land every change the person's yes covers that can land on its terms." "Put back, with why, what can't." "Stop for the person when the call is theirs." "Never land the batch at any cost" "You never edit a file, commit, push or run a step." "checks it before acting on it"; do printf '%s' "$t" | grep -qF "$s" || echo "missing: $s"; done; grep -n "whole line" plugins/factory/agents/marshal.md plugins/factory/prompts/marshal.md
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/resume.md
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_patch_lifecycle.py
     M tests/test_patch_round.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
    plugins/factory/agents/marshal.md:57:  red tip is at fault for: each `EVIDENCE:` line a whole line of the red output, quoted word for
    plugins/factory/prompts/marshal.md:14:The train calls you (`${why}`) on ${change}, for the failure ${failure} (call ${call}): `round`, before it opens another patch round on the change; `loop`, as the same change's patch has broken the same

## Run 2

Session: c7822d93-d071-47fe-a2a4-f951f3c609f1
Task: patch-mend
Replaced: e3b0c44298fc1c14

The session ran no command.

