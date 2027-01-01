# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 87c9cbfc-e15f-487d-84dd-19c336cd96f2
Task: direct

### Call 1

Command:
    cat .sdlc/work/811-query-change-records/decisions.md; grep -n "^R8\." -A14 .sdlc/work/811-query-change-records/spec.md | head -20
Exit: 0
Stages: 0 0
Output:
      - WHY: the schema doesn't depend on history
      - REASON: spec
    - [x] D4 (behaviour round 1, finding): `change.tier` holds the text `'None'` in 29 rows, for example `001-test-triage`. Every other row holds `'1'`, `'2'` or `'unknown'`. The spec doesn't say what an unset tier should be, so it stops nothin
    - [x] R1 (person, direction): change R8 to: Rows from other repos exist only in the plugin's own repo with `.sdlc/hosts.local`, and only in `change` and `gate_attempt`. Each one is labelled `host-<k>`, `k` by the list's order, with the chan
    - [x] R2 (person, direction): fix it: a change with no tier recorded has a null `tier`, never the text `None`.
    66:R8. Rows from other repos exist only in the plugin's own repo with `.sdlc/hosts.local`, and only in
    67-`change` and `gate_attempt`. Each one is labelled `host-<k>`, `k` by the list's order, with the
    68-change named `host-<k>:<n>`. They come after `_host_safe()`, and every string left in them is a word
    69-of `_vocabulary()`, which adds the gate record's fixed words (kinds, verdicts, scopes, remotes,
    70-`check`) and nothing else. There are no `session`, `failed_line` or `failed_test` rows for a host. A
    71-test gives a host fixture a unique title, slug, path and test name, and fails if any of them appears
    72-anywhere in the file's bytes. It also fails if any host row is written outside the plugin's own
    73-repo.
    74-
    75-R9. A new config key, `retro.guards` (default `[]`), lists a repo's guard tests. An entry names a
    76-kept case when it equals the case's id, or is the start of the id with `::` or `[` right after it.
    77-It is in `CONFIG_KEYS` and `LIST_KEYS`, and `sdlc.py config` resolves it. A test fails if the
    78-default or that matching rule changes.
    79-
    80-R10. `sdlc.py retro`'s JSON gains `tests.failures`. It has one row for each of `_times()`'s

### Call 2

Command:
    grep -n "^def _close" -A20 tests/test_change_records.py | head -24; grep -n "tier: 2" tests/test_change_records.py
