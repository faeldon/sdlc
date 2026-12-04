# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 98f62445-9d27-4d3b-90bc-50268de5b133
Task: review

### Call 1

Command:
    cat .sdlc/work/276-stop-on-agent-ledger-edit/build/round-2.gate.md | head -20; grep -n "\.before\|def edit_problems\|def session_edits" plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh
    Build: 807ec1748bd29435
    Exit: 0
    Seconds: 255.9
    Waited: 16.2
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    4176:def session_edits(
    4182:    and a file there before gets a copy of it as it was, `runs/<name>.<session>.before`, written
    4203:            copy = Path("runs") / f"{Path(rel).name}.{tag}.before"
    4218:def edit_problems(root: Path, folder: Path) -> list[str]:

### Call 2

Command:
    sed -n 4150,4290p plugins/factory/scripts/factory.py; grep -n "before" tests/test_factory_edits.py | head -30
Exit: 0
Output:
            except ValueError:
                continue
            if isinstance(row, dict) and row.get("change") == folder.name and "closes" in row:
                found.append(str(row["closes"]))
        return found


    53:    [copy] = (folder / "runs").glob("decisions.md.*.before")
    73:    assert not list((folder / "runs").glob("spec.md*.before")), "nothing was there to keep"
    122:    before = factory.watched_texts(folder)
    124:    problem = factory.session_edits(root, folder, "builder", "fix", "s-2", before)
    129:    copy = folder / "runs" / "decisions.md.s-2.before"
    151:    before = factory.watched_texts(folder)
    153:    assert factory.session_edits(root, folder, "builder", "land-fix", "s-1", before)
    168:    before = factory.watched_texts(folder)
    170:    for name in ("decisions.md.before", "decisions.md.s-1.before"):
    173:    assert factory.session_edits(root, folder, "builder", "fix", "s-1", before)
    174:    copy = folder / "runs" / "decisions.md.s-1.before"
    177:    assert "decisions.md.s-1.before" in problem and "decisions.md.before" not in problem, problem
    180:    assert ".before" not in problem and "WAS" in problem, problem

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_edits.py -q 2>&1 | tail -5; cat .sdlc/work/276-stop-on-agent-ledger-edit/checks.md
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed in 39.87s
    [31m[bat error][0m: '.sdlc/work/276-stop-on-agent-ledger-edit/checks.md': No such file or directory (os error 2)

