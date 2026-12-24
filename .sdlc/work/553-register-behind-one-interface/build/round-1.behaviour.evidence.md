# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d049e78e-4154-4c9e-9619-25a03126e71d
Task: review

### Call 1

Command:
    cd .sdlc/work/553-register-behind-one-interface; ls . build reviews; cat intent.md spec.md checks.md decisions.md build/round-*.gate.md; echo; git log --oneline -8; git diff --stat main...HEAD; echo $SDLC_CPUS
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/.sdlc/work/553-register-behind-one-interface && ls . build reviews; cat intent.md spec.md checks.md decisions.md build/round-*.gate.md; git log --oneline -8; git diff --stat main...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
    Every reader of the register already goes through one function, `inbox_entries()` in
    `scripts/sdlc.py`, but its writers don't. `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage` each tell
    the model to `Edit` `.sdlc/work/inbox.md` itself: append an entry after the last one, delete one
    from its heading to the line before the next `## `, change a heading in place, add a
    `Theme:` line after the last `Key: value` line, or add an issue to an `Issue:` line. `/sdlc:retro`
    does the same for its `Priority:` and `Theme:` lines and its new seeds. Only then does
    `sdlc.py inbox-commit` check what the model wrote (`entry_problems()`) and commit it. Close is the
    one writer already in the script: `register_plan()` in `scripts/closing.py` files and retires what
    a change's `entries.md` holds, inside its `Close` commit.

    So the register's shape is a contract the script reads but four skills write by hand, in prose
    each repeats, and a session filing by hand has to know rules the parse imposes (no body line may
    start with `#` or `Word:`) that no skill states. And the register can only ever be a file:
    the person decided on 2026-12-24 that a repo landing through pull requests keeps its seeds as
    GitHub issues (2026-12-24-18), which needs one place that files, edits, retires and retags an
    entry, whatever holds it. That place doesn't exist yet.

    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface && git status --short && cat scripts/register_file.py && grep -n "def cmd_inbox_commit\|def cmd_entries\|def cmd_retro_commit\|def edit_file\|def register_of\|def _reports_dir" scripts/sdlc.py; grep -n "entries\|edit\|inbox" skills/idea/SKILL.md | head -40
Exit: 0
Output:
    58:  entries by it, so a theme is work that can be taken on together. The person may change it or
    73:  question: no edit-or-retire, and no reason when one is given. The reason must be one of the
    86:  on a `Retire` line of its `entries.md`) is that change's to retire at ship: the script refuses
    98:From Step 0's `entries`, take every `[idea]` and `[bug]` with no `Theme:` line, leaving out each
    103:fits, one word or a short kebab-case phrase, and the same new word for the entries that share it.
    104:This touches a `[bug]` only to add its `Theme:`, the one edit of a bug that isn't `/sdlc:bug`'s.
    160:Only a new entry gets notes: an edit, a retirement and `--themes` write none.
    162:For an edit, the entry as it becomes; for a retirement, the entry and its reason, and that its
    176:> `Append this idea to .sdlc/work/inbox.md as <id> and commit it as "File <id>"? (yes / edit it / no)`
    180:> `Append this idea to .sdlc/work/inbox.md as <id>, commit it as "File <id>" and keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it / no)`
    182:For an edit: `Change <id> in .sdlc/work/inbox.md as shown and commit it as "Update <id>"? (yes / no)`; for a
    183:retirement: `Remove <id> from .sdlc/work/inbox.md as <reason> and commit it as "Retire <id>"? (yes / no)`;
    184:for `--themes`: `Add these <n> Theme: lines to .sdlc/work/inbox.md and commit them as "Update
    185:<ids>"? (yes / edit a row / no)`.
    189:will be appended, then its design notes when it has any (for an edit, the entry as it becomes; for
    202:`Write` what was approved to `<id>.md` in the folder `config`'s `work.edits` names (`--themes`: the
    206:- **an edit:** an `Update <id>` line, a blank line, then the entry as it becomes;
    213:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --notes <id>
    217:the edit in the main checkout, commits the inbox alone and removes the file. It refuses, writing
    218:nothing, an edit that doesn't fit what is there, and a main checkout with anything uncommitted or

### Call 4

Command:
    W=<path-to-clone>/.claude/worktrees/553-register-behind-one-interface
    D=$(mktemp -d); echo $D; cd $D && git init -q -b main repo && cd repo && git config user.email a@b.c && git config user.name t && echo x > f && git add f && git commit -qm init
    s() { uv run --quiet --script $W/scripts/sdlc.py "$@"; }
    s config | grep -n edits
    echo '--- new'; s new reopen-drafts --tier 1 2>&1 | tail -15; s next-entry 2>&1
    WT=$(git worktree list | grep reopen | awk '{print $1}'); echo WT=$WT
    mkdir -p .sdlc/reports/register
    printf '## [2026-12-24-1] [idea] Reopen drafts\n\nIdea: reopen a closed draft.\n' > .sdlc/reports/register/2026-12-24-1.md
    echo '--- file from worktree'; (cd $WT && s inbox-commit --from $D/repo/.sdlc/reports/register/2026-12-24-1.md); echo rc=$?
    git log --format='%s | %b' -1; git show --stat --format= HEAD; echo "main:[$(git status --short)]"; echo "wt:[$(git -C $WT status --short)]"; ls .sdlc/reports/register
    echo '--- entries from wt'; (cd $WT && s entries); echo rc=$?; s entries nope-1; echo rc=$?
    echo '--- batch'
    printf 'Set 2026-12-24-1 Priority: high\nSet 2026-12-24-1 Theme: drafts\n\n## [2026-12-24-2] [bug] Draft lost\n\nBug: a draft is lost.\n\n```\n## not an entry\n```\n' > .sdlc/reports/register/b.md
    s inbox-commit --from .sdlc/reports/register/b.md; echo rc=$?; cat .sdlc/work/inbox.md; git log --format=%s -1
    echo '--- update+retire'
    printf 'Retire 2026-12-24-1: duplicate\n' > .sdlc/reports/register/c.md
    s inbox-commit --from .sdlc/reports/register/c.md; echo rc=$?; git log -1 --format='%B'
    echo '--- refusals'
    printf 'Retire 2026-12-24-9: duplicate\n' > .sdlc/reports/register/d.md
    s inbox-commit --from .sdlc/reports/register/d.md; echo rc=$?
    (cd $WT && s inbox-commit 2026-12-24-2); echo rc=$?
    git status --short
Exit: 0
Output:
    rc=1
    init

    --- refusals
    {
      "commit": null,
      "entries": [],
      "refusals": [
        "the main checkout (<tmp>/tmp.c78gaVa7bh/repo) has uncommitted changes: .sdlc/last-id, .sdlc/work/001-reopen-drafts/intent.md",
        "2026-12-24-9 isn't in the register"
      ],
      "done": []
    }
    rc=1
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,p
    sdlc.py: error: unrecognized arguments: 2026-12-24-2
    rc=2
    ?? .sdlc/
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 5

Command:
    W=<path-to-clone>/.claude/worktrees/553-register-behind-one-interface
    D=$(mktemp -d) && cd "$D" && git init -q -b main repo && cd repo || exit 1
    git config user.email a@b.c; git config user.name t; printf '.claude/\n' > .gitignore; git add .gitignore; git commit -qm init
    s() { uv run --quiet --script $W/scripts/sdlc.py "$@"; }
    git worktree add -q .claude/worktrees/w -b w || exit 1
    WT=$D/repo/.claude/worktrees/w; R=$D/repo/.sdlc/reports/register; mkdir -p $R
    st() { echo "rc=$1 main:[$(git -C $D/repo status --short)] wt:[$(git -C $WT status --short)] head=$(git -C $D/repo log -1 --format=%s)"; }
    printf '## [2026-12-24-1] [idea] Reopen drafts\n\nIdea: reopen a closed draft.\n' > $R/a.md
    echo '--- file from worktree'; (cd $WT && s inbox-commit --from $R/a.md); st $?; git show --stat --format= HEAD; ls $R; cat .sdlc/work/inbox.md
    echo '--- entries from wt'; (cd $WT && s entries); echo rc=$?; s entries 2026-12-24-1 nope-1; echo rc=$?
    echo '--- batch'
    printf 'Set 2026-12-24-1 Priority: high\nSet 2026-12-24-1 Theme: drafts\n\n## [2026-12-24-2] [bug] Draft lost\n\nBug: a draft is lost.\nSeverity: minor\n\n```\n## not an entry\n```\n' > $R/b.md
    s inbox-commit --from $R/b.md; st $?; cat .sdlc/work/inbox.md; (cd $WT && s entries 2026-12-24-2)
    echo '--- retire'; printf 'Retire 2026-12-24-2: duplicate\n' > $R/c.md; s inbox-commit --from $R/c.md; st $?; git log -1 --format='%B'
    printf 'Retire 2026-12-24-1: duplicate\n' > $R/c2.md; s inbox-commit --from $R/c2.md; st $?; git log -1 --format='%B'; cat .sdlc/work/inbox.md
    echo '--- refusals'; printf 'Retire 2026-12-24-9: duplicate\n' > $R/d.md; s inbox-commit --from $R/d.md; st $?
    (cd $WT && s inbox-commit); st $?
    echo '--- hook'; printf '#!/bin/sh\nexit 1\n' > .git/hooks/pre-commit; chmod +x .git/hooks/pre-commit
    printf '## [2026-12-24-3] [idea] Third\n\nIdea: third.\n' > $R/e.md; s inbox-commit --from $R/e.md; st $?; ls $R; rm .git/hooks/pre-commit
    echo '--- retro'; printf '## [2026-12-24-4] [idea] Seed\n\nIdea: seed.\n' > $R/r.md; (cd $WT; s retro-commit --help | head -20)
Exit: 0
Output:
        }
      ],
      "refusals": [
        "git commit failed: "
      ],
      "done": [],
      "triaged": []
    }
    rc=1 main:[] wt:[] head=Retire 2026-12-24-1
    b.md
    c.md
    d.md
    e.md
    --- retro
    usage: sdlc.py retro-commit [-h] [--from FILE]

    options:
      -h, --help   show this help message and exit
      --from FILE  its seeds to file, and Set lines for the re-rank
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 6

