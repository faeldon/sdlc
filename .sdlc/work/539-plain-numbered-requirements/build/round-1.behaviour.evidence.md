# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 987dfba3-3670-40a4-af34-08727568ec52
Task: review

### Call 1

Command:
    ls -R .sdlc/work/539-plain-numbered-requirements && cat .sdlc/work/539-plain-numbered-requirements/{intent,spec,checks,decisions}.md; cat .sdlc/work/539-plain-numbered-requirements/build/round-1.gate.md; git log --oneline main..HEAD; git diff main --stat; echo $SDLC_CPUS
Exit: 75
Output:
    539-plain-numbered-requirements: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 2

Command:
    ls -R .sdlc/work/539-plain-numbered-requirements && cat .sdlc/work/539-plain-numbered-requirements/{intent,spec,checks,decisions}.md; cat .sdlc/work/539-plain-numbered-requirements/build/round-1.gate.md; git log --oneline main..HEAD; git diff main --stat; echo $SDLC_CPUS
Exit: 75
Output:
    539-plain-numbered-requirements: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 3

Command:
    git diff main -- plugins tests docs
Exit: 75
Output:
    539-plain-numbered-requirements: the machine's slots stayed short for 303.1s, so the command didn't run

## Run 2

Session: 987dfba3-3670-40a4-af34-08727568ec52
Task: mend
Replaced: e3b0c44298fc1c14

### Call 1

Command:
    ls -R .sdlc/work/539-plain-numbered-requirements; git log --oneline main..HEAD; git status --short; git diff main --stat; echo $SDLC_CPUS
Exit: 0
Output:
     plugins/factory/README.md                |   14 +-
     plugins/factory/scripts/factory.py       |   86 +-
     plugins/factory/skills/build/answers.md  |    3 +-
     plugins/factory/skills/instruct/SKILL.md |   13 +-
     scripts/closing.py                       |  769 +-----------------
     scripts/run_records.py                   |   33 -
     scripts/sdlc.py                          |  611 ++++++---------
     skills/publish/SKILL.md                  |    6 +-
     skills/release/SKILL.md                  |   14 -
     skills/release/pull-request.md           |   84 --
     skills/status/SKILL.md                   |    7 +-
     tests/test_factory_loop.py               |   90 +++
     tests/test_modules.py                    |   13 +-
     tests/test_proposal_lifecycle.py         |    1 -
     tests/test_release_lifecycle.py          |  350 ---------
     tests/test_release_pull_request.py       | 1259 ------------------------------
     tests/test_skills.py                     |   66 +-
     tests/test_supervisor.py                 |   81 +-
     25 files changed, 632 insertions(+), 3136 deletions(-)
    1

### Call 2

Command:
    git diff HEAD -- plugins tests docs; cat .sdlc/work/539-plain-numbered-requirements/runs/owed.md
Exit: 0
Output:
    <persisted-output>
    Output too large (37.9KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-539-plain-numbered-requirements/987dfba3-3670-40a4-af34-08727568ec52/tool-results/blkf3vuu4.txt

    Preview (first 2KB):
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 1ea42264..c2c6b30e 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -80,7 +80,7 @@ graph LR
     - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated). Specified: `plugins/factory/README.md`. Depends on: `change
     - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
     - **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`).
    ...
    </persisted-output>

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_loop.py -k "plain or keeps_a_plain or amend or rewrite or move" tests/test_supervisor.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 90%]
    ........                                                                 [100%]
    80 passed in 39.13s

### Call 4

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py -k instruct
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............................                                             [100%]
    28 passed in 0.40s

### Call 5

Command:
    grep -n "REQ_ID_RE\|requirement_items(\|def move_spec" -A2 plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py | head -90; grep -n "def requirements" -A30 scripts/metrics.py; git log --all --diff-filter=A --format='%h %s' -- '.sdlc/work/53[3457]-*/spec.md' | head
Exit: 0
Output:
    2186-            m = regex.match(line)
    2187-            if m:
    2188-                current = f"R{m.group(1)}"
    2189-                body = line.strip()
    2190-                body = re.sub(r"^[-*+]\s+", "", body).removeprefix("**")
    2191-                found.setdefault(current, []).append(body)
    2192-            elif current and (not line.strip() or line[:1].isspace()):
    2193-                found[current].append(line)
    2194-            else:
    2195-                current = None
    2196-        return {k: " ".join(" ".join(v).split()) for k, v in found.items()}
    2197-
    2198-    return items(REQ_ITEM_RE) or items(REQ_PLAIN_RE)
    2199-
    3e1543e45 A change in review can be picked up on another machine from its remote branch
    9afdf5288 A change in review can be picked up on another machine from its remote branch
    b3865d706 Release lands through a pull request when the repo lands changes that way
    a56b38220 The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes
    e6b6e46a4 Close takes a teammate's fixups on a change's pull request into its commit
    4a788c17a A change in review can be picked up on another machine from its remote branch

