# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d41870be-8bc5-4a2e-8cb4-efea98daca18
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/README.md plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_prompts.py
Exit: 0
Output:
    plugins/factory/README.md
    plugins/factory/scripts/factory.py
    plugins/factory/scripts/run_state.py
    tests/test_prompts.py
    tests/test_prompts.py:523:<<<<<<< HEAD
    tests/test_prompts.py:528:=======
    tests/test_prompts.py:530:>>>>>>> f1b8381 (A stop whose one mend is spent offers a way on that moves the run)
    plugins/factory/scripts/run_state.py:247:<<<<<<< HEAD
    plugins/factory/scripts/run_state.py:253:=======
    plugins/factory/scripts/run_state.py:264:>>>>>>> f1b8381 (A stop whose one mend is spent offers a way on that moves the run)
    plugins/factory/README.md:391:<<<<<<< HEAD
    plugins/factory/README.md:395:=======
    plugins/factory/README.md:398:>>>>>>> f1b8381 (A stop whose one mend is spent offers a way on that moves the run)
    plugins/factory/scripts/factory.py:7254:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:7261:=======
    plugins/factory/scripts/factory.py:7268:>>>>>>> f1b8381 (A stop whose one mend is spent offers a way on that moves the run)
    plugins/factory/scripts/factory.py:7448:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:7453:=======
    plugins/factory/scripts/factory.py:7455:>>>>>>> f1b8381 (A stop whose one mend is spent offers a way on that moves the run)

### Call 2

Command:
    sed -n 515,535p tests/test_prompts.py; echo ----; sed -n 240,268p plugins/factory/scripts/run_state.py; echo ----; sed -n 388,400p plugins/factory/README.md; echo ----; sed -n 7245,7272p plugins/factory/scripts/factory.py; echo ---; sed -n 7440,7458p plugins/factory/scripts/factory.py
Exit: 0
Output:
    ---
        # record that can't be written stops nothing, and the reply is judged as before (R6).
        if role in EVIDENCE_ROLES and evidence_record(folder, target) is not None:
            out["evidence"] = _record_evidence(root, folder, target, session, task, calls)
        if task in ("mend", "land-mend", REASK, "land-reask"):
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
    <<<<<<< HEAD
                f.write(f"{role} {rnd}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
    =======
                f.write(f"{role} {rnd}{kind}\n")
    >>>>>>> f1b8381 (A stop whose one mend is spent offers a way on that moves the run)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in
        # the folder the change will commit, is said now, not first at the landing's gate.
        if task == "approve" and (lines := forbidden_lines(folder, root)):

### Call 3

Command:
    grep -n '\bdone\b\|every\b\|edit_problems\|mendable' plugins/factory/scripts/run_state.py | head -40; grep -n 'edited' plugins/factory/scripts/factory.py | sed -n 1,30p
Exit: 0
Output:
    244:    # line): `owed` is every reply problem, `left` the roles with a mend left, `spent` those whose
    248:    for role in [r for r in mendable if (r, built if r == "builder" else rnd) in done]:
    249:        del mendable[role]
    250:    every = {p for found in mendable.values() for p in found}
    252:    problems += factory.edit_problems(root, folder)
    254:    owed = {role: found for role, found in mendable.items() if found}
    301:        out["next"] = "done"
    15:it reads the change folder itself, the same way: frontmatter by line, edited by line, never
    276:# `FIX_MADE` goes on, when the fix it was asked for already holds and it edited nothing.
    2256:    "each against this record's last run of it. Never edited: `land` refuses a record it didn't "
    3967:      `decisions.md` or `spec.md` in its own session (the vouched `runs/edited.md`,
    4410:    "runs/edited.md",
    4480:EDITED = Path("runs") / "edited.md"
    5521:    # Busy only with the tree as the check found it: a check that edited the change and answered
    7260:    naming it, its reply filed, with the vouched `runs/edited.md` (`session_edits()`)."""
    7408:    edited = session_edits(root, folder, role, task, session, watched) if watched else None
    7417:        return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)
    7451:    if edited:
    7452:        return emit({**out, "problem": edited}, 1)
    8567:    a `commands.worktree_setup`, which only `/sdlc:intent` runs. The register is never edited."""

### Call 4

Command:
    sed -n 254,300p plugins/factory/scripts/run_state.py; sed -n 7400,7420p plugins/factory/scripts/factory.py
Exit: 0
Output:
        tagged = {"purpose": purpose, "task": task, **where}
        # What the person and the script alone write, as the session finds it, for an agent that
        # can edit: read again the moment it ends, before the script writes anything (276).
        watched = watched_texts(folder) if role in EDITS_ROLES else None
        started = _utc_now()
        # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
        code, replies, problem, figures, *streamed = _claude(argv, root)
        edited = session_edits(root, folder, role, task, session, watched) if watched else None
        calls = streamed[0] if streamed else None
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"change": folder.name, "task": task, "role": role, "model": model, "session": session}
        out.update(to=target.relative_to(root).as_posix() if target else None, exit=code)
        if problem:
            if task in ("mend", REASK):
                _unrecord_mend(folder, step_before)
            return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)
        target.parent.mkdir(parents=True, exist_ok=True)
        # The last reply that holds the role's answer, else the last: a background task's notice
        # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`