Command:
    W=<path-to-clone>/.claude/worktrees/553-register-behind-one-interface
    D=$(mktemp -d) && cd "$D" && git init -q -b main repo && cd repo || exit 1
    git config user.email a@b.c; git config user.name t; printf '.claude/\n' > .gitignore; git add .gitignore; git commit -qm init
    s() { uv run --quiet --script $W/scripts/sdlc.py "$@"; }
    R=$D/repo/.sdlc/reports/register; mkdir -p $R
    printf '## [2026-12-24-1] [idea] One\n\nIdea: one.\n\n## [2026-12-24-2] [bug] Draft lost\n\nBug: a draft is lost.\nSeverity: high\nPaths: f\n\n```\n## not an entry\n```\n' > $R/a.md; s inbox-commit --from $R/a.md
    printf 'Set 2026-12-24-1 Priority: high\nSet 2026-12-24-2 Theme: drafts\nUpdate 2026-12-24-1\n\n## [2026-12-24-1] [idea] One, renamed\n\nIdea: one.\n\n## [2026-12-24-3] [idea] Three\n\nIdea: three.\n' > $R/b.md; s inbox-commit --from $R/b.md; echo rc=$?
    printf 'Set 2026-12-24-1 Priority: high\nSet 2026-12-24-2 Theme: drafts\nSet 2026-12-24-3 Theme: drafts\n\n## [2026-12-24-4] [idea] Four\n\nIdea: four.\n' > $R/c.md; s inbox-commit --from $R/c.md; echo rc=$?; git log --format=%s -1; sed -n '/^## \[/,$p' .sdlc/work/inbox.md
    printf 'Retire 2026-12-24-2: cant-reproduce\n' > $R/d.md; s inbox-commit --from $R/d.md; echo rc=$?
    printf 'Retire 2026-12-24-2: duplicate\n' > $R/d.md; s inbox-commit --from $R/d.md; git log -1 --format=%B; s entries
    echo '--- retro'; s retro 2>&1 | head -30; ls .sdlc/retros
    printf 'Set 2026-12-24-3 Priority: low\n\n## [2026-12-24-5] [idea] Seed\n\nIdea: seed.\n' > $R/r.md; s retro-commit --from $R/r.md; echo rc=$?; git show --stat --format=%B HEAD; git status --short; s entries 2026-12-24-3 2026-12-24-5