Exit: 0
Output:
    355-    name: str,
    356-    files: dict[str, str] | None = None,
    357-    closed: str = "2026-10-02",
    358-    trailers: tuple[str, ...] = (),
    359-    title: str | None = None,
    360-) -> None:
    361-    """A change's own commit holding its folder's `files`, then its `Close` removing it."""
    362-    nid, slug = name.split("-", 1)
    363-    folder = root / ".sdlc" / "work" / name
    364-    folder.mkdir(parents=True)
    365-    text = INTENT.format(id=nid, slug=slug, title=title or slug.replace("-", " "))
    366-    (folder / "intent.md").write_text(text, encoding="utf-8")
    367-    for rel, body in (files or {}).items():
    368-        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
    369-        (folder / rel).write_text(body, encoding="utf-8")
    370-    when = f"{closed}T12:00:00"
    371-    _git(root, "add", "-A")
    372-    _git(root, "commit", "-q", "-m", f"ship {name}", when=when)
    373-    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    315:tier: 2

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_change_records.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert a in s, a[:60]; s=s.replace(a,b,1)
    rep('''    title: str | None = None,
    ) -> None:
        """A change's own commit holding its folder's `files`, then its `Close` removing it."""
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        text = INTENT.format(id=nid, slug=slug, title=title or slug.replace("-", " "))
    ''','''    title: str | None = None,
        tier: bool = True,
    ) -> None:
        """A change's own commit holding its folder's `files`, then its `Close` removing it; with
        `tier` false, its intent records no tier."""
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        text = INTENT.format(id=nid, slug=slug, title=title or slug.replace("-", " "))
        text = text if tier else text.replace("tier: 2\\n", "", 1)
    ''')
    rep('''def test_records_refuses_a_query_that_writes(''','''def test_a_change_with_no_tier_has_a_null_tier(tmp_path: Path, capsys) -> None:
        """811 R2 (D4): a change whose intent records no tier has a null `tier`, as
        `closed_changes()` gives it, never the text `None`."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", tier=False)
        _close(root, "002-draft-titles")
        code, out = _records(root, capsys, "select name, tier from change order by name")
        assert code == 0, out
        assert out["rows"] == [["001-reopen-drafts", None], ["002-draft-titles", "2"]], out["rows"]


    def test_records_refuses_a_query_that_writes(''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_a_change_with_no_tier_has_a_null_tier 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['001-reopen-drafts', 'None'], ['002-draft-titles', '2']]
    E       assert [['001-reopen...titles', '2']] == [['001-reopen...titles', '2']]
    E
    E         At index 0 diff: ['001-reopen-drafts', 'None'] != ['001-reopen-drafts', None]
    E         Use -v to get more diff

### Call 4

Command:
    grep -n '"tier": None if rec.get' -B3 -A4 scripts/retro.py; sed -n "$(grep -n '^def _change_row' scripts/retro.py | cut -d: -f1),+3p" scripts/retro.py; uv run --group dev ruff format -q scripts/retro.py tests/test_change_records.py; uv run --group dev ruff check -q scripts tests/test_change_records.py; uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | tail -1
Exit: 0
Output:
    3931-    return {
    3932-        "name": rec["name"], "host": None, "sha": rec.get("sha"), "close_sha": rec.get("close_sha"),
    3933-        "close_at": rec.get("close_at"),
    3934:        "tier": None if rec.get("tier") is None else str(rec["tier"]), "way": _way(rec),
    3935-        **{k: ",".join(sorted(ran[k])) or None for k in UNDERNEATH},
    3936-        "rec": rec,
    3937-    }  # fmt: skip
    3938-
    sed: 1: "3928
    6534,+3p
    ": command expected
    29 passed in 6.21s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py records "select sum(tier = 'None'), sum(tier is null) from change where host is null" | python3 -c "import json,sys; print(json.load(sys.stdin)['rows'])"
Exit: 0
Stages: 0 0
Output:
    [[0, 29]]

### Call 6

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 811 > /tmp/b811/check3.log 2>&1; echo "exit $?"; grep -E "FAILED|Remote gate|✔|error" /tmp/b811/check3.log | tail -8
Exit: 0
Stages: 0 0
Output:
    exit 0
    Remote gate run 53074682878 dispatched
    Remote gate passed: run 53074682878
    ✔ Validation passed
    ✔ Validation passed

## Run 2

Session: 87c9cbfc-e15f-487d-84dd-19c336cd96f2
Task: decided

### Call 1

Command:
    grep -n "^SECRET\|^def _host(" -A12 tests/test_change_records.py | head -30; grep -n 'out\["rows"\] == \[\["host-1:1", "host-1"' -B3 -A3 tests/test_change_records.py
Exit: 0
Output:
    789:def _host(tmp_path: Path) -> Path:
    790-    host = _repo(tmp_path, "tern-unique-repo")
    791-    title, slug, path, test = SECRET
    792-    _close(host, f"001-{slug}", {
    793-        "decision.md": "DECISION: READY\n",
    794-        "build/round-1.gate.md": _gate(("FAIL", 7.0, (f"FAILED {path}::{test} - {title}",)),
    795-                                       ("PASS", 8.0, ())),
    796-    }, title=title, trailers=("Sdlc-Mode: factory",))  # fmt: skip
    797-    return host
    798-
    799-
    800-def test_another_repo_s_rows_hold_numbers_and_fixed_words_alone(tmp_path: Path, capsys) -> None:
    801-    """811 R8: in the plugin's own repo with a host list, each host change is a `change` row
    808-    (root / ".sdlc" / "hosts.local").write_text(f"{host.as_posix()}\n", encoding="utf-8")
    809-    code, out = _records(root, capsys, "select name, host, tier, way, sha, close_at from change")
    810-    assert code == 0, out
    811:    assert out["rows"] == [["host-1:1", "host-1", "2", "factory", None, None]], out["rows"]
    812-    code, out = _records(root, capsys, "select change, kind, n, attempt, verdict, exit, seconds, "
    813-                         "scope, record from gate_attempt order by id")  # fmt: skip
    814-    assert out["rows"] == [["host-1:1", "round", 1, 1, "FAIL", "1", 7.0, "full", None],

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_change_records.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert a in s, a[:60]; s=s.replace(a,b,1)
    rep('''SECRET = <redacted>, "quokka-unique-slug", "wombat/unique/path.py", "test_narwhal")
    ''','''SECRET = <redacted>
        "zanzibar-unique-title", "quokka-unique-slug", "wombat/unique/path.py", "test_narwhal",
        "walrus-unique-model",
    )  # fmt: skip
    ''')
    rep('''    title, slug, path, test = SECRET
        _close(host, f"001-{slug}", {
            "decision.md": "DECISION: READY\\n",
            "build/round-1.gate.md": _gate(("FAIL", 7.0, (f"FAILED {path}::{test} - {title}",)),
                                           ("PASS", 8.0, ())),
        }, title=title, trailers=("Sdlc-Mode: factory",))  # fmt: skip
        return host''','''    title, slug, path, test, model = SECRET
        runtime = f"Sdlc-Runtime: claude=2.1.0 models=opus,claude-sonnet-4-5,{model} plugin=1.2.0"
        _close(host, f"001-{slug}", {
            "decision.md": "DECISION: READY\\n",
            "build/round-1.gate.md": _gate(("FAIL", 7.0, (f"FAILED {path}::{test} - {title}",)),
                                           ("PASS", 8.0, ())),
        }, title=title, trailers=("Sdlc-Mode: factory", runtime))  # fmt: skip
        return host''')
    rep('''    row; no title, slug, path or test name of the host is anywhere in the file's bytes. Outside
        the plugin's own repo, the same list adds no row."""''','''    row; no title, slug, path, test name, commit id or model name of another shape of the host is
        anywhere in the file's bytes, and its close date, versions and well-shaped models are in its
        row. Outside the plugin's own repo, the same list adds no row."""''')
    rep('''    code, out = _records(root, capsys, "select name, host, tier, way, sha, close_at from change")
        assert code == 0, out
        assert out["rows"] == [["host-1:1", "host-1", "2", "factory", None, None]], out["rows"]
    ''','''    code, out = _records(root, capsys, "select name, host, tier, way, sha, close_sha, claude, "
                             "models, plugin from change")  # fmt: skip
        assert code == 0, out
        assert out["rows"] == [["host-1:1", "host-1", "2", "factory", None, None, "2.1.0",
                                "claude-sonnet-4-5,opus", "1.2.0"]], out["rows"]  # fmt: skip
        closed = _records(root, capsys, "select close_at from change")[1]["rows"][0][0]
        assert closed == _git(host, "log", "-1", "--format=%cI"), closed
    ''')
    rep('''    for secret in (*SECRET, host.name, host.as_posix()):
            assert secret.encode() not in raw, secret''','''    commits = [_git(host, "rev-parse", r) for r in ("HEAD", "HEAD^")]
        for secret in (*SECRET, host.name, host.as_posix(), *commits, *(c[:7] for c in commits)):
            assert secret.encode() not in raw, secret''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format -q tests/test_change_records.py; uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['host-1:1', 'host-1', '2', 'factory', None, None, ...]]
    E       assert [['host-1:1',...e, None, ...]] == [['host-1:1',...e, None, ...]]
    E
    E         At index 0 diff: ['host-1:1', 'host-1', '2', 'factory', None, None, None, None, None] != ['host-1:1', 'host-1', '2', 'factory', None, None, '2.1.0', 'claude-sonnet-4-5,opus', '1.2.0']
    E         Use -v to get more diff
    [This command modified 1 file you've previously read: tests/test_change_records.py. Call Read before editing.]

### Call 3

Command:
    grep -n "^def _records_hosts" -A40 scripts/retro.py | sed -n 1,60p
Exit: 0
Stages: 0 0
Output:
    3966-def _records_host(got: dict, label: str, vocab: dict, words: set[str]) -> list[dict]:
    3967-    """One read host's rows for `_records_hosts()`, labelled `label`."""
    3968-    out = []
    3969-    ref = _read_at(got["checkout"], got["trunk"])[0]
    3970-    records_of = _records_readers(got["checkout"], got["closed"], ref)
    3971-    for n, rec in enumerate(got["closed"], 1):
    3972-        safe = _host_safe(rec, vocab)
    3973-        row = {"tier": safe["tier"], "way": (safe["metrics"] or {}).get("mode") or "unknown"}
    3974-        attempts = []
    3975-        show, listing = records_of(rec)
    3976-        for record in change_records.gate_records(show, listing, sdlc.run_records):
    3977-            for i, a in enumerate(record["attempts"], 1):
    3978-                code = str(a["exit"] or "")
    3979-                attempts.append({
    3980-                    "kind": record["kind"], "n": record["n"], "attempt": i,
    3981-                    "verdict": a["verdict"], "exit": int(code) if code.isdigit() else None,
    3982-                    "seconds": a["seconds"], "waited": a["waited"], "scope": a["scope"],
    3983-                    "remote": a["remote"], "source": a["source"],
    3984-                })  # fmt: skip
    3985-        (row, attempts), _ = _scrub([row, attempts], words)

### Call 4

Command:
    cat > /tmp/b811/r8.py <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert a in s, a[:60]; s=s.replace(a,b,1)
    rep('''    order, each change `host-<k>:<n>`, with its gate attempts' numbers. Each is reduced by
        `_host_safe()`, and every string left outside `_vocabulary()` and `GATE_WORDS` is dropped
        (`_scrub()`) before the labels go on. No session, line or test row."""''','''    order, each change `host-<k>:<n>`, with its gate attempts' numbers. Each is reduced by
        `_host_safe()`, and every string left outside `_vocabulary()` and `GATE_WORDS` is dropped
        (`_scrub()`) before the labels go on; then its close time and what it ran on, each value
        kept only in its shape (`_shaped()`). No commit id, and no session, line or test row."""''')
    rep('''        (row, attempts), _ = _scrub([row, attempts], words)
    ''','''        (row, attempts), _ = _scrub([row, attempts], words)
            ran = _ran_on(rec)
            row["close_at"] = _shaped(rec.get("close_at"), HOST_DATE_RE)
            row["claude"] = _shaped(",".join(sorted(ran["claude"])), HOST_VERSION_RE)
            row["models"] = _shaped(",".join(sorted(ran["models"])), HOST_MODEL_RE)
            row["plugin"] = _shaped(",".join(sorted(ran["plugin"])), HOST_VERSION_RE)
    ''')
    rep('''def _records_conn(''','''def _shaped(value: object, shape: re.Pattern) -> str | None:
        """The comma-joined parts of `value` `shape` matches whole, the rest dropped; None with
        none (811 R8)."""
        parts = [v for v in str(value or "").split(",") if shape.fullmatch(v)]
        return ",".join(parts) or None


    def _records_conn(''')
    rep('''FAILURES_NOTE = (''','''# The shapes a host change's close time, versions and models are kept in (811 R8): anything else
    # is null, so no name of the host's can ride in them.
    HOST_DATE_RE = re.compile(r"\\d{4}-\\d{2}-\\d{2}(?:T\\d{2}:\\d{2}:\\d{2}(?:\\.\\d+)?(?:Z|[+-]\\d{2}:\\d{2})?)?")
    HOST_VERSION_RE = re.compile(r"\\d+(?:\\.\\d+){1,3}")
    HOST_MODEL_RE = re.compile(r"claude-[a-z0-9][a-z0-9.-]*|opus|sonnet|haiku|fable")
    FAILURES_NOTE = (''')
    open(p,'w').write(s)
    EOF
    python3 /tmp/b811/r8.py && uv run --group dev ruff format -q scripts/retro.py && uv run --group dev ruff check -q scripts tests/test_change_records.py; uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    29 passed in 7.16s
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 5

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['host-1:1', 'host-1', '2', 'factory', None, None, ...]]
    E       assert [['host-1:1',...e, None, ...]] == [['host-1:1',...e, None, ...]]
    E
    E         At index 0 diff: ['host-1:1', 'host-1', '2', 'factory', None, None, '2.1.0', 'claude-sonnet-4-5,opus,walrus-unique-model', '1.2.0'] != ['host-1:1', 'host-1', '2', 'factory', None, None, '2.1.0', 'claude-sonnet-4-5,opus', '1.2.0']

### Call 6

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone 2>&1 | tail -1; git grep -n "numbers and fixed words alone\|fixed words alone" -- docs scripts/retro.py skills | cut -c1-200; sed -n 20,30p scripts/retro.py
Exit: 0
Output:
    1 passed in 2.23s
    docs/REFERENCE.md:3748:`host-<k>` by the list's order, each change `host-<k>:<n>`, holding numbers and fixed words alone:

    In the plugin's own repo alone, with a host list (`.sdlc/hosts.local`, gitignored), it also reads
    the host repos the list names, by git reads alone (`hosts_figures()`, and `records`' host rows,
    `_records_hosts()`). Every figure from them is a number, a bool, null or a word of a fixed
    vocabulary (`_vocabulary()`: the plugin's own skill, command, key and template names, its stages
    and tiers, a gate record's fixed words, and the section's own words); each host
    record is reduced to that before anything sums it (`_host_safe()`), and a string outside it is
    dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.
    Only `sdlc.py hosts` prints paths, to the terminal.

### Call 7

Command:
    sed -n 3744,3752p docs/REFERENCE.md
Exit: 0
Output:
    The query can change nothing and reach nothing else: the file is opened read-only, and only reads,
    selects and functions other than `load_extension` are allowed. A write, an `ATTACH`, a pragma, an
    extension or a second statement is refused, exit 1, with SQLite's reason. In the plugin's own
    repo with a host list, the listed hosts' changes and gate attempts are rows too, labelled
    `host-<k>` by the list's order, each change `host-<k>:<n>`, holding numbers and fixed words alone:
    no title, path, test name or output line, and no session, line or test row. `records` is in
    neither `READ_ONLY` nor a setup's allow list, and no skill runs it: the harness asks each time.

    ## Metrics

### Call 8

Command:
    uv run --group dev ruff format -q scripts tests && uv run --group dev ruff check -q scripts tests && uv run --group dev pytest -q -p no:xdist tests/test_change_records.py tests/test_windows.py tests/test_nothing_local.py 2>&1 | tail -1 && uv run --quiet --script scripts/sdlc.py accept 811 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'])"
Exit: 0
Stages: 0 0
Output:
    496 passed in 13.98s
    True

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py accept 811 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'])"; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 811 > /tmp/b811/check4.log 2>&1; echo "exit $?"; grep -E "FAILED|Remote gate|✔" /tmp/b811/check4.log | tail -6
Exit: 0
Stages: 0 0
Output:
    True
    exit 0
    Remote gate run 53079483427 dispatched
    Remote gate passed: run 53079483427
    ✔ Validation passed
    ✔ Validation passed

