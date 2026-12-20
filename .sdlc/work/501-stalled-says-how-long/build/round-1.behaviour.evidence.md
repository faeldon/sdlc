# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d879c836-bbdc-4286-82eb-ed50e85bb4a4
Task: review

### Call 1

Command:
    cd .sdlc/work/501-stalled-says-how-long && ls; cat intent.md; ls build; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    Waited: 160.7
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    fd7f1961 Close 498-bare-number-citations-match
    0206993c Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record
    7562e9b4 Close 496-deploy-test-sigkill-on-windows

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/501-stalled-says-how-long && git status --short; git diff HEAD --stat; git diff HEAD -- scripts | head -150
Exit: 0
Output:
         # Last, so the answer to "what needs me?" is the line the eye ends on: the board's last state.
    @@ -14313,6 +14335,8 @@ def cli_status(root: Path, home: Path, args) -> int:
         for rec in a["open"] + a["ready"]:
             rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
         now = datetime.now(UTC).timestamp()
    +    # The clock every reading below takes as its `now`, and the Stalled lines say a stall from.
    +    a["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
         # Read once, not per change: each read is a `git show` of the base branch.
         deadline = _park_deadline_at(home, a["trunk"])
         loop_idle = _loop_reading(home)
    @@ -14356,7 +14380,7 @@ def cli_status(root: Path, home: Path, args) -> int:
                 "land_stop": factory_records.read_land_stop(folder) if rec["stage"] == "test" else None,
                 "mode": run_mode(folder),
                 "change": f"{rec['id']}-{rec['slug']}",
    -            "now": datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    +            "now": a["now"],
             }  # fmt: skip
             # A landing in flight, and a record that won't read, as the board reads them.
             reading["in_flight"], problem = factory_records.landing(folder, rec["stage"])

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_stalled.py tests/test_board.py -k "stall or yours or deploy" 2>&1 | tail -8; grep -n '"now"' scripts/board.py | head
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................................                                   [100%]
    38 passed in 2.56s
    573:        entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    636:        entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    748:    idle = sdlc.idle_for(stall["since"], entry.get("now")) if stall else None

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py status 2>&1 | grep -n -i stalled | head
Exit: 0
Output:
    1:<path-to-clone>/.claude/worktrees/501-stalled-says-how-long/.sdlc/work — 5 open, 6 total   today: 2026-12-20
    8:    501  T1 build      0d  stalled-says-how-long        intent plan  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago
    9:                              501 — A stalled change says how long it has sat, and the deploy drawer names no cause it can't know

### Call 5

Command:
    python3 -I -c "
    import importlib.util as u
    s=u.spec_from_file_location('s','scripts/sdlc.py');m=u.module_from_spec(s);s.loader.exec_module(m)
    f=m.idle_for
    print(f('2026-12-20T10:00:00Z','2026-12-20T10:25:00Z'),'|',f('2026-12-20T10:00:00Z','2026-12-20T12:00:00Z'),'|',f('2026-12-17T10:00:00Z','2026-12-20T10:00:00Z'),'|',f('2026-12-20T10:00:00Z','2026-12-20T10:01:00Z'))"
Exit: 1
Output:
    Traceback (most recent call last):
      File "<string>", line 3, in <module>
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "scripts/sdlc.py", line 65, in <module>
        import tomllib
    ModuleNotFoundError: No module named 'tomllib'