Exit: 1
Output:
        }
      ],
    ls: .sdlc/retros: No such file or directory
    {
      "commit": "Retrospective 2026-12-24",
      "paths": [],
      "refusals": [
        "2026-12-24-3 isn't in the register"
      ],
      "done": []
    }
    rc=1
    Retire 2026-12-24-2

    Sdlc-Retired: 2026-12-24-2 severity=high reported=2026-12-24 reason=cant-reproduce


     .sdlc/work/inbox.md | 10 ----------
     1 file changed, 10 deletions(-)
    ⚠  the register has no entry 2026-12-24-3 and 2026-12-24-5

### Call 7

Command:
    W=<path-to-clone>/.claude/worktrees/553-register-behind-one-interface
    D=$(mktemp -d) && cd "$D" && git init -q -b main repo && cd repo || exit 1
    git config user.email a@b.c; git config user.name t; printf '.claude/\n' > .gitignore; git add .gitignore; git commit -qm init
    s() { uv run --quiet --script $W/scripts/sdlc.py "$@"; }
    R=$D/repo/.sdlc/reports/register; mkdir -p $R
    printf '## [2026-12-24-1] [idea] One\n\nIdea: one.\n\n## [2026-12-24-2] [idea] Two\n\nIdea: two.\n' > $R/a.md; s inbox-commit --from $R/a.md >/dev/null; echo rc=$?
    printf 'Set 2026-12-24-1 Priority: high\nUpdate 2026-12-24-2\n\n## [2026-12-24-2] [bug] Two, retagged\n\nBug: two.\nSeverity: low\nPaths: f\n\n## [2026-12-24-3] [idea] Three\n\nIdea: three.\n' > $R/b.md; s inbox-commit --from $R/b.md | head -3; git log --format=%s -1; s entries
    printf 'Set 2026-12-24-1 Priority:\n' > $R/c.md; s inbox-commit --from $R/c.md | head -2; s entries 2026-12-24-1
    printf 'Set 2026-12-24-3 Priority: low\n\n## [2026-12-24-5] [idea] Seed\n\nIdea: seed.\n' > $R/r.md; s retro-commit --from $R/r.md; echo rc=$?; git log -1 --format=%B; git show --stat --format= HEAD; git status --short; s entries 2026-12-24-3 2026-12-24-5; ls -A $R
    printf 'Retire 2026-12-24-5: duplicate\n' > $R/s.md; s retro-commit --from $R/s.md; echo rc=$?
Exit: 0
Output:
    ## [2026-12-24-3] [idea] Three

    Idea: three.
    Priority: low

    ## [2026-12-24-5] [idea] Seed

    Idea: seed.
    {
      "commit": "Retrospective 2026-12-24",
      "paths": [],
      "refusals": [
        ".sdlc/retros/2026-12-24.md already exists: retro-commit writes the report itself",
        "Retrospective 2026-12-24 is already on main (2ab10a8): one a day",
        "Retire 2026-12-24-5: a retrospective files seeds and sets their rank; /sdlc:idea or /sdlc:bug does the rest"
      ],
      "done": []
    }
    rc=1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 8

Command:
    git diff -U1 -- docs/REFERENCE.md docs/CONTRIBUTING.md docs/PROCESS.md AGENTS.md .sdlc/config.toml skills/bug skills/intent; git diff --stat -- skills
