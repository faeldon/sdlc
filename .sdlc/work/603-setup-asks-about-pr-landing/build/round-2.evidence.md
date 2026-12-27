# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0bbc7a9e-3f66-4bce-a44c-eff0ec6cd59f
Task: rework

### Call 1

Command:
    cat .sdlc/work/603-setup-asks-about-pr-landing/reviews/round-1/verified.md | head -40; sed -n 1044,1056p docs/REFERENCE.md
Exit: 0
Output:
    Line 16538 confirms the passage is false as written. I haven't checked whether the diff already edited that REFERENCE.md passage. It reads as unedited in the excerpt above, so the change stands.

    - KEPT: docs: C1: docs/REFERENCE.md:1049-1052: the passage says there is no nudge after a release that changed nothing, but `setup_nudge()` and `complete` also fire on `land_unchosen()` (a GitHub-tracked repo with `[git] land` unset), so th

    ## Notes
    I read `land_unchosen()`, `setup_nudge()` and the REFERENCE.md passage, and looked at the diff stat. I ran no tests.
    committed with the rest. It holds the plugin version, the config keys that version knew, a hash
    of each block of each default behind one of your docs (`process`, `review`, `health`, `product`,
    `project`), a hash of each plugin template, the files setup created, and whether it added the
    `.claude/worktrees/` line to `.gitignore`. A block is a `##`, `###` or `####` section, or a
    `- **lead**` bullet. Nothing else reads it, and `sdlc.py status` names it when it is missing or
    won't read, or when it is older than the plugin and `drift` finds something setup would draft (the
    same rule that makes `readiness` say `complete: false`). So after a release that changed nothing
    under your setup there is no nudge, and the record keeps the version setup last wrote at: setup
    stops at `complete` and writes nothing.

    **`sdlc.py setup-commit`** is how setup commits what it wrote, behind its one yes: one commit on
    the base branch, in the main checkout, of exactly the paths that run wrote and `.sdlc/setup.json`,
    never another path in the checkout, never pushed. It refuses, committing and staging nothing, from

### Call 2

Command:
    git grep -n -i "no nudge\|changed nothing" -- README.md docs/ skills/ guide/ AGENTS.md scripts/*.py | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    AGENTS.md:257:one rule, `drift_pending()` or `land_unchosen()`, so a release that changed nothing leaves no nudge
    docs/REFERENCE.md:965:setup nudge shows after an update even when the release changed nothing under its docs.
    docs/REFERENCE.md:1052:false`. So after a release that changed nothing under your setup, and with the landing question
    docs/REFERENCE.md:1053:answered or the repo tracked locally, there is no nudge, and the record keeps the version setup
    scripts/register_file.py:179:    """Record that an edit changed entry `ident`, or refuse one that changed nothing."""

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py accept 603 | grep -E '^  "passed"|"warnings"' -A1
Exit: 0
Stages: 0 0
Output:
      "passed": true,
      "timed_out": false,
    --
      "warnings": []
    }

### Call 4

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 603 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    603-setup-asks-about-pr-landing: the remote gate warns: the gate mirror's Actions budget runs out in about 1.2 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $54 would carry it there

