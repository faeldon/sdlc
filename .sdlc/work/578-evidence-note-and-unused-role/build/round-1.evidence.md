# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 529b4c92-2973-4c19-86cb-76762b0adf18
Task: build

### Call 1

Command:
    cd .sdlc/work/578-evidence-note-and-unused-role && ls -la && cat intent.md spec.md plan.md 2>/dev/null; cat decisions.md notes.md 2>/dev/null
Exit: 1
Output:
      name.

    ## Constraints

    - No change to how any citation is judged: the problems `evidence_problems()` and
      `never_ran_findings()` give are the same for the same reply and record.
    - The note stays one constant, written the same into every record.

    ## Open questions

    ## Approach

    In `evidence.py`, drop `role` from `_wrong()`'s signature and from its call in `_judged()`
    (`_judged()` keeps its own `role`, which it still reads for `RUNS_THE_CHANGE`). Reword
    `EVIDENCE_NOTE`'s middle sentence to: a builder's or a resolver's reply cites commands in its
    `## Evidence`, and the script checks each against this record's last run of it; a behaviour
    reviewer's record is judged alone, by what it ran. Run the evidence and module tests, then
    `./check.sh`.

    Nits taken in: 2026-12-25-9, 2026-12-25-10.

### Call 2

Command:
    cd plugins/factory/scripts && grep -n "_wrong\|EVIDENCE_NOTE\|def _judged" -A3 evidence.py | head -80; grep -rn "EVIDENCE_NOTE\|_wrong\|cites commands" ../../../tests ../../../docs ../README.md ../../../README.md | head
Exit: 0
Output:
    --
    1382:            if wrong := _wrong(part or command, run, role):
    1383-                at = f"`{shown}`: `{_shown(part)}`" if part else f"`{shown}`"
    1384-                problems.append(_problem(f"{where}: {at}: {wrong}"))
    1385-        if runs:
    --
    1439:        before = f"# Evidence: {name}\n\n{EVIDENCE_NOTE}\n\n"
    1440-    k = sum(1 for line in _lines(before) if line.startswith("## Run ")) + 1
    1441-    shapes = factory.evidence_redact(root)
    1442-    told = evidence_run_text(k, session, task, redacted_calls(calls, shapes), replaced)
    ../../../tests/test_lifecycles.py:84:def test_a_missing_or_wrong_cell_is_named() -> None:
    ../../../tests/test_retro.py:1792:    "fresh=2 fresh_wrong=1"
    ../../../tests/test_retro.py:1824:    assert (found["fresh"], found["fresh_wrong"], found["fresh_counted"]) == (2, 1, 1)
    ../../../tests/test_retro.py:1896:def test_an_id_in_the_wrong_doc_or_form_is_a_problem(parse, text: str, problem: str) -> None:
    ../../../tests/test_findings.py:187:        "intentional=0 minor=0 fresh=0 fresh_wrong=0 agents=0 passes=0 passes_wrong=0"
    ../../../tests/test_findings.py:190:        "fixed=0 recorded=0 wrong=0 intentional=0 minor=0 fresh=0 fresh_wrong=0 agents=0 "
    ../../../tests/test_findings.py:191:        "passes=0 passes_wrong=0"
    ../../../tests/test_findings.py:219:    assert trailer.endswith("fresh=2 fresh_wrong=1 agents=0 passes=0 passes_wrong=0")
    ../../../tests/test_findings.py:221:    assert (parsed["fresh"], parsed["fresh_wrong"]) == (2, 1)
    ../../../tests/test_findings.py:557:    tail = " agents=0 passes=0 passes_wrong=0"

### Call 3

Command:
    sed -n 185,200p evidence.py; sed -n 1299,1330p evidence.py; cd ../../.. && grep -rln "checks each against\|judged alone\|EVIDENCE_NOTE" tests plugins docs README.md AGENTS.md