Exit: 0
Output:
    -bug an open change fixes, `sdlc.py ship` deletes it with the fix, and `/sdlc:close` records it on
    -the `Close` commit as an `Sdlc-Fixes:` trailer, which is how `/sdlc:retro` counts it fixed.
    +several, to every id as a list (`idea: [2026-10-24-4, 2026-11-12-2]`): `/sdlc:close` deletes each
    +entry by it in the `Close` commit. That line is all that marks a seed taken: `status`, `bugs`,
    +`nits` and `groups` read it from the open change. Leave the register itself alone, the entry's tag
    +and prose included: an edit to it on the change's branch would conflict with every inbox commit on
    +the base branch.
    +
    +If the change fixes a `[bug]` entry, the one its argument named or any the human says it fixes: add
    +`fixes: [<id>, <id>]` under `depends_on:`, each bug's id, and draft the Problem from the entry's own
    +description and repro. Leave the entry as it is, tag and all: `status` leaves out a bug an open
    +change fixes, and `/sdlc:close` deletes it in the `Close` commit, which records it as an
    +`Sdlc-Fixes:` trailer, which is how `/sdlc:retro` counts it fixed.

     skills/bug/SKILL.md    | 62 +++++++++++++++++++++------------------------
     skills/idea/SKILL.md   | 68 +++++++++++++++++++++++---------------------------
     skills/intent/SKILL.md | 39 ++++++++++++++++-------------
     skills/retro/SKILL.md  | 25 +++++++++++--------
     skills/triage/SKILL.md | 26 +++++++++----------
     5 files changed, 107 insertions(+), 113 deletions(-)

### Call 9

Command:
    git diff -U0 -- skills/retro skills/triage; git grep -nE "ship(\.py ship)?.{0,3} (deletes|removes)" -- docs/REFERENCE.md skills/bug skills/intent
Exit: 0
Output:
    -
    -1. `Edit` the register: append each new entry after the last one, and add each related issue to its
    -   entry's `Issue:` line, after the numbers there. If the register doesn't exist, `Write` it at that
    -   path first from `templates["inbox.md"]` in `config`, as it is.
    -2. Commit the register and the verdicts, one `--triaged` per closing verdict, and a `--why` for
    -   each but `resolved`:
    +1. `Write` the approved entries to `<first id>.md` in the folder `config`'s `work.edits` names: a
    +   `Set <id> Issue: <old and new numbers>` line for each related issue's entry, a blank line, then
    +   each new entry, as shown. With verdicts alone, write no file, and leave `--from` out below.
    +2. Commit them, one `--triaged` per closing verdict, and a `--why` for each but `resolved`:
    @@ -197 +195 @@ second file beside it.
    -   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --triaged <N>=<verdict>[:<ref>] --why <N>=<reason>
    +   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --triaged <N>=<verdict>[:<ref>] --why <N>=<reason>
    @@ -200,2 +198,2 @@ second file beside it.
    -   With only verdicts and no entries, the commit is empty, `Triage #N`. It refuses before writing
    -   anything if anything else in the main checkout is uncommitted: say what it printed and stop.
    +   With only verdicts, the commit is empty, `Triage #N`. A refusal writes nothing, as when
    +   anything there is uncommitted: say what it printed and stop.
    docs/REFERENCE.md:1230:each nit's on its `Nits taken in:` line, and ship deletes each.
    docs/REFERENCE.md:1449:git common dir, never in a checkout; `ship` removes it, and one an interrupted ship left stops

## Run 2

Session: 5abb58bf-f210-4ae9-95bd-1b507b5f5c65
Task: mend
Replaced: c70172065f5ffb6b

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/.sdlc/work/553-register-behind-one-interface && ls -R . && cat intent.md spec.md && cat checks.md decisions.md build/round-1.gate.md reviews/round-1/behaviour.md; echo "SDLC_CPUS=$SDLC_CPUS"; git -C ../../.. status --short; git -C ../../.. log --oneline -8
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/.sdlc/work/553-register-behind-one-interface && ls -R . && cat intent.md spec.md && cat checks.md decisions.md build/round-1.gate.md reviews/round-1/behaviour.md; echo "SDLC_CPUS=$SDLC_CPUS"; git -C ../../.. status --short; git -C ../../.. log --oneline -8
Exit: 0
Output:
    # 553 — The register behind one interface, filed through the script

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Every reader of the register already goes through one function, `inbox_entries()` in
    `scripts/sdlc.py`, but its writers don't. `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage` each tell
    the model to `Edit` `.sdlc/work/inbox.md` itself: append an entry after the last one, delete one
    from its heading to the line before the next `## `, change a heading in place, add a
    `Theme:` line after the last `Key: value` line, or add an issue to an `Issue:` line. `/sdlc:retro`
    does the same for its `Priority:` and `Theme:` lines and its new seeds. Only then does
    `sdlc.py inbox-commit` check what the model wrote (`entry_problems()`) and commit it. Close is the
    one writer already in the script: `register_plan()` in `scripts/closing.py` files and retires what
    a change's `entries.md` holds, inside its `Close` commit.

    So the register's shape is a contract the script reads but four skills write by hand, in prose
    ...
    </persisted-output>

