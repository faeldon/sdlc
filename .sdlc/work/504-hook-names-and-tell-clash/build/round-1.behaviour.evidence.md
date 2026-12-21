# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 16a99bd8-8f89-4607-be36-4361eb3803e8
Task: review

### Call 1

Command:
    cd .sdlc/work/504-hook-names-and-tell-clash && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 0
Output:
    ## Constraints

    - The hook still writes nothing, opens no lock, exits 0 whatever it meets, and prints nothing in
      an agent's session (485 R12).
    - `tell` still refuses inside an agent's session, and still refuses a real clash, before it
      writes anything.

    ## Approach

    In `cmd_instruct_hook()`, when a line has a `name`, print `- <id><rank>: <name>` and each line of
    its words indented beneath. With no name, print as today. Anchor `cmd_tell()`'s check to a ledger
    line's start: `re.search(rf"^\s*- \[[ x]\] {ident_r} \(", was, re.M)`. Extend the hook test and add
    a `tell` test with an in-text `R<n> (`.

    Nits taken in: 2026-12-20-39, 2026-12-20-42.

    ## Open questions

    - Should the hook also print a clarified line's own words and its how-to-check words, as `status`
      does, or only the name and its words?

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/504-hook-names-and-tell-clash && cat .sdlc/work/504-hook-names-and-tell-clash/build/round-1.gate.md | head -20; git diff main --stat | tail -5; git diff main -- plugins/factory/scripts/factory.py
Exit: 0
Output:
         (`AGENT_SESSION_ENV`) nothing. Else a line telling the session to read `orienting.md` again,
    -    by its path in the running plugin; then, inside git, the open lines in rank order, or that
    +    by its path in the running plugin; then, inside git, the open lines in rank order, each led
    +    by its name with its words indented beneath, or by its words with no name (504), or that
         none is open, and any problem reading the ledger. Writes nothing, opens no lock, and exits 0
         whatever it meets."""
         if os.environ.get(AGENT_SESSION_ENV):
    @@ -7616,7 +7619,11 @@ def cmd_instruct_hook(root: Path) -> int:
                            "No open instructions.")  # fmt: skip
                 for line in lines:
                     rank = f" #{line['rank']}" if line["rank"] is not None else ""
    -                out.append(f"- {line['id']}{rank}: {line['words']}")
    +                if line.get("name"):  # name-led, as `status` prints it (504)
    +                    out.append(f"- {line['id']}{rank}: {line['name']}")
    +                    out += [f"  {w}" for w in line["words"].splitlines()]
    +                else:
    +                    out.append(f"- {line['id']}{rank}: {line['words']}")
                 out += [f"- problem: {p}" for p in problems]
         except Exception as e:  # noqa: BLE001 - a hook never fails the session it starts
             out.append(f"- problem: couldn't read the supervisor ledger: {e}")

### Call 3

Command:
    uv run --group dev pytest tests/test_supervisor.py tests/test_factory_decisions.py -q -n 2 -k "hook or tell" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 0.99s

### Call 4

Command:
    git diff main -- tests/test_supervisor.py | head -40; grep -n "def test.*instruct.*hook\|def test.*named" tests/test_supervisor.py | head
Exit: 0
Output:
    +    words indented beneath; a line with no name prints its words as before; ranked first."""
    +    root, tree = _scene(tmp_path)
    +    _words(root, "no name here")
    +    assert _instruct(capsys, tree, None)[0] == 0
    +    _words(root, "build 288's milestones\nthen the rest")
    +    _name(root, "Build the newer milestones")
    +    assert _instruct(capsys, tree, None, "1")[0] == 0
    +    code, out = _hook(capsys, monkeypatch, root)
    +    assert code == 0, out
    +    lines = out.splitlines()
    +    assert "- S2 #1: Build the newer milestones" in lines, out
    +    named = lines.index("- S2 #1: Build the newer milestones")
    +    assert lines[named + 1 : named + 3] == ["  build 288's milestones", "  then the rest"], out
    +    assert "- S1: no name here" in lines and lines.index("- S1: no name here") > named, out
    +
    +
     # ---------------------------------------------------------------- R10, R12: start


    660:def test_the_hook_leads_a_named_line_with_its_name(tmp_path, capsys, monkeypatch) -> None:

