# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5c0738b6-e877-4a2b-8199-f20867ce09db
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md plugins/factory/README.md plugins/factory/prompts/common.md plugins/factory/prompts/decided.md plugins/factory/prompts/review.md plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_decisions.py
Exit: 0
Output:
    plugins/factory/README.md:394:=======
    plugins/factory/README.md:397:>>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
    tests/test_factory_decisions.py:1731:<<<<<<< HEAD
    tests/test_factory_decisions.py:1937:=======
    tests/test_factory_decisions.py:2021:>>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
    plugins/factory/scripts/factory.py:6049:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:6051:=======
    plugins/factory/scripts/factory.py:6053:>>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
    plugins/factory/scripts/factory.py:6113:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:6116:=======
    plugins/factory/scripts/factory.py:6119:>>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
    plugins/factory/scripts/factory.py:6128:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:6139:=======
    plugins/factory/scripts/factory.py:6150:>>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
    plugins/factory/scripts/factory.py:6771:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:6776:=======
    plugins/factory/scripts/factory.py:6781:>>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
    plugins/factory/scripts/factory.py:6788:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:6792:=======
    plugins/factory/scripts/factory.py:6795:>>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)

### Call 2

Command:
    cd plugins/factory; sed -n 28,42p prompts/common.md; echo ----; sed -n 12,26p prompts/decided.md; echo ----; sed -n 32,46p prompts/review.md; echo ---; sed -n 388,399p README.md; echo ---; sed -n 8,27p scripts/run_state.py; echo; sed -n 350,382p scripts/run_state.py