### Call 3

Command:
    S=$(mktemp -d /tmp/beh553.XXXXXX) && echo "$S" && cd "$S" && git init -q -b main repo && cd repo && git config user.name t && git config user.email t@example.com && mkdir .sdlc && printf '' > .sdlc/config.toml && printf '.claude/worktrees/\n' > .gitignore && git add -A && git commit -qm init && git worktree add -q .claude/worktrees/001-x -b 001-x && printf '## [2026-12-24-1] [idea] Reopen drafts\n\nA draft closed by mistake should reopen.\n' > "$S/a.md"
Exit: 0
Output:
    /tmp/beh553.MMsGhy
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 4

Command:
    cd /tmp/beh553.MMsGhy/repo/.claude/worktrees/001-x && uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/a.md; echo "exit=$?"; git -C /tmp/beh553.MMsGhy/repo log -1 --format=%B; git -C /tmp/beh553.MMsGhy/repo status --short; git status --short
Exit: 0
Output:
    {
      "commit": "File 2026-12-24-1",
      "entries": [
        {
          "action": "File",
          "id": "2026-12-24-1"
        }
      ],
      "refusals": [],
      "done": [
        "commit"
      ],
      "triaged": [],
      "sha": "b8bbbb0"
    }
    exit=0
    File 2026-12-24-1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 5

Command:
    cd /tmp/beh553.MMsGhy/repo/.claude/worktrees/001-x && uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py entries; echo "exit=$?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py entries 2026-12-24-1; echo "exit=$?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py entries 2026-12-24-9; echo "exit=$?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit; echo "exit=$?"
Exit: 0
Output:
    A draft closed by mistake should reopen.
    exit=0
    ## [2026-12-24-1] [idea] Reopen drafts

    A draft closed by mistake should reopen.
    exit=0
    ⚠  the register has no entry 2026-12-24-9
    exit=1
    {
      "commit": null,
      "entries": [],
      "refusals": [
        "from a change's worktree, give the edits: inbox-commit --from <file>",
        "nothing to record: .sdlc/work/inbox.md is unchanged"
      ],
      "done": []
    }
    exit=1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 6

Command:
    cd /tmp/beh553.MMsGhy && printf '## [2026-12-24-2] [bug] Save drops the title\n\nSeverity: low\n\nSaving a draft drops its title.\n' > b.md; printf 'Set 2026-12-24-1 Priority: high\nUpdate 2026-12-24-2\n\n## [2026-12-24-2] [bug] Save drops the title\n\nSeverity: medium\n\nSaving a draft drops the title.\n\n## [2026-12-24-3] [idea] Archive drafts\n\nOld drafts should be archived.\n' > c.md; printf 'Retire 2026-12-24-9: duplicate\n' > d.md; printf 'Retire 2026-12-24-1: duplicate\nSet 2026-12-24-1 Priority: low\n' > e.md; printf 'Set 2026-12-24-1 Priority:\n' > f.md; printf 'Retire 2026-12-24-3: duplicate\nRetire 2026-12-24-2: fixed\n' > g.md; printf '## [2026-12-24-4] [idea] Pin drafts\n\nPin a draft to the top.\n' > h.md; ls
Exit: 0
Output:
    a.md
    b.md
    c.md
    d.md
    e.md
    f.md
    g.md
    h.md
    repo
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 7

Command:
    cd /tmp/beh553.MMsGhy/repo/.claude/worktrees/001-x; for f in b c d e f g; do echo "== $f"; uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/$f.md; echo "exit=$?"; git -C /tmp/beh553.MMsGhy/repo log -1 --format=%B; git -C /tmp/beh553.MMsGhy/repo status --short; done; uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py entries