### Call 6

Command:
    S=$(mktemp -d); echo $S; cat > $S/hist.py <<'EOF'
    import importlib.util, subprocess, sys
    def load(n,p):
        s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); sys.modules[n]=m; s.loader.exec_module(m); return m
    f=load("factory","plugins/factory/scripts/factory.py")
    mt=load("metrics","scripts/metrics.py")
    git=lambda *a: subprocess.run(["git",*a],capture_output=True,text=True,encoding="utf-8").stdout
    raw=git("log","--all","--raw","--no-abbrev","--format=","--","*spec.md")
    blobs={}
    for l in raw.splitlines():
        p=l.split()
        if l.startswith(":") and l.endswith("spec.md") and "work/" in l and set(p[3])!={"0"}: blobs[p[3]]=p[-1]
    plain=0; bad=[]
    for b,path in blobs.items():
        t=git("cat-file","blob",b)
        it=f.requirement_items(t)
        if not it or not it[0]["plain"]: continue
        plain+=1
        ids=[x["id"] for x in it]
        if ids!=list(mt.requirements(t)) or len(set(ids))!=len(ids): bad.append((path,"ids",ids,list(mt.requirements(t))))
        for x in it:
            if x["moved"] or x["dropped"] or ids.count(x["id"])!=1: continue
            for kind,out in (("change",f.rewrite_spec(t,x["id"],"change","R1. new words","D99")),("drop",f.rewrite_spec(t,x["id"],"drop",None,"D99")),("move",f.move_spec(t,x["id"],"D99"))):
                if out is None or [y["id"] for y in f.requirement_items(out)]!=ids: bad.append((path,kind,x["id"]))
        out,k=f.amend_spec(t,"An added thing.","D99")
        after=[y["id"] for y in f.requirement_items(out)]
        if after!=ids+[k] or list(mt.requirements(out))!=after: bad.append((path,"amend",k,after[-3:]))
    print("spec blobs",len(blobs),"plain",plain,"bad",len(bad))
    for b in bad[:30]: print(b)
    EOF
    uv run --group dev python $S/hist.py
Exit: 0
Output:
    <tmp>/tmp.qAipbxBs6N
    spec blobs 279 plain 21 bad 0

### Call 7

Command:
    cat > $TMPDIR/edge539.py <<'EOF'
    import importlib.util, sys
    def load(n,p):
        s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); sys.modules[n]=m; s.loader.exec_module(m); return m
    f=load("factory","plugins/factory/scripts/factory.py")
    spec="## Requirements\n\n1. Saving keeps a draft,\n   across restarts.\n2. The list reads well:\n   - on a phone\n\n3. A draft has a date.\n\n## Verification\n\n- test\n"
    print([x["id"] for x in f.requirement_items(spec)])
    print(f.amend_spec(spec,"A draft can be deleted.","D1")[0])
    print(f.rewrite_spec(spec,"R2","change","The list is sorted.","D2"))
    print(f.rewrite_spec(spec,"R1","drop",None,"D3"))
    print(f.move_spec(spec,"R2","D4"))
    EOF
    uv run --group dev python $TMPDIR/edge539.py; uv run --quiet --script plugins/factory/scripts/factory.py instruct --help
Exit: 0
Output:
    usage: factory.py instruct [-h] [--close S<n> | --list | --set S<n> | --hook]
                               [--names NAMES] [--rank RANK]
                               [--clear {check,name}] [--clarified]

    options:
      -h, --help            show this help message and exit
      --close S<n>          close an open line, as the person says
      --list                print the open lines, writing nothing
      --set S<n>            re-rank a line, or change its check words or name
      --hook                after a context summary: point the session back to
                            prompts/orienting.md and the open lines, writing
                            nothing
      --names NAMES         the change numbers or seed ids it names, comma-
                            separated (optional)
      --rank RANK           1 at the top; with --set, `none` unranks it
      --clear {check,name}  with --set, the part to set to none; give it twice for
                            both
      --clarified           the words file holds a text the person approved as
                            shown, and .sdlc/reports/instruction-from.md their own
                            words

### Call 8

Command:
    uv run --group dev python <tmp>/tmp.qAipbxBs6N/hist.py
Exit: 0
Output:
    spec blobs 279 plain 21 bad 0

### Call 9

Command:
    uv run --group dev python $TMPDIR/edge539.py
Exit: 0
Output:
    3. A draft has a date.

    ## Verification

    - test

    ## Requirements

    1. Saving keeps a draft,
       across restarts.
    2. Moved to Verification by D4: the person checks it, not the factory.
       - on a phone

    3. A draft has a date.

    ## Verification

    - test

    - R2 (moved by D4), the person's to check: The list reads well:

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_supervisor.py -k "clear or set or flag"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................                                                [100%]
    25 passed in 6.62s

