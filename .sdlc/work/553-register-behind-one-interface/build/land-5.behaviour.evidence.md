# Evidence: reviews/land-5/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 42c320ab-8213-4c6c-9e91-b6196abba68b
Task: land-review

### Call 1

Command:
    ls .sdlc/work/553-register-behind-one-interface .sdlc/work/553-register-behind-one-interface/build; cat .sdlc/work/553-register-behind-one-interface/intent.md; git diff --stat f4b59e1fa6b3190fd91ddf37c7b23b2341e9cb39...HEAD | tail -30
Exit: 0
Output:
     skills/retro/SKILL.md                              |   25 +-
     skills/triage/SKILL.md                             |   26 +-
     tests/register_forms.py                            |   60 +
     tests/round_gate.py                                |    6 +-
     tests/test_adoption.py                             |   13 +-
     tests/test_bugs.py                                 |  231 +-
     tests/test_config_resolution.py                    |    1 +
     tests/test_inbox.py                                |    7 +-
     tests/test_modules.py                              |   96 +-
     tests/test_nits.py                                 |   15 +-
     tests/test_output_checks.py                        |   33 +-
     tests/test_pull_request.py                         |    5 +-
     tests/test_register_edits.py                       |  604 ++
     tests/test_register_lands.py                       |  153 +-
     tests/test_retro.py                                |  185 +-
     tests/test_sdlc.py                                 |   11 +-
     tests/test_skills.py                               |   93 +-
     tests/test_windows.py                              |    4 +-
     tests/test_work_folder.py                          |    1 +
     93 files changed, 13556 insertions(+), 707 deletions(-)

### Call 2

