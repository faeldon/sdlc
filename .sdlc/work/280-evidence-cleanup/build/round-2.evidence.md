# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bd36c781-4a5d-4e88-9088-f32767d29415
Task: rework

### Call 1

Command:
    grep -n "SECRET_NAME\|max_tokens\|^# history for good\|stops nothing, and the reply is judged" plugins/factory/scripts/factory.py; grep -n "def test_redaction_keeps" -A22 tests/test_evidence_record.py
Exit: 0
Output:
    312-    kept = ["max_tokens: <redacted>, "num_tokens=<redacted>, '"private": <redacted>, "tokenizer: <redacted>,
    313-            "password_hash_rounds: <redacted>  # fmt: skip
    314-    for line in kept:
    315-        assert factory._redacted(line) == line, line
    316-    key = "sk-" + "ant-" + "api03-" + "Zz9" * 10
    317-    for line, value in (
    318-        (f"api_key: <redacted>, key),
    319-        ("x-api-key: plainvalue123", "plainvalue123"),
    320-        ("access_token=<redacted>, "abc123"),
    321-        ("CLIENT_SECRET = <redacted>, "hush"),
    322-        ("AWS_SECRET_ACCESS_KEY=<redacted>, "zzz"),
    323-        ("credentials: <redacted>, "hidden"),
    324-        ("DB_PASSWORD: <redacted>, "hunter2"),
    325-    ):
    326-        got = factory._redacted(line)
    327-        assert value not in got and factory.REDACTED in got, (line, got)
    328-
    329-
    330-def test_the_record_holds_no_refused_line(tmp_path, capsys, monkeypatch) -> None:
    331-    """R4: the record is written through `_own_folder()` and `_placeholders()`, so the repo's

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_evidence_record.py'
    s=open(p).read()
    old=s[s.index('def test_redaction_keeps_a_key_that_only_holds_a_secrets_word'):s.index('    key = "sk-" + "ant-"')]
    new='''def test_redaction_keeps_a_count_of_tokens() -> None:
        """280: a key naming a count of tokens (`max_tokens`, `num_tokens`, `tokens_used`) is kept;
        any other name holding a secret's word is still redacted, its value gone, a suffix after the
        word included (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`), as 244 redacted it."""
        for line in ("max_tokens: <redacted>, "num_tokens=<redacted>, "tokens_used: <redacted>
            assert factory._redacted(line) == line, line
    '''
    s=s.replace(old,new)
    old2='''        ("DB_PASSWORD: <redacted>, "hunter2"),
        ):'''
    assert old2 in s
    s=s.replace(old2,'''        ("DB_PASSWORD: <redacted>, "hunter2"),
            ("SECRET_KEY_BASE=<redacted>, "abc123def"),
            ("DB_PASSWORD_PROD=<redacted>, "hunter2"),
            ("token_value=<redacted>, "zzz"),
            ("password_file=<redacted>, "/run/pw"),
        ):''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k count_of_tokens 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: ('SECRET_KEY_BASE=<redacted>, 'SECRET_KEY_BASE=<redacted>
    E           assert ('abc123def' not in 'SECRET_KEY_BASE=<redacted>
    E
    E             'abc123def' is contained here:

### Call 3

Command:
    sed -n 1988,2000p plugins/factory/scripts/factory.py; sed -n 7090,7096p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # What a record never holds (round 1, security C1): a credential a call printed or named, each
    # shape written as `REDACTED`, in its command and in all of its output before the tail is cut, so a
    # key block cut in half is still found. A record is committed and pushed: a secret in it is in the
    # history for good. A name is a secret's when it ends in a secret's word (`GH_TOKEN`,
    # `client_secret`, `x-api-key`), never when it only holds one: `max_tokens: <redacted> is kept (280).
    REDACTED = "<redacted>"
    SECRET_NAME = <redacted>
        r"[A-Za-z0-9_-]*?(?:token|secret|password|passwd|passphrase|api[-_]?key|access[-_]?key"
        r"|secret[-_]?key|private[-_]?key|credentials?)(?![A-Za-z0-9_])"
    )
    SECRET_SHAPES = <redacted>
        # A PEM private key block, its end line or the output's end closing it.
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written stops nothing, and the reply is judged as before (R6).
        if role in EVIDENCE_ROLES and evidence_record(folder, target) is not None:
            out["evidence"] = _record_evidence(root, folder, target, session, task, calls)
        if task in ("mend", "land-mend"):

### Call 4

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:60]
        s=s.replace(old,new)
    rep('''# history for good. A name is a secret's when it ends in a secret's word (`GH_TOKEN`,
    # `client_secret`, `x-api-key`), never when it only holds one: `max_tokens: <redacted> is kept (280).
    REDACTED = "<redacted>"
    SECRET_NAME = <redacted>
        r"[A-Za-z0-9_-]*?(?:token|secret|password|passwd|passphrase|api[-_]?key|access[-_]?key"
        r"|secret[-_]?key|private[-_]?key|credentials?)(?![A-Za-z0-9_])"
    )
    ''','''# history for good. Conservative: any name holding a secret's word is a secret's, a suffix after
    # the word included (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`), but for `tokens`, a count of them
    # (`max_tokens: <redacted>, never a token (280).
    REDACTED = "<redacted>"
    SECRET_NAME = <redacted>
        r"[A-Za-z0-9_-]*(?:token(?!s)|secret|password|passwd|passphrase|api[-_]?key|apikey|private"
        r"|credential)[A-Za-z0-9_]*"
    )
    ''')
    rep('''    # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written stops nothing, and the reply is judged as before (R6).''','''    # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "count_of_tokens or no_secret or record_holds_no_refused or round_trips" 2>&1 | tail -1
Exit: 0
Output:
    4 passed, 28 deselected in 0.31s

### Call 5

Command:
    grep -n "SECRET_NAME\|redaction_keeps\|max_tokens" -A4 .sdlc/work/280-evidence-cleanup/plan.md | head -30
Exit: 0
Output:
    20:  - `SECRET_NAME`: the name must end in a secret's word (`token`, `secret`, `password`,
    21-    `passwd`, `passphrase`, `api_key`/`api-key`/`apikey`, `access_key`, `secret_key`,
    22:    `private_key`, `credential(s)`), never merely hold one, so `max_tokens` and `num_tokens`
    23-    survive. `Authorization:<redacted>
    24-    redacted as before.
    25-- `plugins/factory/scripts/landing.py`: the resolver's own records include `runs/unrecorded`, so
    26-  a failed write is named as such, not as a stray edit.
    --
    37:1. Redaction narrowed (self-contained): test `max_tokens: <redacted> survives, `api_key: <redacted> doesn't.
    38-2. Failed write recorded in `runs/unrecorded` and named by `evidence_problems()`.
    39-3. Fallback removed: a missing / unvouched record is a stop naming it; helpers and old-rule tests
    40-   updated so the suite is green.
    41-4. Docs.
    --
    47:- `test_redaction_keeps_a_key_that_only_holds_a_secrets_word`: `max_tokens: <redacted> survives,
    48-  `api_key: <redacted> and other names ending in a secret's word don't (Outcome 3).
    49-- `test_a_failed_record_files_the_reply_and_is_named`: a failed write goes to `runs/unrecorded`
    50-  and is named, a later written run clears it, and a failed later run is named beside an earlier
    51-  vouched record (Outcome 2).

### Call 6

Command:
    python3 - <<'EOF'
    p='.sdlc/work/280-evidence-cleanup/plan.md'
    s=open(p).read()
    old=s[s.index("  - `SECRET_NAME`: the name must end"):s.index("- `plugins/factory/scripts/landing.py`")]
    s=s.replace(old,'''  - `SECRET_NAME`: 244's wide match kept (any name holding a secret's word, a suffix after it
        included, so `SECRET_KEY_BASE` and `DB_PASSWORD_PROD` stay redacted), but `token` followed
        by `s` is no secret's word, so `max_tokens`, `num_tokens` and `tokens_used` survive (round 1:
        the first build's "ends in the word" rule let suffixed secrets through). `x-api-key` is
        matched too. `Authorization:<redacted>
        are redacted as before.
    ''')
    s=s.replace('''- `test_redaction_keeps_a_key_that_only_holds_a_secrets_word`: `max_tokens: <redacted> survives,
      `api_key: <redacted> and other names ending in a secret's word don't (Outcome 3).''','''- `test_redaction_keeps_a_count_of_tokens`: `max_tokens: <redacted> survives; `api_key: <redacted>,
      `SECRET_KEY_BASE=<redacted>, `DB_PASSWORD_PROD=<redacted> and other names holding a secret's word don't
      (Outcome 3).''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -1
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    169 files already formatted
    [This command modified 1 file you've previously read: .sdlc/work/280-evidence-cleanup/plan.md. Call Read before editing.]

### Call 7

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................................                                         [100%]
    32 passed in 3.55s

## Run 2

Session: bd36c781-4a5d-4e88-9088-f32767d29415
Task: mend

### Call 1

Command:
    uv run --group dev ruff check plugins tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 2

Command:
    uv run --group dev ruff format --check plugins tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    169 files already formatted

### Call 3

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................................                                         [100%]
    32 passed in 3.49s