Exit: 0
Output:
      "entries": [],
      "refusals": [
        "2026-12-24-3 isn't in the register",
        "Retire 2026-12-24-2: fixed: a bug's reason is one of duplicate|not-a-bug|wontfix|cant-reproduce"
      ],
      "done": []
    }
    exit=1
    File 2026-12-24-2

    ## [2026-12-24-1] [idea] Reopen drafts

    A draft closed by mistake should reopen.

    ## [2026-12-24-2] [bug] Save drops the title

    Severity: low

    Saving a draft drops its title.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 8

Command:
    cd /tmp/beh553.MMsGhy && sed -i '' 's/Severity: medium/Severity: med/' c.md && printf 'Retire 2026-12-24-1: duplicate\nRetire 2026-12-24-2: wontfix\n' > g.md && cd repo/.claude/worktrees/001-x && uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/c.md; echo "exit=$?"; git -C /tmp/beh553.MMsGhy/repo log -1 --format=%B; cd /tmp/beh553.MMsGhy/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/f.md; echo "exit=$?"; git log -1 --format=%B; uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py entries; uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/g.md; echo "exit=$?"; git log -1 --format=%B; git status --short
Exit: 0
Output:
        },
        {
          "action": "Retire",
          "id": "2026-12-24-2"
        }
      ],
      "refusals": [],
      "done": [
        "commit"
      ],
      "triaged": [],
      "sha": "6535256"
    }
    exit=0
    Retire 2026-12-24-1, 2026-12-24-2

    Reason 2026-12-24-1: duplicate

    Sdlc-Retired: 2026-12-24-2 severity=med reported=2026-12-24 reason=wontfix
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 9

Command:
    cd /tmp/beh553.MMsGhy/repo && printf '#!/bin/sh\nexit 1\n' > .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit && uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/h.md; echo "exit=$?"; git log -1 --format=%s; git status --short; ls /tmp/beh553.MMsGhy/h.md; rm .git/hooks/pre-commit; uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py retro-commit --from /tmp/beh553.MMsGhy/h.md; echo "exit=$?"; git log -1 --format=%B; git show --stat --format= HEAD; git status --short
Exit: 0
Output:
    /tmp/beh553.MMsGhy/h.md
    {
      "commit": "Retrospective 2026-12-24",
      "paths": [
        ".sdlc/retros/2026-12-24.md",
        ".sdlc/work/inbox.md"
      ],
      "refusals": [],
      "done": [
        "commit"
      ],
      "sha": "05aec8a"
    }
    exit=0
    Retrospective 2026-12-24

     .sdlc/retros/2026-12-24.md | 215 +++++++++++++++++++++++++++++++++++++++++++++
     .sdlc/work/inbox.md        |   4 +
     2 files changed, 219 insertions(+)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 10

Command:
    cd /tmp/beh553.MMsGhy && printf 'Retire 2026-12-24-3: duplicate\n' > i.md && cd repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py retro-commit --from /tmp/beh553.MMsGhy/i.md; echo "exit=$?"; git log -1 --format=%s; git status --short
Exit: 0
Output:
    {
      "commit": "Retrospective 2026-12-24",
      "paths": [],
      "refusals": [
        ".sdlc/retros/2026-12-24.md already exists: retro-commit writes the report itself",
        "Retrospective 2026-12-24 is already on main (05aec8a): one a day",
        "Retire 2026-12-24-3: a retrospective files seeds and sets their rank; /sdlc:idea or /sdlc:bug does the rest"
      ],
      "done": []
    }
    exit=1
    Retrospective 2026-12-24
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 11

Command:
    git diff -U1 -- docs/REFERENCE.md docs/CONTRIBUTING.md docs/PROCESS.md AGENTS.md .sdlc/config.toml skills/bug skills/intent; git diff -U0 -- skills/retro skills/triage
Exit: 0
Output:
    diff --git a/AGENTS.md b/AGENTS.md
    index 50999ebc..6eaee43e 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -73,23 +73,21 @@ answers to the guides, read block by block (`doc_units()`). REFERENCE.md, *The d

    -**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
    -`upstream.py`, `pull_review.py`, `pr_reading.py`, `metrics.py`, `indicators.py`, `run_records.py`
    -and the trackers are loaded by path, never imported: `uv run --script` and the tests put different
    -directories on `sys.path`.
    -`retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
    -branch's CI), `pr_reading.py` (a proposed change's pull request as GitHub has it), `upstream.py` (a
    -bug filed on the plugin's repo) and `pull_review.py` (a teammate's pull request, reviewed) are bound
    -to a live view of `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's
    -stand-in reaches them;
    -`board.py` loads only when `board` runs. The factory's `landing.py`, `train.py` and
    -`patch_round.py` are bound the same way to `factory.py`'s, as `factory.<name>`, and reach each
    -other through it (`factory.train.<name>`). `metrics.py`, `indicators.py` and `run_records.py`
    ...
    </persisted-output>

