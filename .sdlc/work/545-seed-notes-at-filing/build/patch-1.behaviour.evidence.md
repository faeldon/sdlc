# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6efba6b3-0e75-4706-9014-3063c2f06a99
Task: patch-review

### Call 1

Command:
    ls .sdlc/work/545-seed-notes-at-filing .sdlc/work/545-seed-notes-at-filing/build .sdlc/work/545-seed-notes-at-filing/reviews/*; git status --short; git diff 6f26e139cb8d2c3bc3bd2ab0d02d05808186f676 --stat; echo cpus=$SDLC_CPUS
Exit: 0
Output:
     M AGENTS.md
     M scripts/closing.py
     M scripts/run_records.py
    ?? .sdlc/work/545-seed-notes-at-filing/build/patch-1.ask.md
    ?? .sdlc/work/545-seed-notes-at-filing/build/patch-1.evidence.md
    ?? .sdlc/work/545-seed-notes-at-filing/build/patch-1.gate.md
    ?? .sdlc/work/545-seed-notes-at-filing/build/patch-1.md
     .sdlc/work/545-seed-notes-at-filing/runs/costs.jsonl     |  1 +
     .../work/545-seed-notes-at-filing/runs/machine-use.jsonl | 11 +++++++++++
     .../545-seed-notes-at-filing/runs/machine-waits.jsonl    |  7 +++++++
     .../runs/reviewer-behaviour.sessions                     |  1 +
     .../545-seed-notes-at-filing/runs/reviewer-code.sessions |  1 +
     .../runs/reviewer-security.sessions                      |  1 +
     .../545-seed-notes-at-filing/runs/reviewer-test.sessions |  1 +
     .../545-seed-notes-at-filing/runs/session-start.jsonl    |  4 ++++
     AGENTS.md                                                | 16 ++++++----------
     scripts/closing.py                                       | 10 ++++++----
     scripts/run_records.py                                   |  4 +++-
     11 files changed, 42 insertions(+), 15 deletions(-)
    cpus=1

### Call 2

Command:
    git diff 6f26e139cb8d2c3bc3bd2ab0d02d05808186f676 -- AGENTS.md scripts/ .sdlc/work/545-seed-notes-at-filing/decisions.md; cd .sdlc/work/545-seed-notes-at-filing; cat build/patch-1.md build/patch-1.ask.md build/patch-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/.sdlc/work/545-seed-notes-at-filing; cat intent.md spec.md checks.md; cat decision.md
Exit: 0
Output:
    `open-seed` into the change's worktree as `.sdlc/reports/notes.md` (`CHANGE_NOTES`), where the
    spec-writer reads them. But the person discusses an idea with the supervisor before filing it,
    not before building it: "I thought the notes are created when I call the idea skill, and that
    should where it belongs, because usually I file the idea after the actual conversation." By build
    time the session that held the discussion may have been summarised or may be another one, so the
    reasoning, the options turned down and the person's words are gone. On 2026-12-23 a discussion
    that ended in several seeds had its reasoning saved in a project memory, only so a later build
    could still write notes from it.

    `/sdlc:idea` and `/sdlc:bug` file only the register entry (`skills/idea/SKILL.md`,
    `skills/bug/SKILL.md`: "It writes one file, the inbox"), so the entry is pushed to carry what the
    discussion decided, and grows long. And `/sdlc:intent <id>`, the hand path, reads no notes at all.

    ## Outcome

    - `/sdlc:idea` and `/sdlc:bug`, on each new entry, ask whether there is more than the entry says.
      When the session discussed the seed, they draft notes summarising what was decided and why,
      what was turned down and why, and the person's words where they matter. When nothing was
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing/.sdlc/work/545-seed-notes-at-filing; cat decision.md; cat build/patch-1.ask.md; grep -n "R1\|^## " decision.md spec.md | head -60; grep -n -i "AGENTS\|map" spec.md decisions.md | head -30
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing; cat tests/test_modules.py | grep -n -A30 "def test_nothing_else_names_the_notes\|NOTES" | head -60; grep -rn "def test_nothing_else_names_the_notes\|def test_agents_md_architecture_stays_a_map" tests; grep -n "close_cleanup\|_step_remove_notes" docs/REFERENCE.md scripts/closing.py | head -30
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && uv run --group dev pytest -q tests/test_register_lands.py tests/test_factory_seed.py tests/test_modules.py tests/test_feature_map.py -k "feature_map or architecture or names_the_notes or notes"
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && uv run --group dev pytest -q tests/test_register_lands.py tests/test_factory_seed.py tests/test_modules.py tests/test_feature_map.py -k "feature_map or architecture or names_the_notes or notes"
Exit: 0
Output:
    ..............................................                           [100%]
    46 passed, 278 deselected in 74.52s (0:01:14)

### Call 8

Command:
    S=$(mktemp -d) && git show "$(git merge-base main HEAD):AGENTS.md" > "$S/base.md" && git show main:AGENTS.md > "$S/main.md" && git merge-file -p AGENTS.md "$S/base.md" "$S/main.md" > "$S/merged.md"; echo "merge-file exit $?"; awk '/^## /{f=($0=="## Architecture")} f' "$S/merged.md" | wc -l; awk '/^## /{f=($0=="## Architecture")} f' "$S/main.md" | wc -l; awk '/^## /{f=($0=="## Architecture")} f' AGENTS.md | wc -l; awk 'length>100' "$S/merged.md" | wc -l; grep -n -A25 "def test_agents_md_architecture_stays_a_map" tests/test_feature_map.py
Exit: 0
Output:
    380-    section = lines[start : lines.index("## Invariants the tests enforce")]
    381-    blocks, block = [], []
    382-    for line in (*section, ""):
    383-        if line.strip():
    384-            block.append(line)
    385-        elif block:
    386-            blocks.append(block)
    387-            block = []
    388-    longest = max(blocks, key=len)
    389-    assert len(longest) <= MAP_BLOCK_LINES, (
    390-        f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
    391-        " where its pointer leads"
    392-    )
    393-    assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    394-
    395-
    396-# 507 R10: a constant a doc names, in backticks: an upper-case name with an underscore, with an
    397-# optional `module.` prefix.
    398-CONSTANT_SPAN = re.compile(r"`((?:[a-z_]+\.)?[A-Z][A-Z0-9]*_[A-Z0-9_]*)`")
    399-CONSTANT_DOCS = ("AGENTS.md", "docs/REFERENCE.md", "plugins/factory/README.md")

### Call 9

Command:
    awk 'length>100' AGENTS.md; git show main:AGENTS.md | awk 'length>100'
Exit: 0
Output:
    stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`
    stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`

### Call 10

Command:
    git merge-base main HEAD
Exit: 0
Output:
    eef6f3ad7a2129f52544bb1fe9de63b99be7397c

### Call 11

Command:
    mkdir /tmp/behaviour-545-patch1 && git show eef6f3ad7a2129f52544bb1fe9de63b99be7397c:AGENTS.md > /tmp/behaviour-545-patch1/base.md && git show main:AGENTS.md > /tmp/behaviour-545-patch1/main.md && git merge-file -p AGENTS.md /tmp/behaviour-545-patch1/base.md /tmp/behaviour-545-patch1/main.md > /tmp/behaviour-545-patch1/merged.md; echo "merge-file exit $?"; awk '/^## /{f=($0=="## Architecture")} f' /tmp/behaviour-545-patch1/merged.md | wc -l
Exit: 0
Output:
    merge-file exit 0
         400

