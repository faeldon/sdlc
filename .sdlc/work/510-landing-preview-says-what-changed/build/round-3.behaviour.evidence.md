# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6f73753a-f1fa-4ddd-b6db-4d245711a58e
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed; git status --short | head; awk 'length>100{print FILENAME":"FNR": "length}' plugins/factory/skills/land/SKILL.md; grep -n "land-check.*asking\|read-only reading" AGENTS.md | head; ls .sdlc/work/510-landing-preview-says-what-changed; ls .sdlc/work/510-landing-preview-says-what-changed/build | tail -5
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:433: 126
    plugins/factory/skills/land/SKILL.md:461: 155
    plugins/factory/skills/land/SKILL.md:465: 104
    plugins/factory/skills/land/SKILL.md:467: 111
    299:The factory makes one more write of that kind: `land-check --asking`, run once in the land skill's
    348:`land-check` runs the same way (365), the only host commands a read-only reading
    349:(`preflight`, `land-check`, read-only but under `--asking`, *Updates* above) runs, each with no
    build
    checks.md
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md
    round-2.md
    round-3.evidence.md
    round-3.files
    round-3.gate.md
    round-3.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed; grep -n "^## \|^Spec\|R[0-9]*\." .sdlc/work/510-landing-preview-says-what-changed/spec.md | head -40; cat .sdlc/work/510-landing-preview-says-what-changed/build/round-3.gate.md | head -15
Exit: 0
Output:
    80:R10. The docs say what the code now does:
    90:## Design
    125:## Contracts touched
    142:## Alternatives rejected
    154:## Verification
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 1cee24dca52401b0fe548408ab44611b072a96bc
    Changed: 840808d78a4b75ab05226c1cc905f7b5eb2e2ebe0028b0421f79f66e165014d7
    Build: bd2658834ea03619
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 388.5
    Waited: 0.0
    Tree: unchanged

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed; sed -n 27,56p .sdlc/work/510-landing-preview-says-what-changed/spec.md; grep -n "^## " .sdlc/work/510-landing-preview-says-what-changed/checks.md
Exit: 0
Output:
    - `changes`, mapping each change to its own `asked` and its block's `lines`, exactly as `land_shown()` rendered them.

    A change shown in an earlier batch keeps its entry. At each write, an entry whose change `find_change()` no longer finds (landed, dropped) is removed. Checked by `test_the_shown_record_keeps_each_change_until_it_is_gone`, which fails if a c

    R4. `land-check` gives `changed`, read-only from the record, with or without `--asking`:
    - `changed` is null when no change in the batch has an entry. That is a first showing.
    - Otherwise it is text that opens with `What changed since each change's last landing question (its full terms below):`. It then has one item per change in the batch, in order, followed by one per change in the record's `batch` that isn't i
    - Changes are compared item by item, not line by line. An item is a `  - ` line with its continuation lines, or a line with no list under it, and it carries the part head above it.
    - An item in the new block that the old block lacks is listed as `  + <Head>: <item>`. An item gone from the old block is listed as `  − <Head>: <item>`. Multiples count, so two copies of the same item are two items.
    - Each change in the batch gets one of these:
      - `- <change> (shown <asked>): <a> added, <g> gone`, with the `+` and `−` lines after it;
      - `- <change> (shown <asked>): unchanged`;
      - `- <change>: new to the batch, shown for the first time`, when it has no entry;
      - `- <change> (shown <asked>): new to the batch, …`, when it has an entry but wasn't in the record's `batch`.
    - A change in the record's `batch` that isn't in this one gets `- <change>: left the batch`.

    Checked by `test_land_check_names_a_line_gained_between_two_questions`. It runs `--asking`, adds a `- SHOWN:` note to the change's `decision.md`, runs `--asking` again, and fails unless `changed` names `+ Shown at landing: <note>` under tha

    R5. The difference never changes the terms. `shown`, `question`, `details` and `typed` are exactly what they are today, record or none: `shown` is still `land_shown(batch)`. Checked by `test_the_terms_are_the_same_with_a_record`, which runs
    10:## The docs name the landing's shown record

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed; uv run --group dev pytest tests/test_land.py -q -n 2 -k "shown or asking or changed or terms or preview" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 10.02s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed; cat .sdlc/work/510-landing-preview-says-what-changed/checks.md; grep -n "shown\|land-check" plugins/factory/README.md | head
Exit: 0
Output:
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The docs name the landing's shown record

    The factory README names the record, and AGENTS.md's WAIT invariant names `land-check`'s
    `preview` where it named its `shown` (510 R10): sentences only a deliberate revert would undo.

    ```sh
    grep -q "sdlc-factory-land-shown" plugins/factory/README.md && grep -q "land-check\`'s \`preview\`" AGENTS.md && ! grep -q "land-check\`'s \`shown\`), and as text" AGENTS.md
    ```
    30:**Short questions, the full terms one answer away.** `start --for build` and `land-check` give
    43:from `land-check --asking`, which records what it shows in the git common dir, never a checkout:
    44:`sdlc-factory-land-shown.json`, each change's terms as last shown, and
    45:`sdlc-factory-land-shown.md`, the preview whole, which the preview's last line names when it is
    46:cut. A plain `land-check` writes neither; `--asking` is refused in an agent's session and under
    60:stop), writes the intent and the spec draft as they were shown, with the number filled and the
    73:An overlap, the same code included, is shown with its measure, but `yes` comes first: the
    87:shown and asked. A released hold stops and asks instead, naming why, when `fresh` refuses, when
    91:it waited on was dropped, or when a new `depends_on:` wait has appeared (a new overlap is shown
    194:  what your own `[land] probe` says, when the base branch sets one: `land-check` runs that command

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed; grep -n "'s .preview., and as text\|'s .shown.), and as text" AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/510-landing-preview-says-what-changed; grep -n "preview" AGENTS.md | head; grep -n "shown.), and as" AGENTS.md
Exit: 0
Output:
    562:  writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
    563:  the script's own text where a script renders it, as `preflight --preview`, `start`'s and
    564:  `agent`'s `preview` and `land-check`'s `preview`), and as text, right after the preview's text,
    566:  `test_every_wait_names_its_preview`); where the script gives `details` beside its `question`,

