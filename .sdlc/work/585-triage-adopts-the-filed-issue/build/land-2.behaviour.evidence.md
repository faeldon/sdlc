# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 42affbe4-008b-43e0-bd86-d8c4594d78c0
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue; cat .sdlc/work/585-*/build/land-2.md | head -40; git diff --stat 568d2257bdc0d3e8b89403d93970db22b5937185...HEAD; ls .sdlc/work/585-*/ .sdlc/work/585-*/build; cat .sdlc/work/585-*/build/round-*.gate.md | tail -20
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue; head -15 .sdlc/work/585-*/build/land-2.gate.md; cat .sdlc/work/585-*/checks.md; grep -n "^## \|^R[0-9]" .sdlc/work/585-*/spec.md | head -30; git status --short | head
Exit: 0
Output:
    47:R9. **A dropped change gives an adopted issue back as it was filed.** For an adopted issue, `give_back()` and the tracker's `_give_back()` set the body to the text after `FILED_MARK`, byte for byte. They take off the change's labels, kee
    49:R10. **`closes:` never names the change's own issue.** `open-seed` writes the group's `Issue:` numbers less the change's own number. When none is left, it blanks a `closes:` line the draft held. Autopilot's `opened_intent()` is given the
    56:R11. **A change on a filed issue never lands without a person.** `_closes_report()`, which feeds `preflight`'s `closes` part and `sdlc.py closes`, adds `filed: [N]` when the change's own issue N holds `FILED_MARK`. When the register on i
    60:R12. **The file register is unchanged.** With `backend = "file"`, triage's `inbox-commit` and `mark-triaged` write what they write today: `triaged`, the comment and the parent.
    64:R13. **Sync never retitles an adopted issue.** The tracker's `sync()` makes no `--title` edit on an issue whose body holds the mark it was handed (`keep_from`), so the filer's title stays. Any other change's issue is retitled as today. `
    66:R14. **The words match the behaviour.**
    71:## Design
    103:## Contracts touched
    117:## Alternatives rejected
    126:## Verification
     M .sdlc/work/585-triage-adopts-the-filed-issue/build/land-2.gate.md
     M .sdlc/work/585-triage-adopts-the-filed-issue/build/land-accept.md
     M .sdlc/work/585-triage-adopts-the-filed-issue/runs/land-step.md
     M .sdlc/work/585-triage-adopts-the-filed-issue/runs/land-times.jsonl
     M .sdlc/work/585-triage-adopts-the-filed-issue/runs/machine-use.jsonl
     M .sdlc/work/585-triage-adopts-the-filed-issue/runs/machine-waits.jsonl
     M .sdlc/work/585-triage-adopts-the-filed-issue/runs/reviewer-behaviour.sessions
     M .sdlc/work/585-triage-adopts-the-filed-issue/runs/reviewer-code.sessions
     M .sdlc/work/585-triage-adopts-the-filed-issue/runs/reviewer-docs.sessions
     M .sdlc/work/585-triage-adopts-the-filed-issue/runs/reviewer-security.sessions

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue; grep -c . /dev/null; uv run --quiet --group dev pytest -q -n 2 tests/test_register_github.py tests/test_land.py -k "filed or adopt or seed_label or sync_keeps" 2>&1 | tail -5; f=skills/triage/SKILL.md; for p in 'held on that issue itself' 'no second issue' 'labelled with its kind'; do tr -s '[:space:]' ' ' < $f | grep -o "$p" | wc -l; done; j=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md); for p in 'held on that issue itself' 'no second issue'; do printf '%s' "$j" | grep -o "$p" | wc -l; done; printf '%s' "$j" | grep -cF 'body is never read'; printf '%s' "$j" | grep -cF 'kept below `<!-- sdlc:filed -->`'; tr -s '[:space:]' ' ' < skills/intent/SKILL.md | grep -cF 'every number of each but the number `new` took as the change'"'"'s own'; j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' "$j" | grep -cF -- '- `issue(number)`:'; printf '%s' "$j" | grep -cF 'close=None, label=True)`'; printf '%s' "$j" | grep -cF '`keep_from`'
Exit: 0
Output:
    0
    bringing up nodes...
    bringing up nodes...

    ...................................                                      [100%]
    35 passed in 14.00s
           3
           3
           3
           3
           3
    1
    1
    1
    1
    1
    1