### Call 12

Command:
    git grep -nE "ship(\.py ship)?.{0,3} (deletes|removes)" -- docs/REFERENCE.md skills/bug skills/intent; for n in idea bug triage retro; do echo "$n $(git show HEAD:skills/$n/SKILL.md | wc -c) $(wc -c < skills/$n/SKILL.md)"; done
Exit: 0
Output:
    docs/REFERENCE.md:1230:each nit's on its `Nits taken in:` line, and ship deletes each.
    docs/REFERENCE.md:1449:git common dir, never in a checkout; `ship` removes it, and one an interrupted ship left stops
    idea    14013    13151
    bug    18466    17995
    triage    13506    13484
    retro    45143    45112

### Call 13

Command:
    cd /tmp/beh553.MMsGhy/repo && mkdir -p .sdlc/reports/register && cp /tmp/beh553.MMsGhy/h.md .sdlc/reports/register/2026-12-24-4.md && cd .claude/worktrees/001-x && uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/repo/.sdlc/reports/register/2026-12-24-4.md; echo "exit=$?"; ls /tmp/beh553.MMsGhy/repo/.sdlc/reports/register; git -C /tmp/beh553.MMsGhy/repo status --short; git -C /tmp/beh553.MMsGhy/repo show b8bbbb0:.sdlc/work/inbox.md
Exit: 0
Output:
    > something a change may grow from, and its tag is its kind: `[idea]` a change someone proposes,
    > `[bug]` something already shipped that is broken, `[nit]` a finding `/sdlc:ship` (or the
    > factory's landing) approved unfixed. Each is a `## [YYYY-MM-DD-n] [idea] <title>` heading, its id the day it came in and a
    > count from `sdlc.py next-entry`, then a few lines on why and where it came from. A `[bug]` has
    > `Severity:` (a word from the process doc), `Paths:` and, once confirmed, `Introduced by:
    > NNN-slug` lines; a `[nit]` has `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: NNN-slug
    > (pass)` lines. An idea or a bug may carry a `Theme:` line, which groups it with others in
    > status, and a `Priority: high` or `Priority: low` line, which puts it before or after everything
    > else. A seed that must wait for others carries an `After: <id>, <id>` line. An entry is
    > named by its id, written bare, or by its title, quoted. `/sdlc:status` reads the tags and those
    > lines to put forward what's next. `/sdlc:intent` promotes a seed into a change, whose type
    > (`feature`, `fix`, `refactor`, `docs`, `chore`…, listed in the process doc) its kind suggests;
    > the open change's `idea:` line marks the seed taken, with no edit here, and that change's commit
    > deletes the entry, and history keeps it. An idea tagged `[building]`, which older versions
    > wrote, reads as taken too. A `[seed]` tag, from before ideas had their own, reads as `[idea]`.

    ## [2026-12-24-1] [idea] Reopen drafts

    A draft closed by mistake should reopen.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

### Call 14

Command:
    cd /tmp/beh553.MMsGhy/repo && printf '## [2026-12-24-5] [idea] Sort drafts\n\nSort drafts by date.\n' > .sdlc/reports/register/2026-12-24-5.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/scripts/sdlc.py inbox-commit --from /tmp/beh553.MMsGhy/repo/.sdlc/reports/register/2026-12-24-5.md; echo "exit=$?"; ls .sdlc/reports/register; git status --short
Exit: 0
Output:
    {
      "commit": "File 2026-12-24-5",
      "entries": [
        {
          "action": "File",
          "id": "2026-12-24-5"
        }
      ],
      "refusals": [],
      "done": [
        "commit"
      ],
      "triaged": [],
      "sha": "6b3cb55"
    }
    exit=0
    2026-12-24-4.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/553-register-behind-one-interface