### Call 5

Command:
    python3 - <<'E'
    import re
    def sub(p, f):
        s=open(p).read(); s=f(s); open(p,'w',newline='\n').write(s)
    def pick(s, n, repl):
        pat=re.compile(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n', re.S)
        ms=list(pat.finditer(s)); m=ms[n]
        return s[:m.start()]+repl(m.group(1),m.group(2))+s[m.end():]
    sub('tests/test_prompts.py', lambda s: pick(s,0,lambda a,b:a+b))
    def rs(a,b):
        return b.replace("    owed =", "    # An agent's edit of the person's ledger or the spec: the person's to restore, never mended.\n    problems += factory.edit_problems(root, folder)\n    owed =",1)
    sub('plugins/factory/scripts/run_state.py', lambda s: pick(s,0,rs))
    def rd(a,b):
        lines=a.split('\n')
        return a.split('| `stop`')[0] and (lines[0]+'\n'+lines[1]+'\n'+b.split('\n',1)[1])
    sub('plugins/factory/README.md', lambda s: pick(s,0,lambda a,b: a.split('\n')[0]+'\n'+a.split('\n')[1]+'\n'+b.split('\n',1)[1]))
    def fd(a,b):
        return ("    session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the\n"
        "    one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,\n"
        "    the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence\n"
        "    (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's\n"
        "    line. A failed session files no reply, only its figures when it reported any, and is\n"
        "    reported, never retried. A session of a role that edits (`EDITS_ROLES`) that changed a\n"
        "    `WATCHED` file is a `problem` naming it, its reply filed, with the vouched `runs/edited.md`\n"
        "    (`session_edits()`).\"\"\"\n")
    def fd2(a,b):
        return b+a.split('\n',1)[1]
    def f(s):
        s=pick(s,0,fd); return pick(s,0,fd2)
    sub('plugins/factory/scripts/factory.py', f)
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/README.md plugins/factory/scripts/*.py tests/test_prompts.py; sed -n 388,396p plugins/factory/README.md | cut -c1-80; sed -n 7440,7452p plugins/factory/scripts/factory.py
Exit: 0
Output:
    | `parked` | `build` | its retry, when the gate runs again; its deadline, a `sto
    | `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or
    | `done` | `test` | nothing: the run has handed the change back | terminal |
    | `stop` | `build` | its way: `ship` after an agent's commit, read it and ship i

    ## Decisions that are yours

            with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in
        # the folder the change will commit, is said now, not first at the landing's gate.
        if task == "approve" and (lines := forbidden_lines(folder, root)):
            why = f"the folder holds lines the repo's scan refuses: {', '.join(lines[:5])}"
            more = f" and {len(lines) - 5} more" if len(lines) > 5 else ""
            return emit(
                {**out, "problem": why + more + f"; factory.py defuse {folder.name.split('-', 1)[0]}"},
                1,

### Call 6

Command:
    uv run --group dev pytest -q -n auto tests/test_prompts.py tests/test_modules.py -k "prompt or run_state or modules" 2>&1 | tail -8; uv run --group dev pytest -q -n auto -k "mend or reask or verdicts or edited" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 1.43s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 72%]
    ...........................                                              [100%]
    99 passed in 29.66s

