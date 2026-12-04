# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 47dee5d2-9d76-4a67-b7aa-469d5bc7bc3b
Task: train-resolve

### Call 1

Command:
    git status --short | head -30; grep -c '^<<<<<<<' AGENTS.md plugins/factory/README.md plugins/factory/prompts/*.md plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_docs.py
Exit: 0
Output:
    plugins/factory/prompts/common.md:0
    plugins/factory/prompts/autopilot.md:0
    plugins/factory/prompts/build.md:0
    plugins/factory/prompts/land-fix.md:0
    plugins/factory/prompts/land-checks.md:0
    plugins/factory/prompts/reask.md:0
    plugins/factory/prompts/fix.md:0
    plugins/factory/prompts/land-arbitrate.md:0
    plugins/factory/prompts/spec.md:0
    plugins/factory/prompts/resolve.md:0
    tests/test_factory_agent.py:1
    plugins/factory/prompts/land-review.md:0
    plugins/factory/prompts/mend.md:0
    plugins/factory/prompts/review.md:0
    plugins/factory/prompts/rework.md:0
    plugins/factory/scripts/run_state.py:0
    plugins/factory/prompts/train-resolve.md:0
    plugins/factory/scripts/factory.py:6
    tests/test_factory_decisions.py:0
    tests/test_factory_docs.py:1

### Call 2

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md tests/test_factory_agent.py tests/test_factory_docs.py plugins/factory/scripts/factory.py; git diff --name-only --diff-filter=U
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6257:>>>>>>> e07bc95a (A person's direction reaches a running build, and an answered decision is never raised again)
    plugins/factory/scripts/factory.py:6873:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:6888:=======
    plugins/factory/scripts/factory.py:6901:>>>>>>> e07bc95a (A person's direction reaches a running build, and an answered decision is never raised again)
    plugins/factory/README.md:405:<<<<<<< HEAD
    plugins/factory/README.md:409:=======
    plugins/factory/README.md:413:>>>>>>> e07bc95a (A person's direction reaches a running build, and an answered decision is never raised again)
    tests/test_factory_docs.py:321:<<<<<<< HEAD
    tests/test_factory_docs.py:331:=======
    tests/test_factory_docs.py:357:>>>>>>> e07bc95a (A person's direction reaches a running build, and an answered decision is never raised again)
    AGENTS.md
    plugins/factory/README.md
    plugins/factory/prompts/common.md
    plugins/factory/prompts/decided.md
    plugins/factory/prompts/review.md
    plugins/factory/scripts/factory.py
    plugins/factory/scripts/run_state.py
    tests/test_factory_agent.py
    tests/test_factory_decisions.py
    tests/test_factory_docs.py

### Call 3

Command:
    sed -n 400,415p plugins/factory/README.md; sed -n 315,360p tests/test_factory_docs.py; sed -n 6115,6130p plugins/factory/scripts/factory.py; sed -n 6160,6260p plugins/factory/scripts/factory.py
Exit: 0
Output:
            "land-review": {"main": "round what diff", "rebased": "base why", "resolved": "round",
                            "clean": "", "asked": "round ask"},
            "land-arbitrate": {"main": "round diff"},
            "land-checks": {"main": "approved current changed removed"},
            "autopilot": {"wave": "brief", "intent": "brief seed template"},
        }.items()
    }  # fmt: skip
    # The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    # mend the landing review's.
    TASK_PROMPTS = {
    <<<<<<< HEAD
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"),
        "reask": ("reask", "mend", "review", "approve", "arbitrate"),
        "land-reask": ("mend", "land-review", "land-arbitrate"),
    =======
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
    >>>>>>> e07bc95a (A person's direction reaches a running build, and an answered decision is never raised again)
        **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
                             "decided", "resolve", "train-resolve", "land-fix", "land-review",
                             "land-arbitrate", "land-checks")},

### Call 4

Command:
    sed -n 6865,6905p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if TASK_ROLE.get(task) == "builder" and (versions := approved_versions(folder)):
            prompt += "\n\n" + prompt_part("common", "versions", versions=versions)
    =======
        Every prompt the builder is sent ends with the person's directions it hasn't been sent and
        the answers to what it raised again (`direction_text()`), then `check_line()`; the landing's
        add their own."""
        refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str) or not _builds(task, role):
            return planned
        prompt, target, append = planned
        if told := direction_text(state):
            prompt = f"{prompt}\n\n{told}" if prompt else told
    >>>>>>> e07bc95a (A person's direction reaches a running build, and an answered decision is never raised again)
        return f"{prompt}\n\n{check_line(folder)}", target, append


    def _task_prompt(

### Call 5

Command:
    cd plugins/factory/scripts; grep -n "def _builds\|def approved_versions\|def direction_text\|LAND_TASKS =\|^TASK_ROLE" factory.py; grep -n "handback\|\"direct\"\|'direct'" run_state.py | head -40; grep -n -B2 -A12 "def _builds" factory.py
Exit: 0
Output:
    6849:def _builds(task: str, role: str | None) -> bool:
    300:        # `stage` writes it, so a change still at `build` reads `handback` until it has run.
    301:        out["next"] = "handback"
    313:        out["next"], out["round"] = "direct", built
    337:        out["next"], out["round"] = "direct", last["round"]
    6847-
    6848-
    6849:def _builds(task: str, role: str | None) -> bool:
    6850-    """Whether `task` run as `role` is a builder step of the build's loop, never the landing's:
    6851-    the steps that carry the person's directions (273 R2)."""
    6852-    builder = TASK_ROLE.get(task) == "builder" or (task == "mend" and role == "builder")
    6853-    return builder and task not in LAND_TASKS
    6854-
    6855-
    6856-def _task(
    6857-    root: Path,
    6858-    folder: Path,
    6859-    state: dict,
    6860-    task: str,
    6861-    role: str,

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build; git diff e07bc95a^ e07bc95a --stat | tail -3; sed -n 285,345p plugins/factory/scripts/run_state.py; grep -n "^<<<<<<<\|^>>>>>>>" plugins/factory/scripts/run_state.py plugins/factory/prompts/*.md AGENTS.md tests/test_factory_decisions.py | head
Exit: 0
Output:
            reading = _docs_at(docs, last["round"]) or run["answered"].get(last["round"])
            expected = (reading or run)["reviewers"]
            out["missing"] = [r for r in expected if r not in last["reviews"]]
        elif changes and last["verified"] is None:
            out["next"], out["round"] = "arbitrate", last["round"]
        elif (
            kept and not stuck and not untestable and (last["round"] - first + 1 < run["rounds"] or due)
        ):
            out["next"], out["round"] = "rework", last["round"]
        elif out["directing"]:
            # The approver reads a build that followed every direction (273 R4).
            out["next"], out["round"] = "direct", last["round"]
        else:
            out["next"], out["round"], out["exhausted"] = "approve", last["round"], exhausted
        # The round's reading as an answer's round, at a review alone (257).
        out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None
        # The cheap nits a rework is handed, the round's own (`cheap_nits()`), and the ones the round
        # after it reviews: none when it starts a restarted or upgraded run, which starts fresh.
        # The docs round's rework, and its review, hand no nits: its builder edits the kept docs alone.
        out["handed"] = []

### Call 7

Command:
    cat > /tmp/res273.py <<'EOF'
    import re,sys
    p="plugins/factory/scripts/factory.py"
    s=open(p,encoding="utf-8").read()
    pat=re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> e07bc95a[^\n]*\n",re.S)
    outs=[]
    def pick(m):
        outs.append((m.group(1),m.group(2)));i=len(outs)
        h,o=m.group(1),m.group(2)
        if i==1: return h.replace('"upgrade", "spec", "parked", "handback"','"upgrade", "spec", "parked", "direct", "handback"')
        if i==2: return h.replace('"decided", "mend"','"decided", "direct", "mend"')
        if i==3: return h.replace('"weigh": "ids",','"direction": "ids words",\n                   "weigh": "ids",',1)
        if i==4:
            r=h
            r=r.replace('"arbitrate": {"main": "round", "counts": "untouched repeats settled"},','"arbitrate": {"main": "round", "counts": "untouched repeats settled",\n                      "directed": "directions"},')
            r=r.replace('"autopilot": "policy"},\n        "decided": {"main": "decided answer", "version": "decided version",\n                    "reviews": "round rel"},','"autopilot": "policy",\n                    "directed": "directions"},\n        "decided": {"main": "decided answer", "version": "decided version",\n                    "reviews": "round rel", "again": "decided answer"},')
            return r
        if i==5: return h.replace('"land-mend": ("mend", "land-review"), "mend": ("mend", "review"),','"land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),')
        if i==6:
            return '''    Every prompt the builder is sent ends with the person's directions it hasn't been sent and
        the answers to what it raised again (`direction_text()`), then `check_line()`; the landing's
        add their own. A builder task outside the landing also names the versions the person approved
        (`approved_versions()`), before that line."""
        refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str) or not _builds(task, role):
            return planned
        prompt, target, append = planned
        # Every builder task of the run is told the versions the person approved (274 R5).
        if TASK_ROLE.get(task) == "builder" and (versions := approved_versions(folder)):
            prompt += "\\n\\n" + prompt_part("common", "versions", versions=versions)
        if told := direction_text(state):
            prompt = f"{prompt}\\n\\n{told}" if prompt else told
    '''
    s=pat.sub(pick,s)
    s=s.replace('builder = TASK_ROLE.get(task) == "builder" or (task == "mend" and role == "builder")\n    return builder and task not in LAND_TASKS','builder = TASK_ROLE.get(task) == "builder" or (task in ("mend", REASK) and role == "builder")\n    return builder and task not in LAND_TASKS')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 /tmp/res273.py && grep -c '^<<<<<<<' plugins/factory/scripts/factory.py; sed -n 6205,6235p plugins/factory/scripts/factory.py; grep -n '"handback"' plugins/factory/scripts/factory.py | head
Exit: 0
Output:
            "land-review": {"main": "round what diff", "rebased": "base why", "resolved": "round",
                            "clean": "", "asked": "round ask"},
            "land-arbitrate": {"main": "round diff"},
            "land-checks": {"main": "approved current changed removed"},
            "autopilot": {"wave": "brief", "intent": "brief seed template"},
        }.items()
    }  # fmt: skip
    # The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    # mend the landing review's.
    TASK_PROMPTS = {
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
        "reask": ("reask", "mend", "review", "approve", "arbitrate"),
        "land-reask": ("mend", "land-review", "land-arbitrate"),
        **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
                             "decided", "resolve", "train-resolve", "land-fix", "land-review",
                             "land-arbitrate", "land-checks")},
        "wave": ("autopilot",), "intent": ("autopilot",),
    }  # fmt: skip
    # Autopilot's own tasks (216): judgments with no change of their own, run only in its run's
    6122:    "upgrade", "spec", "parked", "direct", "handback", "done", "stop",

### Call 8

Command:
    grep -n "^## " plugins/factory/prompts/common.md plugins/factory/prompts/decided.md plugins/factory/prompts/review.md plugins/factory/prompts/arbitrate.md plugins/factory/prompts/approve.md | grep -i "direct\|versions\|again\|version"; grep -n "direct" plugins/factory/README.md | head -5
Exit: 0
Output:
    plugins/factory/prompts/common.md:32:## versions
    plugins/factory/prompts/common.md:36:## direction
    plugins/factory/prompts/decided.md:16:## version
    plugins/factory/prompts/decided.md:20:## again
    plugins/factory/prompts/arbitrate.md:16:## directed
    plugins/factory/prompts/review.md:20:## raise-again
    plugins/factory/prompts/review.md:36:## versions
    plugins/factory/prompts/review.md:40:## directed
    plugins/factory/prompts/approve.md:48:## directed
    321:  asks once more, and on your yes (`yes, <words>` adds your own direction) `factory.py restart`
    410:| `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    413:>>>>>>> e07bc95a (A person's direction reaches a running build, and an answered decision is never raised again)
    458:lists it in `reraised`), and the builder that raised it is told the answer by the `direct` step.
    460:**Your direction for a running build.** Words you give the supervisor for a change at `stage:

### Call 9

Command:
    python3 - <<'EOF'
    import re
    pat=re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> e07bc95a[^\n]*\n",re.S)
    # README: keep HEAD rows plus direct row, done row from HEAD
    p="plugins/factory/README.md"; s=open(p,encoding="utf-8").read()
    def f(m):
        h=m.group(1).split("\n"); o=m.group(2).split("\n")
        return o[0]+"\n"+m.group(1)
    s=pat.sub(f,s); open(p,"w",encoding="utf-8",newline="\n").write(s)
    # tests: keep both
    for p in ("tests/test_factory_docs.py","tests/test_factory_agent.py"):
        s=open(p,encoding="utf-8").read()
        s=pat.sub(lambda m:m.group(1)+("\n\n" if p.endswith("docs.py") else "")+m.group(2),s)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    grep -rn '^<<<<<<<\|^>>>>>>>\|^=======$' AGENTS.md plugins/factory tests | head; sed -n 1360,1368p tests/test_factory_agent.py; sed -n 1560,1572p tests/test_factory_agent.py
Exit: 0
Output:
        assert record.read_text(encoding="utf-8") == before


    # ---------------------------------------------------------------- a spent mend's way on (264)


    def _spent(root: Path, case: str) -> tuple[Path, str]:
        assert code == 0 and out["reask"] == {"round": 1, "roles": ["behaviour", "code"]}, out
        for text in (out["question"], out["preview"]):
            assert "the behaviour reviewer" in text and "the code reviewer" in text, text
            assert "fresh" in text and "paid" in text, text
        assert out["question"].startswith(plain["question"].split(":")[0]), out["question"]
    # ---------------------------------------------------------------- a person's direction (273)


    WORDS = "keep the screen in this change, build it in mock mode"


    def _direct(folder: Path, n: int, words: str = WORDS) -> None:
        """The person's direction `R<n>`, as the build skill writes it: a line added to the ledger."""

### Call 10

Command:
    python3 - <<'EOF'
    p="tests/test_factory_agent.py"; s=open(p,encoding="utf-8").read()
    s=s.replace('"fresh" in text and "paid" in text, text\n    assert out["question"].startswith(plain["question"].split(":")[0]), out["question"]\n# ---','"fresh" in text and "paid" in text, text\n    assert out["question"].startswith(plain["question"].split(":")[0]), out["question"]\n\n\n# ---')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    uv run --group dev ruff format --check tests/test_factory_agent.py tests/test_factory_docs.py plugins/factory/scripts/factory.py; uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_docs.py tests/test_factory_decisions.py tests/test_prompts.py tests/test_factory_loop.py tests/test_factory_park.py 2>&1 | tail -25
Exit: 0
Output:
            path = RECORDED / f"{name}.txt"
            if os.environ.get("SDLC_RECORD_PROMPTS"):
                path.parent.mkdir(exist_ok=True)
                path.write_text(told, encoding="utf-8", newline="\n")
    >       assert told == path.read_text(encoding="utf-8")
    E       AssertionError: assert 'D1 is decide... a gate slot.' == 'D1 is decide... a gate slot.'
    E
    E         Skipping 51 identical leading characters in diff, use -v to show
    E         - Continue. D1 approved version fig-v12: build from that version, and name it in your report on a line `- VERSION: D1: <the version you built from>`.
    E         + Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again. D1 approved version fig-v12: build from that version, and name it in your report on a line `- VERSION: D1: <the version you built f
    E         ?          +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    E
    E           The person approved these...
    E
    E         ...Full output truncated (3 lines hidden), use '-vv' to show

    tests/test_prompts.py:512: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[decided-version]
    1 failed, 560 passed in 15.96s

### Call 11

Command:
    sed -n 1,30p plugins/factory/prompts/decided.md; git status --short tests | head; git diff HEAD --stat -- tests/prompts_recorded 2>/dev/null | tail -3
Exit: 0
Output:
    Round ${round}'s reviews are in ${rel}/reviews/round-${round}/.

    ## version

    ${decided} approved version ${version}: build from that version, and name it in your report on a line `- VERSION: ${decided}: <the version you built from>`.

    ## again

    ${decided} is decided in decisions.md: ${answer}. Build on it; never raise it again.
    A  tests/prompts/approve-directed.txt
    A  tests/prompts/arbitrate-directed.txt
    M  tests/prompts/decided-builder.txt
    M  tests/prompts/decided-other.txt
    A  tests/prompts/direct.txt
    A  tests/prompts/review-directed.txt
    M  tests/test_autopilot.py
    M  tests/test_board.py
    UU tests/test_factory_agent.py
    UU tests/test_factory_decisions.py

## Run 2

Session: 87553fd7-a731-4093-a2ee-7fe13b098a25
Task: land-fix

### Call 1

Command:
    uv run --group dev pytest -q -n 6 tests/test_prompts.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: assert 'D1 is decide... a gate slot.' == 'D1 is decide... a gate slot.'
    E
    E         Skipping 51 identical leading characters in diff, use -v to show
    E         - Continue. D1 approved version fig-v12: build from that version, and name it in your report on a line `- VERSION: D1: <the version you built from>`.
    E         + Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again. D1 approved version fig-v12: build from that version, and name it in your report on a line `- VERSION: D1: <the version you built f
    E         ?          +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    E
    E           The person approved these...
    E
    E         ...Full output truncated (3 lines hidden), use '-vv' to show
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[decided-version]
    1 failed, 91 passed in 1.80s

### Call 2

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "recorded_copy and decided-version" 2>&1 | tail -1 && cat tests/prompts/decided-version.txt
Exit: 0
Output:
    1 passed, 91 deselected in 0.02s
    D1 is decided in decisions.md: approved @ fig-v12. Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again. D1 approved version fig-v12: build from that version, and name it in your report on a line `

    The person approved these versions in decisions.md: D1 @ fig-v12. Build from each, and name each in your report on its own line, `- VERSION: D<n>: <the version you built from>`.

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.

### Call 3

Command:
    uv run --group dev pytest -q -n 6 tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 78%]
    ....................                                                     [100%]
    92 passed in 0.56s

