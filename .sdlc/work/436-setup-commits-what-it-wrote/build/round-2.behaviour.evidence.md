# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 673c22d5-4949-46f9-90fc-02a5baaf4430
Task: review

### Call 1

Command:
    cat .sdlc/work/436-setup-commits-what-it-wrote/spec.md | head -80; ls .sdlc/work/436-setup-commits-what-it-wrote .sdlc/work/436-setup-commits-what-it-wrote/build; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    .sdlc/work/436-setup-commits-what-it-wrote:
    build
    checks.md
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/436-setup-commits-what-it-wrote/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    cat .sdlc/work/436-setup-commits-what-it-wrote/checks.md; cat .sdlc/work/436-setup-commits-what-it-wrote/build/round-2.gate.md | head -20; git status --short | head; grep -n "setup-commit" AGENTS.md | head; sed -n 595,615p docs/REFERENCE.md
Exit: 0
Output:
    then `project`, then `user`), without the network. When the installed one is newer, setup says
    `restart first: this session runs <running>, <installed> is installed` and drafts nothing. When it
    can't tell (`restart_first: null`), setup goes on.

    **`.sdlc/setup.json`** is setup's record, written by `sdlc.py record` each time setup writes, and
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
    a change's worktree, with no base branch or the main checkout off it, for a path that isn't
    setup's (anything under `.sdlc/work/` included) or that holds staged changes, and when nothing

### Call 3

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_setup_lifecycle.py -k setup_commit 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 5.86s

### Call 4

Command:
    grep -c 'it never commits\|commits nothing\|The human commits' skills/setup/SKILL.md; grep -c 'never commits: it ends' README.md; grep -n 'setup-commit' docs/PROCESS.md | head -3; sed -n 250,262p AGENTS.md
Exit: 0
Output:
    0
    0
    21:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet<br/>writes: .sdlc/config.toml, the process and review docs"]
    same change. `git.attribution` has no default on purpose: unset is a question setup asks.
    `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
    true skips a host's setup without a word. The `setup` case's fixture must stay complete
    (`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
    refuses. Setup's one yes also commits what it wrote, through `setup-commit`
    (`cmd_setup_commit()`): one commit on the base branch in the main checkout, under `_main_lock()`,
    of the named paths that changed and `.sdlc/setup.json` alone, staged by literal pathspec, never
    the tree whole, and only paths `setup_writable()` allows, never one under `work_rel()` (the
    register stays `inbox-commit`'s and close's). Its subject is `SETUP_SUBJECTS`' and its message
    nothing else, no trailer; every refusal is found before anything is staged, and a commit git
    refuses is unstaged again. It never pushes and is never in `READ_ONLY`; its `--check`, run before
    setup's question, writes nothing, so it is no write before a WAIT. REFERENCE.md, *After an
    update*; `cmd_record()`, `cmd_readiness()`.