Command:
    ls .sdlc/work/553-register-behind-one-interface/build | grep land; ls .sdlc/work/553-register-behind-one-interface/reviews/*; cat .sdlc/work/553-register-behind-one-interface/build/land-3.gate.md | head -20; cat .sdlc/work/553-register-behind-one-interface/checks.md; git log --oneline -3; git status --short | head
Exit: 0
Output:
    R23. The old wording said `sdlc.py ship` or `/sdlc:ship` deletes it, in three files.

    ```sh
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      case "$text" in
        *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old wording"; exit 1 ;;
      esac
      case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) ;; *) exit 1 ;; esac
    done
    ```
    7e002e6d The register behind one interface, filed through the script
    f4b59e1f The supervisor's prose is cut to a goal and the facts the scripts print
    20c1794d Close 563-behaviour-evidence-by-what-ran
     M .sdlc/work/553-register-behind-one-interface/build/land-accept.md
     M .sdlc/work/553-register-behind-one-interface/runs/land-step.md
     M .sdlc/work/553-register-behind-one-interface/runs/land-times.jsonl
     M .sdlc/work/553-register-behind-one-interface/runs/machine-use.jsonl
     M .sdlc/work/553-register-behind-one-interface/runs/reviewer-behaviour.sessions
     M .sdlc/work/553-register-behind-one-interface/runs/session-start.jsonl

### Call 3

Command:
    cat .sdlc/work/553-register-behind-one-interface/reviews/land-4/behaviour.md | head -40; grep -n "The edit file" -A40 .sdlc/work/553-register-behind-one-interface/spec.md | head -80
Exit: 0
Output:
    124-
    125-- **An entry block** is filed. With an `Update <id>` line, it replaces the entry of that id where it stands. A retag is an update whose heading has the other tag.
    126-- **`Set <id> <key>: <value>`** takes `Priority`, `Theme` or `Issue`. It replaces the line in place, or adds it after the entry's last key line, or after its prose when it has none. An empty value removes a `Priority:` or `Theme:` line;
    127-- **`Retire <id>: <reason>`** takes one of the kind's reasons, and replaces `--reason` in this form.
    128-
    129-The verb is explicit so that two sessions given the same id by `next-entry` can't overwrite each other: the second is refused, where a plain "write this entry" would replace the first.
    130-
    131-What the WAIT shows is what is written, because an entry block is copied as it stands. No render step is needed.
    132-
    133-`held_entries()` keeps accepting only `Retire` lines and entries, so a change's `entries.md` means what it did and the factory's pinned copies don't move.
    134-
    135-### Where the edit file goes
    136-
    137-`config` gains `work.edits`, the main checkout's `.sdlc/reports/register/`, beside the filed notes the skills already write. After the yes, the skill writes `<first id>.md` there (`<date>.md` for a retrospective). One file per id keeps
    138-
    139-`inbox-commit` and `retro-commit` make `.sdlc/reports/` ignore itself (`_reports_dir()`) before they read git's state, so the file never counts as a stray change, even in a repo with no reports folder yet.
    140-
    141-### The commands
    142-
    143-- **`inbox-commit --from <file>`** takes `--triaged`, `--why` and `--notes` as now, and refuses `--reason`. Under the lock it plans against the register, runs today's checks on the entries before and after, writes, commits, and undoes t

### Call 4

Command:
    S=$PWD/scripts/sdlc.py; T=$(mktemp -d); cd $T && git init -q -b main . && git config user.email a@b.c && git config user.name t && mkdir -p .sdlc && echo x>README && git add . && git commit -qm init
    run(){ uv run --quiet --script $S "$@"; }
    run next-entry 2>&1 | head -5; echo "exit $?"
    mkdir -p .sdlc/reports/register
    cat > .sdlc/reports/register/2026-12-25-1.md <<'E'
    ## [2026-12-25-1] [idea] First thing

    Body text here.

    ## [2026-12-25-2] [idea] Second

    Another.
    E
    run inbox-commit --from .sdlc/reports/register/2026-12-25-1.md 2>&1 | tail -8; echo "exit ${pipestatus[1]:-$?}"
    git log --format='%s%n%b' | head; ls .sdlc/reports/register
    cat > e2.md <<'E'
    Set 2026-12-25-1 Priority: high
    Retire 2026-12-25-2: duplicate
    E
    cp e2.md .sdlc/reports/register/e2.md; rm e2.md
    run inbox-commit --from .sdlc/reports/register/e2.md 2>&1|tail -5
    git log --format='%s' | head -3; run entries 2026-12-25-1; run entries nope; echo "exit $?"; git status --short
    cat > .sdlc/reports/register/bad.md <<'E'
    Update 2026-12-25-1

    ## [2026-12-25-1] [idea] First thing

    Body text here.
    E
    run inbox-commit --from .sdlc/reports/register/bad.md 2>&1|tail -3; git log --oneline|wc -l
Exit: 0
Output:
        "commit"
      ],
      "triaged": [],
      "sha": "0223efb"
    }
    Retire 2026-12-25-2; Update 2026-12-25-1
    File 2026-12-25-1, 2026-12-25-2
    init
    ## [2026-12-25-1] [idea] First thing

    Body text here.
    Priority: high
    ⚠  the register has no entry nope
    exit 1
      "triaged": [],
      "sha": "1e01348"
    }
           4
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 5

Command:
    S=$PWD/scripts/sdlc.py; T=$(mktemp -d); cd $T && git init -q -b main . && git config user.email a@b.c && git config user.name t && echo x>README && git add . && git commit -qm init; mkdir -p .sdlc/reports/register
    printf '## [2026-12-25-1] [idea] First\n\nBody.\n' > .sdlc/reports/register/a.md
    uv run --quiet --script $S inbox-commit --from .sdlc/reports/register/a.md >/dev/null 2>&1
    printf 'Update 2026-12-25-1\n\n## [2026-12-25-1] [idea] First\n\nBody.\n' > .sdlc/reports/register/b.md
    uv run --quiet --script $S inbox-commit --from .sdlc/reports/register/b.md 2>&1 | head -20; echo "exit ${pipestatus[1]}"; git log --format=%s
Exit: 0
Output:
    {
      "commit": null,
      "entries": [],
      "refusals": [
        "2026-12-25-1: the update changes nothing: take out its `Update` line and its entry"
      ],
      "done": []
    }
    exit 1
    File 2026-12-25-1
    init
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

