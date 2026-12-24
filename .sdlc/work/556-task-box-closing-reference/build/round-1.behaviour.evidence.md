# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f371effc-8d87-42e2-b06a-6f7e2b5303a5
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/556-task-box-closing-reference; ls .sdlc/work/556-task-box-closing-reference . ; ls -R .sdlc/work/556-task-box-closing-reference; git log --oneline main..HEAD; git diff --stat main...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
    .sdlc/work/556-task-box-closing-reference/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/556-task-box-closing-reference/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    session-start.jsonl
    step.md
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/556-task-box-closing-reference/.sdlc/work/556-task-box-closing-reference; cat intent.md build/round-1.gate.md build/round-1.md build/round-1.files build/round-1.evidence.md; ls ..; git -C .. status --short
Exit: 0
Output:
        skills/intent/SKILL.md:205:goes on a `Nits taken in: <id>, <id>` line in the **Approach**; an id written anywhere else is
        skills/intent/batch.md:41:A nit in a group is taken in: a Tier 1 puts its id on a `Nits taken in:` line in its Approach, a
        skills/spec/SKILL.md:85:  requirement, and its id goes on the section's `Nits taken in: <id>, <id>` line; an id written
        docs/REFERENCE.md:853:- **`close`**, the same at ship's bar, and each entry the change's `entries.md` holds, only before
        docs/REFERENCE.md:995:<reason>` line) is held in the change's own `.sdlc/work/NNN-slug/entries.md`, committed with it, and
        docs/REFERENCE.md:1004:uncommitted edits, and `/sdlc:drop` while `entries.md` holds an entry, which a drop would never
        docs/REFERENCE.md:1036:`entries.md`), which its change retires at ship. An entry an open change builds or fixes (its
        docs/REFERENCE.md:1138:register and every change's `entries.md`, and every commit that ever held either, so an id is never
        docs/REFERENCE.md:1314:<path>[, <path>…]: <title>`, which the landing holds in the change's `entries.md` for close to
        docs/REFERENCE.md:2966:  its yes holds it in the change's `entries.md`, once for the change and its `D<n>`, a bug with
        plugins/factory/skills/decide/SKILL.md:99:    The landing holds it in the change's `entries.md`, and close files it in the register.
        plugins/factory/skills/land/SKILL.md:269:  person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
        plugins/factory/skills/land/SKILL.md:283:  line to `entries.md` for each open nit on a `Nits taken in:` line in its intent's Approach or
        plugins/factory/skills/land/SKILL.md:286:  change's branch never edits the register: close files what `entries.md` holds, and retires the

    556-task-box-closing-reference
    inbox.md
     M ../../scripts/trackers/github.py
     M ../../tests/test_pull_request.py
    ?? 556-task-box-closing-reference/

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/556-task-box-closing-reference; git diff; sed -n 40,110p scripts/trackers/github.py; sed -n 370,420p scripts/trackers/github.py
Exit: 0
Output:
            GitHub's reason when auto-merge stays off, which is never a failure; `error` why there is no
            pull request. A None `title` leaves an open one's text as it is. With `withdraw`, a reason,
            it closes the open one with that comment instead, and having none is fine, `number` None
            then. It never merges, approves or reviews."""
            out = {"number": None, "url": None, "auto_merge": False, "why": None, "error": None}
            branch, base = change["branch"], change["base"]
            listed = self._gh(
                "pr", "list", "--head", branch, "--state", "open", "--json",
                "number,url,id,isCrossRepository,baseRefName,autoMergeRequest",
            )  # fmt: skip
            try:
                found = json.loads(listed.stdout) if listed.returncode == 0 else None
            except json.JSONDecodeError:
                found = None
            if found is None:
                return {**out, "error": f"gh pr list failed: {listed.stderr.strip()}"}
            # A fork can hold a branch of the same name: only this repo's own is the change's.
            pr = next((p for p in found if not p.get("isCrossRepository")), None)
            if change.get("withdraw"):
                if pr is None:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/556-task-box-closing-reference; uv run --group dev pytest tests/test_pull_request.py -q -k defused 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 48%]
    ........................................................................ [ 97%]
    ....                                                                     [100%]
    148 passed, 329 deselected in 0.44s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/556-task-box-closing-reference; uv run --group dev python -I - <<'E'
    import sys,time,itertools
    sys.dont_write_bytecode=True
    import importlib.util
    s=importlib.util.spec_from_file_location("g","scripts/trackers/github.py");g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
    d=g.Tracker.defused
    print(repr(d("Fixes:\n- [ ] #12")))
    n=0;bad=[]
    for m in ["-","+","*","1.","1)","> -",">- ","  -","\t*","> > *"]:
      for b in ["[ ]","[x]","[X]"]:
        for r in ["#12","o/r#12","gh-12","https://github.com/o/r/issues/12"]:
          for kw in ["Fixes:","closes","Resolved:"]:
            t=f"{kw}\n{m} {b} {r}";o=d(t);n+=1
            if o!=f"{kw}\n{m} {b} `{r}`" or d(o)!=o or o.replace("`","")!=t: bad.append((t,o))
    print(n,len(bad),bad[:5])
    for t in ["see\n- [ ] #12","Fixes:\n- [the bug](https://github.com/o/r/issues/12)","Fixes:\n-\t[x]\t#12","Fixes:\n- [ ]  #1\n- [ ] #2","## Fixes\n\n- [ ] #12"]:
      print(repr(t),"->",repr(d(t)))
    for u in ["* ","* [ ] ","**","> * ","- [ ] ","\n","\n* ","[x] "]:
      t0=time.time();d("fixes\n"+u*5000+"z");print(repr(u),round(time.time()-t0,3))
    E
    git status --short
Exit: 0
Output:
    'Fixes:\n- [ ] `#12`'
    360 0 []
    'see\n- [ ] #12' -> 'see\n- [ ] #12'
    'Fixes:\n- [the bug](https://github.com/o/r/issues/12)' -> 'Fixes:\n- [the bug](`https://github.com/o/r/issues/12`)'
    'Fixes:\n-\t[x]\t#12' -> 'Fixes:\n-\t[x]\t`#12`'
    'Fixes:\n- [ ]  #1\n- [ ] #2' -> 'Fixes:\n- [ ]  `#1`\n- [ ] #2'
    '## Fixes\n\n- [ ] #12' -> '## Fixes\n\n- [ ] `#12`'
    '* ' 0.002
    '* [ ] ' 0.007
    '**' 0.002
    '> * ' 0.005
    '- [ ] ' 0.007
    '\n' 0.001
    '\n* ' 0.004
    '[x] ' 0.001
     M scripts/trackers/github.py
     M tests/test_pull_request.py
    ?? .sdlc/work/556-task-box-closing-reference/

### Call 6

Command:
    uv run --group dev python -B -c 'import runpy; d = runpy.run_path("scripts/trackers/github.py")["Tracker"].defused; [print(repr(t), "->", repr(d(t))) for t in ("Fixes:\n- [ ] #12", "Fixes:\n- [x] #12", "Fixes:\n> * [X] o/r#12", "see\n- [ ] #12")]'
Exit: 0
Output:
    'Fixes:\n- [ ] #12' -> 'Fixes:\n- [ ] `#12`'
    'Fixes:\n- [x] #12' -> 'Fixes:\n- [x] `#12`'
    'Fixes:\n> * [X] o/r#12' -> 'Fixes:\n> * [X] `o/r#12`'
    'see\n- [ ] #12' -> 'see\n- [ ] #12'

