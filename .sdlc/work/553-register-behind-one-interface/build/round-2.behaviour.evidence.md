# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cd5006db-79ec-47d1-863e-df77a5653920
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/.sdlc/work/553-register-behind-one-interface; ls -R; cat intent.md spec.md checks.md decisions.md build/round-2.gate.md reviews/round-1/behaviour.md; echo $SDLC_CPUS
Exit: 75
Output:
    553-register-behind-one-interface: memory held outside the factory stayed short for 301.2s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/.sdlc/work/553-register-behind-one-interface; ls -R; cat intent.md spec.md checks.md decisions.md build/round-2.gate.md reviews/round-1/behaviour.md; echo $SDLC_CPUS
Exit: 75
Output:
    553-register-behind-one-interface: memory held outside the factory stayed short for 304.9s, so the command didn't run

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_register_edits.py
Exit: 75
Output:
    553-register-behind-one-interface: memory held outside the factory stayed short for 304.7s, so the command didn't run

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_register_edits.py
Exit: 75
Output:
    553-register-behind-one-interface: memory held outside the factory stayed short for 304.8s, so the command didn't run

## Run 2

Session: 3e4c5738-79d0-4876-ae20-b845a6f36d9d
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface; ls .sdlc/work/553-register-behind-one-interface .sdlc/work/553-register-behind-one-interface/build; cat .sdlc/work/553-register-behind-one-interface/build/round-2.gate.md | head -30; cat .sdlc/work/553-register-behind-one-interface/checks.md; git status --short | head
Exit: 0
Output:
    ```sh
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      case "$text" in
        *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old wording"; exit 1 ;;
      esac
      case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) ;; *) exit 1 ;; esac
    done
    ```
     M .sdlc/config.toml
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/bug/SKILL.md
     M skills/idea/SKILL.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface; grep -n 'one interface' AGENTS.md docs/*.md; grep -n 'register_file.py` |' docs/CONTRIBUTING.md; grep -n 'a single approval' docs/REFERENCE.md; grep -n 'first entry' docs/REFERENCE.md | head; grep -n 'inbox-commit <id>' docs/REFERENCE.md; grep -c 'sdlc.py entries \[<id>' docs/REFERENCE.md; grep -n 'is there twice\|fence it\|next-entry' tests/test_register_edits.py | head -20
Exit: 0
Output:
    AGENTS.md:281:current register through one interface, the backend `register_of()` names, today `register_file.py`
    docs/REFERENCE.md:1090:from a change's worktree it refuses. `sdlc.py` reaches the inbox through one interface,
    387:| `scripts/register_file.py` | the register kept as a file, `.sdlc/work/inbox.md`: the one code in `scripts/` that reads or writes it (the factory's scripts have their own readers, and a train's `drop_entries()` edits it), and today's o
    1246:proposes one for each behind a single approval, from any checkout, and commits them in the main
    780:`retro-commit --from` files the first entry in a repo with none (close, filing a change's held
    1081:`Update` line below the first entry, where it would be that entry's text; an entry that wouldn't
    1
    283:ABOVE = "is this entry's text here, not an edit: move it above the first entry, or fence it"
    287:        "take a new id from `next-entry`",
    319:        f"Update {TWO}\nUpdate {TWO}\n\n{E2}More.\n", f"line 2: `Update {TWO}` is there twice",
    327:        f"{FILED}\n{FILED}", f"line 6: {NEW} is held twice", "take a new id from `next-entry`",
    349:        "write `## [<id>] [<kind>] <title>`, or fence it",
    357:        f"{FILED}\n# Why\n\nMore.\n", f"line 6: {NEW}: a line starting with `#`", "fence it",
    360:        f"{FILED}##[{TWO}] [idea] Hidden\n", f"line 5: {NEW}: a line starting with `#`", "fence it",

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface; sed -n 276,284p AGENTS.md; sed -n 340,352p tests/test_register_edits.py; uv run --group dev pytest tests/test_register_edits.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    `entries` and hands `inbox-commit --from` the approved text, never opening the file. `inbox-commit`
    (`cmd_inbox_commit()`) is the only code that commits the register alone, always on the base branch
        "an issue line removed": (
            f"Set {TWO} Issue:\n", "line 1: Issue: needs a value", "give each, as `#12, #15`",
        ),
        "a stray line": (f"File this one.\n\n{FILED}", "line 1: not an edit", FORMS),
        "an update line with a colon": (f"Update {ONE}:\n\n{LATER}", "line 1: not an edit", FORMS),
        "a set line in lower case": (f"Set {ONE} theme: x\n", "line 1: not an edit", FORMS),
        "a fenced entry": (f"```\n{FILED}```\n", "line 1: not an edit", FORMS),
        "a heading that is no entry's": (
            f"{FILED}\n## Why\n\nMore.\n", "line 6: a `## ` line that isn't an entry's heading",
            "write `## [<id>] [<kind>] <title>`, or fence it",
        ),
        "nothing to do": (
            "# Only a title\n", "names nothing to file, change or retire",
    bringing up nodes...
    bringing up nodes...

    .....................................................................    [100%]
    69 passed in 5.06s

