# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b39e8dc2-9ab3-4592-8c30-b5b590184b96
Task: review

### Call 1

Command:
    cd .sdlc/work/558-register-on-github-issues && ls; cat intent.md | head -80; cat build/round-1.gate.md | head -30; cat checks.md
Exit: 0
Output:
    ```sh
    grep -qF '**The register on GitHub issues: `[register] backend`.**' docs/REFERENCE.md && grep -qF 'sdlc-register-sends.json' docs/REFERENCE.md && grep -qF 'sdlc-register.json' docs/REFERENCE.md && grep -qF 'register_github.py' AGENTS.md &&
    ```

    ## Retag wording gone

    R24 (nit 2026-12-25-3): `/sdlc:idea` has no retag, so its Step 4 preview list names none.

    ```sh
    ! grep -qi 'retag' skills/idea/SKILL.md
    ```

    ## Close deletes each nit

    R25 (nit 2026-12-25-4): the ranking section says close takes each nit out, not ship.

    ```sh
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "line, and close takes each out of the register in the change's \`Close\` commit" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'line, and ship deletes each.'
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/558-register-on-github-issues && grep -qF '"scripts/register_github.py",' .sdlc/config.toml; echo r2 $?; for s in idea bug triage; do grep -qF 'register.backend' "skills/$s/SKILL.md" || echo miss $s; done; grep -cF 'Open an issue labelled sdlc:idea for <id>' skills/idea/SKILL.md; tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -cF 'which everyone who can read the repo can see'; grep -cF 'Open an issue labelled sdlc:bug for <id>' skills/bug/SKILL.md; grep -cF 'Open an issue for each of these entries' skills/triage/SKILL.md
    for p in '**The register on GitHub issues: `[register] backend`.**|docs/REFERENCE.md' 'sdlc-register-sends.json|docs/REFERENCE.md' 'sdlc-register.json|docs/REFERENCE.md' 'register_github.py|AGENTS.md' 'REGISTER_SENDS|AGENTS.md' 'SEED_LABELS|AGENTS.md' '_step_register()|AGENTS.md' 'are the five writes made with no WAIT|AGENTS.md' 'verdict_comments()|docs/CONTRIBUTING.md' 'register_text()|plugins/factory/README.md'; do grep -qF -- "${p%%|*}" "${p##*|}" || echo missing "$p"; done
    ! grep -qi retag skills/idea/SKILL.md; echo r24 $?
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "line, and close takes each out of the register in the change's \`Close\` commit"; echo a $?; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'line, and ship deletes each.'
    grep -n "e2e\|end to end\|End-to-end" .sdlc/work/558-register-on-github-issues/spec.md | head
Exit: 0
Output:
    r2 0
    2
    1
    2
    1
    r24 0
    a 0
    0

### Call 3

Command:
    ls tests | grep -i regist; uv run --group dev pytest -q -n 2 tests/test_register_github.py 2>&1 | tail -5; uv run --quiet --script scripts/sdlc.py config 2>&1 | head -5
Exit: 0
Output:
    register_forms.py
    test_register_edits.py
    test_register_github.py
    test_register_lands.py
    test_registry.py
    bringing up nodes...
    bringing up nodes...

    ..................................                                       [100%]
    34 passed in 88.15s (0:01:28)
    {
      "config_file": ".sdlc/config.toml",
      "work": {
        "dir": "<path-to-clone>/.claude/worktrees/558-register-on-github-issues/.sdlc/work",
        "rel": ".sdlc/work",

