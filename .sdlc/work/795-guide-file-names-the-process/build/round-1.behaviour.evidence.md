# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8b79968-2d0e-4a26-956d-7d1c53852686
Task: review

### Call 1

Command:
    cd .sdlc/work/795-guide-file-names-the-process && ls; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff 332fcbe78a55060dd33e8d66fe5be4d846efd18d --stat | tail -20
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 374.4s, ended 2026-12-31T05:03:05Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
     .sdlc/setup.json                       |   1 +
     AGENTS.md                              |   7 ++
     README.md                              |   3 +-
     docs/FEATURES.md                       |   1 +
     docs/REFERENCE.md                      |  46 ++++++--
     evals/fixtures/set-up/change/AGENTS.md |   7 ++
     scripts/sdlc.py                        | 156 ++++++++++++++++++++++----
     skills/setup/drafts.md                 |  14 ++-
     skills/uninstall/SKILL.md              |   3 +-
     tests/test_readiness.py                | 194 +++++++++++++++++++++++++++++++++
     tests/test_setup_lifecycle.py          |  67 +++++++++++-
     11 files changed, 469 insertions(+), 30 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/795-guide-file-names-the-process && uv run --quiet --script scripts/sdlc.py readiness | python3 -c "import sys,json;d=json.load(sys.stdin);print(d.get('passage'));print([i for i in d['items'] if 'passage' in str(i)]);print(d['complete'])"; 
    for s in "skills/setup/drafts.md" "docs/REFERENCE.md" "AGENTS.md" "docs/FEATURES.md"; do echo $s; done
    # run check greps read-only (just grep, no writes)
    grep -qzE 'Should[[:space:]]+`<passage\.target>`[[:space:]]+say[[:space:]]+that[[:space:]]+changes[[:space:]]+here[[:space:]]+start[[:space:]]+with[[:space:]]+`/sdlc:intent`\?[[:space:]]+\(yes[[:space:]]+/[[:space:]]+no\)' skills/setup/drafts.md; echo a$?
    grep -qzE 'guide_passage[[:space:]]+=[[:space:]]+false' skills/setup/drafts.md; echo b$?
    grep -qzE 'asked[[:space:]]+at[[:space:]]+setup' skills/setup/drafts.md; echo c$?
    grep -qzE 'drafts[[:space:]]+`passage\.text`[[:space:]]+into[[:space:]]+`passage\.target`' skills/setup/drafts.md; echo d$?
    grep -qzE 'only[[:space:]]+imports[[:space:]]+it' skills/setup/drafts.md; echo e$?
    grep -qzE 'keeps[[:space:]]+`/sdlc:intent`' skills/setup/drafts.md; echo f$?
    grep -qzE 'guide_passage[[:space:]]+=[[:space:]]+true[[:space:]]+#' docs/REFERENCE.md; echo g$?
    grep -qzE '\*\*The[[:space:]]+guide[[:space:]]+passage\.\*\*' docs/REFERENCE.md; echo h$?
    grep -qzE '##[[:space:]]+Changes[[:space:]]+go[[:space:]]+through[[:space:]]+sdlc' docs/REFERENCE.md; echo i$?
    grep -qzE '`passage`[[:space:]]+item' docs/REFERENCE.md; echo j$?
    grep -qzE '`docs\.guide_passage[[:space:]]+=[[:space:]]+false`' docs/REFERENCE.md; echo k$?
    grep -qzE 'only[[:space:]]+imports' docs/REFERENCE.md; echo l$?
    grep -qzE 'the[[:space:]]+passage.s[[:space:]]+lines' docs/REFERENCE.md; echo m$?
    grep -qzE '##[[:space:]]+Changes[[:space:]]+go[[:space:]]+through[[:space:]]+sdlc' AGENTS.md; echo n$?
    grep -qzE 'A[[:space:]]+change[[:space:]]+to[[:space:]]+this[[:space:]]+repo.s[[:space:]]+code,[[:space:]]+config[[:space:]]+or[[:space:]]+tooling[[:space:]]+starts[[:space:]]+with[[:space:]]+`/sdlc:intent`,[[:space:]]+which[[:space:]]+sizes[[:space:]]+it[[:space:]]+and' AGENTS.md; echo o$?
    grep -qzE 'opens[[:space:]]+it[[:space:]]+as[[:space:]]+a[[:space:]]+change\.[[:space:]]+Only[[:space:]]+a[[:space:]]+Tier[[:space:]]+0[[:space:]]+change' AGENTS.md; echo p$?
    grep -qzE '`\.sdlc/SDLC\.md`[[:space:]]+has[[:space:]]+the[[:space:]]+tiers\.[[:space:]]+Asked[[:space:]]+for[[:space:]]+work[[:space:]]+with[[:space:]]+no[[:space:]]+word[[:space:]]+about[[:space:]]+the[[:space:]]+process,[[:space:]]+offer[[:space:]]+`/sdlc:intent`' AGENTS.md; echo q$?
    grep -qzE 'first,[[:space:]]+and[[:space:]]+go[[:space:]]+without[[:space:]]+it[[:space:]]+only[[:space:]]+when[[:space:]]+told[[:space:]]+to\.' AGENTS.md; echo r$?
    grep -qzE '\*\*`guide[[:space:]]+passage`\*\*:.*Specified:[[:space:]]+`docs/REFERENCE\.md`\.[[:space:]]+Depends[[:space:]]+on:[[:space:]]+`/sdlc:setup`' docs/FEATURES.md; echo s$?
Exit: 0
Output:
    docs/FEATURES.md
    a0
    b0
    c0
    d0
    e0
    f0
    g0
    h0
    i0
    j0
    k0
    l0
    m0
    n0
    o0
    p0
    q0
    r0
    s0

### Call 3

Command:
    S=$PWD/scripts/sdlc.py; d=$(mktemp -d) && cd $d && git init -q && printf '@docs/GUIDE.md\n' > CLAUDE.md && mkdir docs && echo "# guide" > docs/GUIDE.md && git add -A && git -c user.email=a@b -c user.name=a commit -qm i && uv run --quiet --script $S readiness | python3 -c "import sys,json;d=json.load(sys.stdin);print(d['passage']['target'],d['passage']['present'],[i for i in d['items'] if i['name']=='passage'],d['complete'])"; mkdir -p .sdlc; printf '[docs]\nguide_passage = false\n' > .sdlc/config.toml; uv run --quiet --script $S readiness | python3 -c "import sys,json;d=json.load(sys.stdin);print([i for i in d['items'] if i['name']=='passage'])"; printf '[docs]\nguide_passage = "no"\n' > .sdlc/config.toml; uv run --quiet --script $S config 2>&1 | tail -3
Exit: 0
Output:
    docs/GUIDE.md None [{'name': 'passage', 'status': 'missing', 'detail': 'no guide file says changes start with /sdlc:intent: setup offers the passage for docs/GUIDE.md', 'required': False}] False
    [{'name': 'passage', 'status': 'ok', 'detail': 'left out: `docs.guide_passage = false`', 'required': False}]
        "docs.process: .sdlc/SDLC.md doesn't exist"
      ]
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/795-guide-file-names-the-process

