# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d23363e1-6aaf-40f6-9083-f9fa3f6922a8
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    AGENTS.md:355:<<<<<<< HEAD
    AGENTS.md:400:=======
    AGENTS.md:591:>>>>>>> 83bae133 (The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files)
    plugins/factory/scripts/factory.py:7605:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:7613:=======
    plugins/factory/scripts/factory.py:7621:>>>>>>> 83bae133 (The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files)

### Call 2

Command:
    git show 83bae133 -- AGENTS.md; sed -n 7595,7625p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """`instruct --hook` (485 R12), the factory's `SessionStart` hook after a context summary:
        plain text, never JSON, for the session's context. In an agent's session
        (`AGENT_SESSION_ENV`) nothing. Else a line telling the session to read `orienting.md` again,
        by its path in the running plugin; then, inside git, the open lines in rank order, each led
        by its name with its words indented beneath, or by its words with no name (504), or that
        none is open, and any problem reading the ledger. Writes nothing, opens no lock, and exits 0
        whatever it meets."""
    =======
        """`instruct --hook` (485 R12, 508 R13), the factory's `SessionStart` hook after a context
        summary: plain text, never JSON, for the session's context. In an agent's session
        (`AGENT_SESSION_ENV`) nothing. Else a line naming `orienting.md` by its path in the running
        plugin and the file's text whole, so the session needs no `Read` of it; one it can't read
        gives the line telling the session to read it again, with the problem (508 R14). Then, inside
        git, the open lines in rank order, or that none is open, and any problem reading the ledger.
        Writes nothing, opens no lock, and exits 0 whatever it meets."""
    >>>>>>> 83bae133 (The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files)
        if os.environ.get(AGENT_SESSION_ENV):
            return 0
        path = PROMPTS_DIR / "orienting.md"
        try:

### Call 3

Command:
    python3 - <<'E'
    p='AGENTS.md'
    L=open(p).read().split('\n')
    # lines 355 (idx354) marker; keep 356..399; drop 400..591
    new=L[:354]+L[355:399]+L[591:]
    open(p,'w',newline='\n').write('\n'.join(new))
    E
    grep -n 'The factory.s one hook' AGENTS.md; grep -c '^<<<<<<<\|^=======$\|^>>>>>>>' AGENTS.md
Exit: 0
Output:
    374:`[machine] slots`, on locks in the git common dir, never `sdlc.lock`. The factory's one hook is
    0

### Call 4

Command:
    sed -n 374,376p AGENTS.md; sed -n 7613,7660p plugins/factory/scripts/factory.py; git diff --stat | tail -3
Exit: 0
Output:
        """`instruct --close S<n>` (434 R5): append a `close` row, `why: said`, for an open line;
        refused, writing nothing, in an agent's session, or for an id with no line or one closed."""
        if why := _agent_refusal("instruct --close"):
            return emit({"refusals": [why]}, 1)

        def refuse(rows: list[dict]) -> str | None:
            state = next((s for s in run_records.instruction_state(rows, []) if s["id"] == ident), None)
            if state is None:
                return f"{ident} is no line in the supervisor ledger"
            return None if state["open"] else f"{ident} is closed already"

        try:
            append_instruction(root, {"kind": "close", "id": ident, "by": "person", "why": "said"},
                               refuse)  # fmt: skip
        except ValueError as e:
            return emit({"refusals": [str(e)]}, 1)
        except OSError as e:
     plugins/factory/scripts/factory.py                 | Unmerged
     plugins/factory/scripts/factory.py                 | 28 ++++++++++++++--------
     5 files changed, 27 insertions(+), 13 deletions(-)

### Call 5

Command:
    grep -c '^<<<<<<<\|^>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py; ls tests | grep -i -E 'hook|instruct|orient|modules'
Exit: 0
Output:
    AGENTS.md:0
    plugins/factory/scripts/factory.py:0
    test_modules.py

### Call 6

Command:
    uv run --group dev pytest -q tests/test_modules.py -n 2 2>&1 | tail -3; uv run --group dev pytest -q tests -k "instruct and hook" -n 2 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 78%]
    .......................................                                  [100%]
    183 passed in 16.78s


    no tests ran in 8.66s

