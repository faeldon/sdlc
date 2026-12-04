# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2e147bf3-ebcd-415b-b63a-7a9676d77126
Task: review

### Call 1

Command:
    cat .sdlc/work/280-evidence-cleanup/build/round-2.gate.md | head -20; grep -n "SECRET_NAME" -B3 -A12 plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    2006-        ),
    2007-        REDACTED,
    2008-    ),  # fmt: skip
    --
    2010-    # `NAME=value`, `NAME: value`, `"name": "value"`, a name holding a secret's word.
    2011-    (
    2012-        re.compile(
    2013:            rf"""(\b{SECRET_NAME}["']?\s*[=:]\s*)("[^"\n]*"|'[^'\n]*'|[^\s,;]+)""",
    2014-            re.I,
    2015-        ),
    2016-        rf"\g<1>{REDACTED}",
    2017-    ),  # fmt: skip
    2018-    (re.compile(r"(\bauthorization\s*:\s*)[^\n]+", re.I), rf"\g<1>{REDACTED}"),
    2019-    (re.compile(r"(\bbearer\s+)[A-Za-z0-9._~+/=-]+", re.I), rf"\g<1>{REDACTED}"),
    2020-    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"), REDACTED),
    2021-    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}"), REDACTED),
    2022-    (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"), REDACTED),
    2023-    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), REDACTED),
    2024-    (re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{10,}"), REDACTED),
    2025-)

### Call 2

Command:
    uv run --group dev pytest tests/test_evidence_record.py -q -k redaction 2>&1 | tail -5; grep -n "SECRET_KEY_BASE\|DB_PASSWORD_PROD" tests/test_evidence_record.py | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 31 deselected in 0.03s
    312:    word included (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`), as 244 redacted it."""
    324:        ("SECRET_KEY_BASE=<redacted>, "abc123def"),
    325:        ("DB_PASSWORD_PROD=<redacted>, "hunter2"),

### Call 3

Command:
    ls .sdlc/work/280-evidence-cleanup; sed -n 1,200p .sdlc/work/280-evidence-cleanup/checks.md 2>/dev/null | head -60
Exit: 0
Output:
    build
    intent.md
    notes.md
    plan.md
    reviews
    runs