Exit: 0
Output:
            return _flipped(known, flip)
        if piped:
            return (f"{CITED_PART_RUN} `{shown}`, whose exit is its pipe's last stage's: run it "
                    "unpiped, or after `set -o pipefail`")  # fmt: skip
        # `&&` tells a part's exit only when it is 0, which `!` refuses (300).
        join = "" if text.startswith(NEGATED) else ", or join it with `&&`"
        return (f"{CITED_PART_RUN} `{shown}`, whose exit doesn't tell for it: run it on its "
                f"own{join}")  # fmt: skip


    def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
        """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge,
    tests/test_modules.py
    tests/fixtures/evidence-327-behaviour.evidence.md
    tests/fixtures/evidence-560-behaviour.evidence.md
    tests/fixtures/evidence-part-behaviour.evidence.md
    tests/fixtures/evidence-561-behaviour.evidence.md
    plugins/factory/scripts/evidence.py
    plugins/factory/skills/land/SKILL.md
    docs/REFERENCE.md

### Call 4

Command:
    grep -n "checks each against\|judged alone\|EVIDENCE_NOTE\|last run of it" plugins/factory/skills/land/SKILL.md docs/REFERENCE.md plugins/factory/README.md tests/test_modules.py; grep -rn "EVIDENCE_NOTE\|last run of it" tests/*.py plugins/factory/tests 2>/dev/null | head
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:238:took from their answer, never their words. `--begin` checks each against the batch and the four,
    docs/REFERENCE.md:1210:`landed`, through `sdlc.py intake`. It checks each against the code and the closed changes, and
    tests/test_modules.py:332:    "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",
    tests/test_modules.py:332:    "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",

### Call 5

Command:
    cat > /tmp/578-note.py <<'EOF'
    EOF
    python3 - <<'EOF'
    import re
    p='.sdlc/work/578-evidence-note-and-unused-role/checks.md'
    s=open(p).read()
    old=s[s.index("```sh\ntr -s"):]
    new='''```sh
    python3 -c 'import ast, sys; t = ast.parse(open("plugins/factory/scripts/evidence.py").read()); n = [ast.literal_eval(a.value) for a in t.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", "") == "EVIDENCE_NOTE"][0]; sys.exit(0 if "A builder\\x27s or a resolver\\x27s reply cites commands in its `## Evidence`, and the script checks each against this record\\x27s last run of it; a behaviour reviewer\\x27s record is judged alone, by what it ran." in n and n.endswith("Never edited: `land` refuses a record it didn\\x27t write.") else 1)'
    ```
    '''
    open(p,'w',newline='\n').write(s.replace(old,new))
    EOF
    rm /tmp/578-note.py; tail -5 .sdlc/work/578-evidence-note-and-unused-role/checks.md
Exit: 0
Output:
    Only rewording the note back could fail it.

    ```sh
    python3 -c 'import ast, sys; t = ast.parse(open("plugins/factory/scripts/evidence.py").read()); n = [ast.literal_eval(a.value) for a in t.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", "") == "EVIDENCE_NOTE"][0]; sys.exit
    ```

### Call 6

Command:
    grep -q '^def _wrong(text: str, run: Run) -> str | None:$' plugins/factory/scripts/evidence.py && grep -q 'wrong := _wrong(part or command, run):' plugins/factory/scripts/evidence.py && ! grep -q '_wrong(.*role' plugins/factory/scripts/evidence.py; echo "check1 exit $?"; python3 -c 'import ast, sys; t = ast.parse(open("plugins/factory/scripts/evidence.py").read()); n = [ast.literal_eval(a.value) for a in t.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", "") == "EVIDENCE_NOTE"][0]; sys.exit(0 if "A builder\x27s or a resolver\x27s reply cites commands in its `## Evidence`, and the script checks each against this record\x27s last run of it; a behaviour reviewer\x27s record is judged alone, by what it ran." in n and n.endswith("Never edited: `land` refuses a record it didn\x27t write.") else 1)'; echo "check2 exit $?"
Exit: 0
Output:
    check1 exit 1
    check2 exit 1

### Call 7

Command:
    ls tests | grep -i evid; grep -ln "evidence" tests/*.py | head -20; grep -rn "_wrong(" plugins tests --include=*.py
Exit: 0
Output:
    tests/round_gate.py
    tests/test_autopilot.py
    tests/test_bugs.py
    tests/test_comment_health.py
    tests/test_config_resolution.py
    tests/test_evidence_record.py
    tests/test_evidence.py
    tests/test_factory_agent.py
    tests/test_factory_depth.py
    tests/test_factory_edits.py
    tests/test_factory_eval.py
    tests/test_factory_loop.py
    tests/test_factory_seed.py
    tests/test_findings.py
    tests/test_function_heat.py
    tests/test_holding.py
    tests/test_land.py
    tests/test_machine.py
    tests/test_modules.py
    (eval):1: no matches found: --include=*.py

### Call 8

Command:
    set -o pipefail; grep -rn "_wrong(" plugins tests | grep -v "fresh_wrong\|passes_wrong"; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_evidence.py tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:1300:def _wrong(text: str, run: Run) -> str | None:
    plugins/factory/scripts/evidence.py:1383:            if wrong := _wrong(part or command, run):
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 11ms
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 44%]
    ........................................................................ [ 66%]
    ........................................................................ [ 89%]
    ...................................                                      [100%]
    323 passed in 54.53s

### Call 9

Command:
    grep -q '^def _wrong(text: str, run: Run) -> str | None:$' plugins/factory/scripts/evidence.py && grep -q 'wrong := _wrong(part or command, run):' plugins/factory/scripts/evidence.py && ! grep -q '_wrong(.*role' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    python3 -c 'import ast, sys; t = ast.parse(open("plugins/factory/scripts/evidence.py").read()); n = [ast.literal_eval(a.value) for a in t.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", "") == "EVIDENCE_NOTE"][0]; sys.exit(0 if "A builder\x27s or a resolver\x27s reply cites commands in its `## Evidence`, and the script checks each against this record\x27s last run of it; a behaviour reviewer\x27s record is judged alone, by what it ran." in n and n.endswith("Never edited: `land` refuses a record it didn\x27t write.") else 1)'
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py && git status --short
Exit: 0
Output:
    All checks passed!
    1 file already formatted
     M plugins/factory/scripts/evidence.py
    ?? .sdlc/work/578-evidence-note-and-unused-role/

### Call 12

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 578
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/578-evidence-note-and-unused-role/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 529b4c92-2973-4c19-86cb-76762b0adf18
Task: mend
Replaced: 9c5ee46f28e1f420

### Call 1

Command:
    python3 -c 'import ast, sys; t = ast.parse(open("plugins/factory/scripts/evidence.py").read()); n = [ast.literal_eval(a.value) for a in t.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", "") == "EVIDENCE_NOTE"][0]; sys.exit(0 if "A builder\x27s or a resolver\x27s reply cites commands in its `## Evidence`, and the script checks each against this record\x27s last run of it; a behaviour reviewer\x27s record is judged alone, by what it ran." in n and n.endswith("Never edited: `land` refuses a record it didn\x27t write.") else 1)'
Exit: 0
Output:
    (Bash completed with no output)

