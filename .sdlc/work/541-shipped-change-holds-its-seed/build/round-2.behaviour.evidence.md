# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 76c58f99-266e-4434-8ef3-678c62864055
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed/.sdlc/work/541-shipped-change-holds-its-seed; ls -R .; cat intent.md spec.md checks.md decisions.md reviews/round-1/behaviour.md build/round-2.gate.md; git -C .. log --oneline -5
Exit: 0
Output:
        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    24055f1d Close 535-checkout-from-remote
    db9e8620 A change in review can be picked up on another machine from its remote branch
    e3861269 Close 534-release-through-a-pull-request
    b3865d70 Release lands through a pull request when the repo lands changes that way
    5620207e File 2026-12-23-15

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed && git status --short && git diff main --stat -- . ':!.sdlc' && git diff main -- docs/REFERENCE.md && cat .sdlc/work/541-shipped-change-holds-its-seed/build/round-2.files; grep -n "Verdict\|^GATE\|Scope" .sdlc/work/541-shipped-change-holds-its-seed/build/round-2.gate.md
Exit: 0
Output:
     loop died says it was interrupted. A card autopilot opened carries an `autopilot` mark. The
     header's Seeds button counts the seeds you could start now (each ready idea and bug, and each
    -open nit, that no open change builds: `status --json`'s `next_up.startable`, while the themes
    -`/sdlc:status` prints still list every open seed), and a click on it opens the register in a
    +open nit, that no change holds, whether open or shipped and not yet closed: `status --json`'s
    +`next_up.startable`, while the themes `/sdlc:status` prints still list every open seed), and a click on it opens the register in a
     drawer from the left as `status --all` ranks and groups it, never ranked again. Its filters, `All`,
     `Ready to build` and `Needs a decision`, each with its count, show the seeds of that group, a nit
     counted ready; the one `status` recommends next is named at the top, its command with a copy
    5b15297108d063a08465a2ad9b7c63552487928b4fa0b100d701c02529f665d6  .sdlc/setup.json
    cf178c7cd5a03fc8e1c445b06e3525f270ffee238c83a6c1337a38cc69754d0c  docs/REFERENCE.md
    0e65fc94532e588605dc5b86d5a1dd5384163ed782b6d6ac126188fe005f414a  guide/process.md
    a6b6c64a5eb69b089740145934f2914620017008a432910e06dbe6f3f60bc12e  scripts/board.py
    e898d578e8210e064b7b991f940b23bf606bb5cc84817f0a58cad51ea4ef36de  scripts/sdlc.py
    af8eccc074c37e07440348696e7c4ad6b14576b41a065cff069ca52f99c9336b  tests/test_board.py
    9bdb32198bc0be84f24727ee063e7b6c4f7f2291b4e2898342231bf54fcb2f95  tests/test_next_up.py
    26317597e24ff9387ade6f3536c035dbeda36c3427f687caed2936f0233ffd56  tests/test_sdlc.py
    1:GATE: PASS
    5:Verdict: PASS
    7:Scope: round

### Call 3

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main . && git config user.email t@example.com && git config user.name T && mkdir -p .sdlc/work && printf '# Ideas\n\nSeeds.\n\n## [2026-10-01-1] [idea] Reopen drafts\n\nWhy.\n\n## [2026-10-02-1] [idea] Share drafts\n\nWhy.\n' > .sdlc/work/inbox.md && git add . && git commit -qm init && git worktree add -q -b 009-reopen-drafts .claude/worktrees/009-reopen-drafts && mkdir -p .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts && printf -- '---\nid: 009\nslug: reopen-drafts\ntier: 1\nstage: shipped\ncreated: 2026-10-04\nupdated: 2026-10-04\nidea: 2026-10-01-1\n---\n\n# 009\n' > .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts/intent.md && W=<path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed && uv run --quiet --script "$W"/scripts/sdlc.py status --all && uv run --quiet --script "$W"/scripts/sdlc.py status --json | python3 -I -c 'import json,sys; d=json.load(sys.stdin); n=d["next_up"]; print(n["seeds"]); print(n["startable"], [i["id"] for i in n["items"]])'
Exit: 75
Output:
    541-shipped-change-holds-its-seed: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 4

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 1.06s

### Call 5

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main . && git config user.email t@example.com && git config user.name T && mkdir -p .sdlc/work && printf '# Ideas\n\nSeeds.\n\n## [2026-10-01-1] [idea] Reopen drafts\n\nWhy.\n\n## [2026-10-02-1] [idea] Share drafts\n\nWhy.\n' > .sdlc/work/inbox.md && git add . && git commit -qm init && git worktree add -q -b 009-reopen-drafts .claude/worktrees/009-reopen-drafts && mkdir -p .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts && printf -- '---\nid: 009\nslug: reopen-drafts\ntier: 1\nstage: shipped\ncreated: 2026-10-04\nupdated: 2026-10-04\nidea: 2026-10-01-1\n---\n\n# 009\n' > .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts/intent.md && W=<path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed && uv run --quiet --script "$W"/scripts/sdlc.py status --all && uv run --quiet --script "$W"/scripts/sdlc.py status --json | python3 -I -c 'import json,sys; d=json.load(sys.stdin); n=d["next_up"]; print(n["seeds"]); print(n["startable"], [i["id"] for i in n["items"]])'
Exit: 0
Output:
    ■ Landing: 1
        009  reopen-drafts                → /sdlc:close 009

    ■ Next up: 1
        (no theme)
          idea  Share drafts  (82d)  → /sdlc:intent 2026-10-02-1
        1 being built
          2026-10-01-1 Reopen drafts — 009-reopen-drafts

    ■ Problems: 4
        ⚠  .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts: intent.md: no `## Problem` section. /sdlc:intent Step 1 — Interview (Problem) supplies it.
        ⚠  .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.

    ■ Needs you: 0
        nothing
    {'2026-10-01-1': {'state': 'building', 'change': '009-reopen-drafts', 'after': [], 'depends_on': []}, '2026-10-02-1': {'state': 'ready', 'change': None, 'after': [], 'depends_on': []}}
    1 ['2026-10-02-1']
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed

