# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d92543a9-c919-4816-8ff2-919187caee53
Task: review

### Call 1

Command:
    ls .sdlc/work/292-evidence-module .sdlc/work/292-evidence-module/build; git log --oneline -5; git status --short; git diff --stat main
Exit: 0
Output:
     M tests/test_factory_agent.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_windows.py
     M tests/train_driver.py
    ?? .sdlc/work/292-evidence-module/
    ?? plugins/factory/scripts/evidence.py
     AGENTS.md                            |   6 +-
     plugins/factory/README.md            |  37 +-
     plugins/factory/scripts/factory.py   | 744 ++---------------------------------
     plugins/factory/scripts/landing.py   |  12 +-
     plugins/factory/scripts/run_state.py |   6 +-
     tests/factory_helpers.py             |   6 +-
     tests/test_evidence_record.py        | 125 +++---
     tests/test_factory_agent.py          |   6 +-
     tests/test_land.py                   |   4 +-
     tests/test_modules.py                |  92 ++++-
     tests/test_windows.py                |   1 +
     tests/train_driver.py                |   4 +-
     12 files changed, 244 insertions(+), 799 deletions(-)

### Call 2

Command:
    ls .sdlc/work/292-evidence-module/runs; ls .sdlc/work/292-evidence-module/checks.md 2>&1; cat plugins/factory/scripts/evidence.py
Exit: 0
Output:
    run the change being `RUNS_THE_CHANGE`) ends with `## Evidence`: each command its claims rest on,
    cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
    or output, and the reply's own `exit:` lines and copied output are never read (244).

    The record. After each run, `agent` reads every Bash call the session ran itself from its own
    `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    entries; a sub-agent's calls left out) into the reply's evidence record,
    `build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
    `## Run <k>` section a run,
    appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
    Each credential shape it holds (a private key block, a token, an `Authorization:<redacted>
    a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
    the command and in all of the output before the tail is cut; a record is committed, so a secret in
    it would be in history for good. Each version of the record is vouched for in the records ledger
    before it is written (`factory._vouch()`), and a record the script didn't write is never added to.

    The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    ...
    </persisted-output>

### Call 3

Command:
    git diff main -- plugins/factory/README.md AGENTS.md plugins/factory/scripts/landing.py plugins/factory/scripts/run_state.py tests/
Exit: 0
Output:
    -`agent` writes from the session's own stream (`session_calls()`, `build/*.evidence.md`, vouched),
    -never the reply's own `exit:` lines; with no record it can trust, or one whose latest run couldn't
    -be written (`runs/unrecorded`, `unrecorded()`), its evidence fails; a reply whose evidence fails,
    +`agent` writes from the session's own stream (`build/*.evidence.md`, vouched), never the reply's
    +own `exit:` lines, by the rules `plugins/factory/scripts/evidence.py`'s docstring states, loaded
    +and bound as `landing.py` is; a reply whose evidence fails,
     holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
     `decision_preamble()`), a READY decision that leaves an open default it may not carry to the landing
     (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `-
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 186841ec..a9d86afb 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -350,30 +350,14 @@ spec.
       hand. A change is upgraded once and never back, and `fresh` holds an upgraded run where it is.
     - **Shown, not said.** Every builder report, resolver report and behaviour check ends with
       `## Evidence`: each command its claims rest on, cited as `$ <command>`, exactly as it ran it.
    -  The agent never copies an exit or output: after each run, `agent` reads every Bash call the
    ...
    </persisted-output>

### Call 4

Command:
    cat plan.md 2>/dev/null; grep -n "def mend_causes" -A45 plugins/factory/scripts/factory.py; grep -n "MEND_MARKERS = " -A25 plugins/factory/scripts/factory.py; grep -n "def _load_evidence\|^evidence = \|class _Names" -A16 plugins/factory/scripts/factory.py; grep -n "def test_\|^def fake\|claude" tests/test_evidence_record.py | head -80
Exit: 0
Output:
    515:def test_no_old_rules_remain() -> None:
    529:def test_a_typed_exit_never_passes(tmp_path, capsys, monkeypatch) -> None:
    541:def test_a_command_never_run_is_named(tmp_path) -> None:
    573:def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    591:def test_a_citation_matches_whole_commands_and_the_last_run_wins(tmp_path) -> None:
    624:def test_without_a_record_the_reply_is_a_stop(tmp_path) -> None:
    658:def test_the_evidence_prompts_ask_for_citations() -> None:
    684:def test_a_call_splits_into_its_parts() -> None:
    709:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    735:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    771:def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:
    788:def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
    820:def test_a_negated_citation_of_a_part(tmp_path) -> None:
    839:def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
    859:def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
    894:def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    915:def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
    948:def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    969:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    986:def test_the_mend_markers_are_the_evidence_wordings() -> None:

### Call 5

Command:
    S=$(mktemp -d /tmp/b292.XXXXXX); echo $S; mkdir $S/base; cd <path-to-clone>/.claude/worktrees/292-evidence-module && git archive main plugins/factory | tar -x -C $S/base
    cat > $S/ast_cmp.py <<'EOF'
    import ast, re, sys
    base = ast.parse(open(sys.argv[1]).read())
    new_f = ast.parse(open(sys.argv[2]).read())
    new_e = ast.parse(open(sys.argv[3]).read())
    def defs(t):
        d = {}
        for n in t.body:
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)): d[n.name] = n
            elif isinstance(n, ast.Assign):
                for x in n.targets:
                    if isinstance(x, ast.Name): d[x.id] = n
        return d
    class Strip(ast.NodeTransformer):
        def visit_Attribute(s, n):
            s.generic_visit(n)
            if isinstance(n.value, ast.Name) and n.value.id in ("factory", "evidence"):
                return ast.Name(id=n.attr, ctx=n.ctx)
            return n
        def visit_Constant(s, n):
            if isinstance(n.value, str) and "\n" in n.value: n.value = "DOC"
            return n
    def dump(n): return ast.dump(Strip().visit(n))
    b, f, e = defs(base), defs(new_f), defs(new_e)
    moved = [k for k in e if k != "factory"]
    print("moved", len(moved), "not in base", [k for k in moved if k not in b], "still in factory", [k for k in moved if k in f])
    import copy
    print("evidence differs:", [k for k in moved if k in b and dump(copy.deepcopy(b[k])) != dump(copy.deepcopy(e[k]))])
    print("lost:", sorted(set(b) - set(f) - set(e)), "added:", sorted((set(f) | set(e)) - set(b)))
    print("factory differs:", [k for k in f if k in b and dump(copy.deepcopy(b[k])) != dump(copy.deepcopy(f[k]))])
    EOF
    cat > $S/drive.py <<'EOF'
    import importlib.util, json, subprocess, sys, tempfile
    from pathlib import Path
    fpath, wt = Path(sys.argv[1]), Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("factory", fpath)
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    ev = getattr(f, "evidence", f)
    root = Path(tempfile.mkdtemp()).resolve()
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    (folder / "build").mkdir(parents=True)
    (folder / "reviews" / "round-1").mkdir(parents=True)
    def ev_(cmd, text, err, i, **kw):
        return [json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "id": str(i), "name": "Bash", "input": {"command": cmd, **kw}}]}}),
                json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": str(i), "content": text, "is_error": err}]}})]
    runs = [("true", "ok", False), ("false", "Exit code 1\nboom", True), ("pytest x | tail", "1 failed", False),
            ('make; echo "exit: $?"', "exit: 2", False), ("export API_TOKEN=<redacted> && echo hi", "Authorization: <redacted>
            ("grep gone f", "Exit code 1\n", True), ("cd . && ls", "a", False), ("rm x", "refused by hook", True)]
    lines = []
    for i, r in enumerate(runs): lines += ev_(*r, i)
    lines += ev_("sleep 1", "", False, 99, run_in_background=True)
    calls = ev.session_calls("\n".join(lines))
    cites = ["true", "false", "pytest x", "make", "export API_TOKEN=<redacted> && echo hi", "! grep gone f", "ls", "rm x", "sleep 1", "cat README.md", "never ran"]
    reply = "report\n\n## Evidence\n\n" + "".join(f"$ {c}\n" for c in cites)
    for target, role in ((folder / "build" / "round-1.md", "builder"), (folder / "reviews" / "round-1" / "behaviour.md", "behaviour")):
        target.write_text(reply)
        print("no record:", ev.evidence_problems(root, folder, target, role))
        out = ev._record_evidence(root, folder, target, "s1", "build", calls)
        print(out)
        print((root / out["record"]).read_text())
        probs = ev.evidence_problems(root, folder, target, role)
        print("\n".join(probs))
        print("causes:", f.mend_causes(role, probs))
        target.write_text("no section\n")
        p = ev.evidence_problems(root, folder, target, role); print(p, f.mend_causes(role, p))
        rec = root / out["record"]; rec.write_text(rec.read_text() + "x\n")
        p = ev.evidence_problems(root, folder, target, role); print(p, f.mend_causes(role, p))
        print(ev._record_evidence(root, folder, target, "s2", "mend", calls))
        p = ev.evidence_problems(root, folder, target, role); print(p, f.mend_causes(role, p))
    EOF
    python3 -c 'import yaml' 2>/dev/null; echo yaml $?; head -20 plugins/factory/scripts/factory.py
Exit: 0
Output:
    #!/usr/bin/env python3
    # /// script
    # requires-python = ">=3.11"
    # dependencies = []
    # ///
    """factory — the mechanical half of the optional sdlc-factory layer.

    The factory's skills hand a change's spec, plan, build and review to agents, inside the change
    loop the `sdlc` plugin runs. This script does what must not be left to a model's reading: which
    change a session is in and whether its stage lets a step start, where `HEAD` was when a run began,
    what verdict each review file holds (`opening()`), which step the loop takes next, and the one
    frontmatter line a step moves.

    It never imports `sdlc.py`. Installed from the marketplace, each plugin is cached on its own, so
    it reads the change folder itself, the same way: frontmatter by line, edited by line, never
    round-tripped (`sdlc.py`'s `stamp_shipped` rule). For `fresh`, `upgrade` and landing alone it runs
    the `sdlc.py` of its own version, beside it (`sdlc_path()`), so ship, base, resolve, upgrade and
    close keep one implementation.

        uv run --script factory.py config

### Call 6

Command:
    uv run --quiet --no-project python -I /tmp/b292.gskgzD/ast_cmp.py /tmp/b292.gskgzD/base/plugins/factory/scripts/factory.py plugins/factory/scripts/factory.py plugins/factory/scripts/evidence.py
Exit: 0
Output:
    moved 52 not in base [] still in factory []
    evidence differs: ['_note_unrecorded']
    lost: [] added: ['_load_evidence', 'evidence', 'factory']
    factory differs: ['finding_section', 'on_paths']

### Call 7

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --no-project python /tmp/b292.gskgzD/drive.py /tmp/b292.gskgzD/base/plugins/factory/scripts/factory.py . > /tmp/b292.gskgzD/base.out && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --no-project python /tmp/b292.gskgzD/drive.py plugins/factory/scripts/factory.py . > /tmp/b292.gskgzD/new.out && diff /tmp/b292.gskgzD/base.out /tmp/b292.gskgzD/new.out && wc -l /tmp/b292.gskgzD/base.out /tmp/b292.gskgzD/new.out && cat /tmp/b292.gskgzD/new.out
Exit: 0
Output:
    Output:
        refused by hook

    ### Call 9

    Command:
        sleep 1
    Exit: none (it ran in the background)
    Output:


    reviews/round-1/behaviour.md: `rm x`: its last run has no exit (refused by hook)
    reviews/round-1/behaviour.md: `sleep 1`: its last run has no exit (it ran in the background)
    reviews/round-1/behaviour.md: `cat README.md`: the session never ran it; if you read it with Read, it is no command: cite what you ran, or name the file in prose
    reviews/round-1/behaviour.md: `never ran`: the session never ran it
    causes: ['read-cited', 'never-run', 'no-exit']
    ['reviews/round-1/behaviour.md has no `## Evidence` section: each command your claims rest on, as `$ <command>`'] ['no-evidence']
    ["reviews/round-1/behaviour.md: its evidence record, build/round-1.behaviour.evidence.md, isn't one the script wrote: no command it cites can be checked"] ['no-record']
    {'record': None, 'problem': "no evidence record: build/round-1.behaviour.evidence.md isn't a record the script wrote"}
    ["reviews/round-1/behaviour.md: its session's evidence record wasn't written (no evidence record: build/round-1.behaviour.evidence.md isn't a record the script wrote): no command it cites can be checked"] ['no-record']

### Call 8

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_evidence_record.py tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 90%]
    .......................                                                  [100%]
    239 passed in 17.91s

### Call 9

Command:
    git grep -nE '^(def |class )?(session_calls|evidence_problems|cited_commands|command_parts|write_evidence_record)\b' -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py --help
Exit: 0
Output:
        resolve             leave a conflicting rebase for the builder
        train               the landing train: what it does next
        land-verdicts       the landing review, and its next step
        accept              run a change's acceptance checks through sdlc.py
                            accept; never pre-approved
        cases               run a change's skills' cases through sdlc.py run-
                            cases; paid, never allowed
        land-fix            a fix the person asked for at landing
        ready               the changes ready to land, in the order to land them
        escapes             escaped bugs and the diffs that let them in
        report-dir          a fresh run folder under .sdlc/reports/
        score               score an eval's run against the last one
        slice               the code a review of old code looks at
        answer              answer an open ledger line as autopilot, under its run
                            lock
        autopilot           run the factory from seed to landing, unattended,
                            within bounds

    options:
      -h, --help            show this help message and exit

### Call 11

Command:
    cat > /tmp/b292.gskgzD/refs.py <<'EOF'
    import ast, sys
    from pathlib import Path
    d = Path("plugins/factory/scripts")
    names = set()
    for n in ast.parse((d / "evidence.py").read_text()).body:
        if isinstance(n, ast.FunctionDef): names.add(n.name)
        elif isinstance(n, ast.Assign): names |= {t.id for t in n.targets if isinstance(t, ast.Name)}
    names.discard("factory")
    bad = []
    for p in [*d.glob("*.py"), *Path("tests").glob("*.py"), *Path("scripts").glob("*.py")]:
        if p.name == "evidence.py": continue
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == "factory" and n.attr in names:
                bad.append(f"{p}:{n.lineno} factory.{n.attr}")
            if p.parent == d and isinstance(n, ast.Name) and n.id in names:
                bad.append(f"{p}:{n.lineno} bare {n.id}")
    print(len(names), "names;", bad or "no stale references")
    EOF
    uv run --quiet --no-project python -I /tmp/b292.gskgzD/refs.py
Exit: 0
Output:
    52 names; no stale references

### Call 12

Command:
    uv run --quiet --no-project python -I /tmp/b292.gskgzD/refs.py
Exit: 0
Output:
    52 names; no stale references