Exit: 0
Output:
        """Each decided line the builder raised again in round `built`'s report (273 R6), as
        `{"id", "answer"}`, once each: none a vouched directed record of the round already names, so
        the builder is told an answer once a round and a third raise moves the run on."""
        record = factory.directed_path(folder, built)
        told = set(factory.read_directed(folder, built) or [])
        told = told if told and factory.vouched(root, folder, record) else set()
        source, found = f"builder round {built}", {}
        for where, kind, text, options, why, first in factory.raised_decisions(folder):
            if where != source:
                continue
            named = factory.SUPERSEDES_RE.match(text) if kind == "default" else None
            alone = factory.SUPERSEDES_RE.match(first) if named else None
            text, first = (
                (named.group(2), alone.group(2) if alone else first) if named else (text, first)
            )
            d = factory.reraise_of(ledger, source, kind, text, first, options, why)
            if d is not None and d["id"] not in told:
                found.setdefault(d["id"], {"id": d["id"], "answer": d["answer"]})
        return list(found.values())
    >>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build && python3 - <<'EOF'
    import re
    def fix(path, fn):
        s=open(path).read()
        pat=re.compile(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> c4709c4[^\n]*\n',re.S)
        out=pat.sub(lambda m: fn(m.group(1),m.group(2)),s)
        open(path,'w',newline='\n').write(out)
    both=lambda a,b:a+"\n"+b
    fix('plugins/factory/prompts/common.md',both)
    fix('plugins/factory/prompts/decided.md',both)
    fix('plugins/factory/prompts/review.md',both)
    def readme(a,b):
        ha,done=a.split("| `done`")
        d=b.split("\n")[0]+"\n"
        return ha+d+"| `done`"+done
    fix('plugins/factory/README.md',readme)
    EOF
    sed -n 388,396p plugins/factory/README.md; sed -n 360,378p AGENTS.md
Exit: 0
Output:
    ## Decisions that are yours
    (`code_changed()`, against digests `--begin` keeps in its state), and takes a seed with an `Issue:`
    line only when `--seeds` names it, opened with its `closes:`. Its budgets, its limits
    and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
    `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
    `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    <<<<<<< HEAD
    `runs/parked.md` and the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the clock only for a
    park (`now`, which its caller may give): a host's check
    exiting the base branch's `[park] exit` parks the change on the resource it names until a retry,
    =======
    `runs/parked.md` and the vouched answered and directed round records
    (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only for a park
    (`now`, which its caller may give): a host's check exiting the base branch's `[park] exit` parks
    the change on the resource it names until a retry,
    >>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
    with a deadline from the base branch alone, past which it stops; `STEPS` and the factory README's
    table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
    the commands their claims rest on, which `evidence_problems()` alone judges against the record

### Call 4

Command:
    python3 - <<'EOF'
    import re
    pat=re.compile(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> c4709c4[^\n]*\n',re.S)
    p='AGENTS.md'; s=open(p).read()
    new="""`runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the vouched answered
    and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
    clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    """
    open(p,'w',newline='\n').write(pat.sub(lambda m:new,s))
    p='plugins/factory/README.md'; s=open(p).read()
    i=s.index("<<<<<<< HEAD") if "<<<<<<< HEAD" in s else None
    print(i)
    EOF
    grep -n "vouched answered records" plugins/factory/scripts/run_state.py plugins/factory/README.md
Exit: 0
Output:
    None
    plugins/factory/scripts/run_state.py:14:`spec.md`, a stop) and the vouched answered records (`build/round-<N>.answered.md`),
    plugins/factory/scripts/run_state.py:20:vouched `runs/parked.md`, the vouched answered records (`build/round-<N>.answered.md`) and the

### Call 5

Command:
    sed -n 1,30p plugins/factory/scripts/run_state.py
Exit: 0
Output:
    <<<<<<< HEAD
    it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of `decisions.md` or
    `spec.md`, a stop) and the vouched answered records (`build/round-<N>.answered.md`),
    and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing,
    and runs no process but the `git` calls `factory._git` makes for it: never `claude`, never a
    host's command.
    =======
    it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`, the
    vouched `runs/parked.md`, the vouched answered records (`build/round-<N>.answered.md`) and the
    vouched directed records (`build/round-<N>.directed.md`, each direction of the person's and each
    answer a builder asked again, as sent), and the clock only for a park, as `now`, which its caller
    may give (222 R7); it writes nothing, and runs no process but the `git` calls `factory._git` makes
    for it: never `claude`, never a host's command.
    >>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is `loop_state` or only code here calls it; anything `factory.py` or `landing.py`
    also calls stays there. So `factory.py` keeps every constant, regex and path this code reads
    (`factory_records.py`'s copies are pinned against `factory.py`'s globals), `cmd_verdicts` and the

### Call 6

Command:
    python3 - <<'EOF'
    import re
    pat=re.compile(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> c4709c4[^\n]*\n',re.S)
    p='plugins/factory/scripts/run_state.py'; s=open(p).read()
    hunks=iter([
    """it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`, the
    vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of `decisions.md` or
    `spec.md`, a stop), the vouched answered records (`build/round-<N>.answered.md`) and the vouched
    directed records (`build/round-<N>.directed.md`, each direction of the person's and each answer a
    builder asked again, as sent), and the clock only for a park, as `now`, which its caller may give
    (222 R7); it writes nothing, and runs no process but the `git` calls `factory._git` makes for it:
    never `claude`, never a host's command.
    """,None])
    def f(m):
        h=next(hunks)
        return h if h else m.group(1)+"\n\n"+m.group(2)
    open(p,'w',newline='\n').write(pat.sub(f,s))
    EOF
    sed -n 350,365p plugins/factory/scripts/run_state.py; cd plugins/factory/scripts; sed -n 6045,6056p factory.py; sed -n 6108,6155p factory.py; sed -n 6765,6800p factory.py
Exit: 0
Output:
    >>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str) or not _builds(task, role):
            return planned
        prompt, target, append = planned
    <<<<<<< HEAD
        # Every builder task of the run is told the versions the person approved (274 R5).
        if TASK_ROLE.get(task) == "builder" and (versions := approved_versions(folder)):
            prompt += "\n\n" + prompt_part("common", "versions", versions=versions)
    =======
        if told := direction_text(state):
            prompt = f"{prompt}\n\n{told}" if prompt else told
    >>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)
        return f"{prompt}\n\n{check_line(folder)}", target, append


    def _task_prompt(
        root: Path,

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build && python3 - <<'EOF'
    import re
    pat=re.compile(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> c4709c4[^\n]*\n',re.S)
    p='plugins/factory/scripts/factory.py'; s=open(p).read()
    hunks=iter([
    '    "upgrade", "spec", "parked", "handback", "direct", "done", "stop",\n',
    '''                   "direction": "ids words",
                       "weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids",
                       "versions": "versions"},
    ''',
    '''                   "answered": "round before answers delta settled",
                       "versions": "mismatches"},
            "arbitrate": {"main": "round", "counts": "untouched repeats settled",
                          "directed": "directions"},
            "rework": {"main": "round rel verified", "handed": "", "docs": "paths"},
            "approve": {"main": "", "upgraded": "round decision", "stuck": "round before stuck",
                        "untestable": "untestable", "person": "person", "next-step": "reconsider",
                        "exhausted": "",
                        "undone": "", "irreversible": "base touched", "autopilot": "policy",
                        "directed": "directions"},
            "decided": {"main": "decided answer", "version": "decided version",
                        "reviews": "round rel", "again": "decided answer"},
    ''',
    '''    Every prompt the builder is sent ends with the person's directions it hasn't been sent and
        the answers to what it raised again (`direction_text()`), then `check_line()`; the landing's
        add their own. A builder task outside the landing also names the versions the person approved
        (`approved_versions()`), before those."""
        refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
    ''',
    '''    # Every builder task of the run is told the versions the person approved (274 R5).
        if TASK_ROLE.get(task) == "builder" and (versions := approved_versions(folder)):
            prompt += "\\n\\n" + prompt_part("common", "versions", versions=versions)
        if told := direction_text(state):
            prompt = f"{prompt}\\n\\n{told}" if prompt else told
    '''])
    open(p,'w',newline='\n').write(pat.sub(lambda m:next(hunks),s))
    EOF
    sed -n 1731,1735p tests/test_factory_decisions.py; sed -n 1930,1945p tests/test_factory_decisions.py; sed -n 2015,2025p tests/test_factory_decisions.py
Exit: 0
Output:
            for words in lines
            if words not in " ".join((plugin / rel).read_text(encoding="utf-8").split())
        ]
        assert missing == []
    =======
    # ---------------------------------------------------------------- a person's direction (273)


    DIRECTED_LEDGER = (
        "# Decisions\n\n"
        "- [x] R1 (person, revise): tighten the spec's R2\n"
        "- [x] D1 (builder round 1, blocking): Keep drafts? → decided: 30 days\n"
        "- [x] R2 (person, direction): keep the screen in this change, build it in mock mode\n"
        assert code == 0 and out["added"] == ["D2"] and out["reraised"] == []
        # An open line is no answer: a builder's later raise of it is matched as before, by source.
        assert factory.reraise_of(
            factory.read_ledger(folder), "builder round 3", "default", "Other?", "Other?",
            [{"option": "a", "notes": "x"}, {"option": "b", "notes": "y"}], None,
        ) is None  # fmt: skip
    >>>>>>> c4709c4 (A person's direction reaches a running build, and an answered decision is never raised again)

### Call 8

Command:
    python3 - <<'EOF'
    p='tests/test_factory_decisions.py'; s=open(p).read()
    s=s.replace("<<<<<<< HEAD\n","",1)
    s=s.replace("    assert missing == []\n=======\n","    assert missing == []\n\n\n",1)
    import re
    s=re.sub(r'>>>>>>> c4709c4[^\n]*\n','',s)
    open(p,'w',newline='\n').write(s)
    EOF
    git diff --name-only --diff-filter=U; grep -rn -E '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md plugins tests | head
    uv run --group dev ruff format --check plugins tests; uv run --group dev ruff check plugins tests
Exit: 0
Output:
    AGENTS.md
    plugins/factory/README.md
    plugins/factory/prompts/common.md
    plugins/factory/prompts/decided.md
    plugins/factory/prompts/review.md
    plugins/factory/scripts/factory.py
    plugins/factory/scripts/run_state.py
    tests/test_factory_decisions.py
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    170 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 9

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_decisions.py tests/test_factory_park.py tests/test_modules.py 2>&1 | tail -25
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 32%]
    ........................................................................ [ 64%]
    ........................................................................ [ 96%]
    .......                                                                  [100%]
    223 passed in 16.39s

