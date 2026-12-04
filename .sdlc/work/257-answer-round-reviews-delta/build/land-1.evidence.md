# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: aea74e5b-c038-4154-87c9-c4b5a5df392c
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_evidence_record.py
Exit: 0
Output:
    725:<<<<<<< HEAD
    779:=======
    794:>>>>>>> e41963c (A round after a person's answer reviews what the answer changed)

### Call 2

Command:
    f=tests/test_evidence_record.py && python3 - <<'E'
    f="tests/test_evidence_record.py"
    s=open(f).read()
    s=s.replace("<<<<<<< HEAD\n","",1).replace("=======\n@pytest","\n\n@pytest",1)
    import re
    s=re.sub(r">>>>>>> e41963c[^\n]*\n","",s)
    open(f,"w",newline="\n").write(s)
    E
    grep -c -E '^(<<<<<<<|=======|>>>>>>>)' $f; uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -5
Exit: 0
Output:
    0
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ............................                                             [100%]
    28 passed in 5.73s

