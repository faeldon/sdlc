# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4013519c-ee4f-4622-a922-a1144fc9e3e7
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_factory_decisions.py tests/test_prompts.py
Exit: 0
Output:
    tests/test_factory_decisions.py:1731:<<<<<<< HEAD
    tests/test_factory_decisions.py:1794:=======
    tests/test_factory_decisions.py:1936:>>>>>>> 0a00789 (A decision approving an artifact records the version approved)
    tests/test_prompts.py:502:<<<<<<< HEAD
    tests/test_prompts.py:504:=======
    tests/test_prompts.py:508:>>>>>>> 0a00789 (A decision approving an artifact records the version approved)

### Call 2

Command:
    python3 - <<'E'
    import re
    p='tests/test_prompts.py'
    s=open(p).read()
    s=s.replace("<<<<<<< HEAD\n","").replace("=======\n","",1)
    s=re.sub(r">>>>>>> 0a00789[^\n]*\n","",s)
    open(p,'w',newline="\n").write(s)
    p='tests/test_factory_decisions.py'
    s=open(p).read()
    s=s.replace("<<<<<<< HEAD\n","").replace("=======\n","\n\n",1)
    s=re.sub(r">>>>>>> 0a00789[^\n]*\n","",s)
    open(p,'w',newline="\n").write(s)
    E
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_factory_decisions.py tests/test_prompts.py; sed -n 1790,1800p tests/test_factory_decisions.py; uv run --group dev ruff format --check tests/test_factory_decisions.py tests/test_prompts.py
Exit: 0
Output:
        assert factory.reconsider_look(text) == want
        assert sdlc.factory_records.reconsider_look(text) == want
        assert factory.reconsider_look("DECISION: ESCALATE\n\nWhy.\n") is None


    # ---------------------------------------------------------------- the version a decision approved


    def _write_ledger(root: Path, text: str) -> Path:
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decisions.md").write_text("# Decisions\n\n" + text, encoding="utf-8")
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted
    [This command modified 2 files you've previously read: tests/test_prompts.py, tests/test_factory_decisions.py. Call Read before editing.]

### Call 3

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 34%]
    ........................................................................ [ 68%]
    ...................................................................      [100%]
    211 passed in 30.39s

