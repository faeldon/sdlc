# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4bc2f171-1bf4-4da3-ad71-c184066a9557
Task: build

### Call 1

Command:
    cd .sdlc/work/548-tmp-marked-once && ls -la . && cat intent.md spec.md plan.md; cat decisions.md 2>/dev/null; git log --oneline -3; git status --short
Exit: 0
Output:
    It adds one condition to the whole-path rule, never marking right after a mark, rather than a
    second rule beside it; nothing underneath would do it instead, since the marks are text the record
    keeps.

    ## Approach

    In `_marked()`, add negative lookbehinds for each mark's closing text, so a path that directly
    follows `<path-to-clone>`, `<home>` or `<tmp>` is part of a marked path and never marked again; a
    `>` that isn't a mark's (a redirect, `echo x >/tmp/f`) still lets the path after it be marked.
    Tests in `tests/test_evidence_record.py` (or beside `_marked()`'s own tests) mark with the temp
    folder patched to `/tmp` and to a `/private/tmp` with a `/tmp` link, so they fail on any machine
    without the fix, and 544's test is made independent of the machine's temp folder by the same
    patch.
    cat: spec.md: No such file or directory
    cat: plan.md: No such file or directory
    8fddd359 File 2026-12-24-8
    a08be7bb Close 544-failed-scratch-move-stays-home
    be073e6e A failed call into a scratch directory leaves the session at home
    ?? ./

### Call 2

Command:
    cd ../../.. && pwd; grep -n "_marked\b\|<tmp>\|path-to-clone>\|_marked(" -r scripts plugins/factory/scripts tests docs plugins/factory/*.md | cut -c1-220; n=$(grep -n "def _marked" scripts/run_records.py | cut -d: -f1); sed -n "$((n-45)),$((n+45))p" scripts/run_records.py; grep -n "_scratch" plugins/factory/scripts/evidence.py; n=$(grep -n "def test_a_failed_call_s_move_into_a_scratch" tests/test_evidence_record.py | cut -d: -f1); sed -n "$((n-60)),$((n+60))p" tests/test_evidence_record.py; ls .sdlc/work/548-tmp-marked-once/runs
Exit: 0
Output:
    scripts/run_records.py:2917:CLONE_MARK = "<path-to-clone>"
    scripts/run_records.py:2919:TMP_MARK = "<tmp>"
    scripts/run_records.py:3059:    reads `<path-to-clone>/…`, never `<home>/…`, and a home under the temp directory `<home>/…`.
    scripts/run_records.py:3068:    text = _through_links(_marked(text, main, CLONE_MARK), main)
    scripts/run_records.py:3069:    text = _marked(text, root, CLONE_MARK)
    scripts/run_records.py:3071:        text = _marked(text, path, mark)
    scripts/run_records.py:3083:def _marked(text: str, path: Path, mark: str) -> str:
    plugins/factory/scripts/evidence.py:42:written (498), so a path cited raw or as `<path-to-clone>` names the same run, and so does the
    plugins/factory/scripts/evidence.py:44:only (`_cloned()`): a bare `<path-to-clone>` in a citation may stand for the main checkout or this
    plugins/factory/scripts/evidence.py:51:`<path-to-clone>`), is judged as the rest of its chain (`_home_cd()`) against the calls that ran
    plugins/factory/scripts/evidence.py:53:a recorded bare `<path-to-clone>` is the main checkout alone, so a worktree's session that ran
    plugins/factory/scripts/evidence.py:72:`<tmp>/…` as the record writes it (`_scratch()`), leaves the session at home as one inside the
    plugins/factory/scripts/evidence.py:74:`cd <tmp>/…/host && … vet --strict` that exited 1 with no reset line, then a bare pytest naming the
    plugins/factory/scripts/evidence.py:76:so. That record shows `<tmp>` alone, so a failed move into any other folder outside the checkout,
    plugins/factory/scripts/evidence.py:661:BARE_CLONE = "<path-to-clone>"
    plugins/factory/scripts/evidence.py:665:BARE_TMP = "<tmp>"
    plugins/factory/scripts/evidence.py:670:    `<path-to-clone>` (`BARE_CLONE_RE`), the same with each written as change `name`'s own
    plugins/factory/scripts/evidence.py:671:    worktree, `<path-to-clone>/.claude/worktrees/<name>`. One way only: a citation that spells
    ...
    </persisted-output>

### Call 3

Command:
    sed -n 2910,2925p scripts/run_records.py; sed -n 3045,3125p scripts/run_records.py; grep -n "_scratch\|BARE_TMP" plugins/factory/scripts/evidence.py
Exit: 0
Output:
                if ".." in parts[i:]:
                    continue
                try:
                    rel = Path(*parts[:i]).resolve().relative_to(home)
                except (OSError, RuntimeError, ValueError):
                    continue
                slash = "/" if m[0].endswith("/") else ""
                return CLONE_MARK + "".join(f"/{part}" for part in (*rel.parts, *parts[i:])) + slash
            return m[0]

        return PATH_TOKEN_RE.sub(mark, text)


    def _terms(home: Path) -> list[str]:
    72:`<tmp>/…` as the record writes it (`_scratch()`), leaves the session at home as one inside the
    665:BARE_TMP = "<tmp>"
    746:def _scratch(arg: str) -> bool:
    755:    if len(words) != 1 or not words[0].startswith(f"{BARE_TMP}/"):
    775:    never carrying) or into a scratch directory under `<tmp>` (`_scratch()`, 544: 540's record
    798:            and all(h or _inside(a, own) or _scratch(a) for h, a in zip(moves, args, strict=True))

### Call 4

Command:
    n=$(grep -n "def test_a_failed_call_s_move_into_a_scratch" tests/test_evidence_record.py | cut -d: -f1); sed -n "$((n-50)),$((n+60))p" tests/test_evidence_record.py; sed -n 1,60p tests/test_evidence_record.py; grep -n "redacted\|gettempdir\|/tmpfoo\|/var/tmp" -r tests | cut -c1-200 | head -50; ls .sdlc/work/548-tmp-marked-once/runs
Exit: 0
Output:
    tests/test_evidence_record.py:2333:    assert factory.evidence._redacted(HOSTED) == HOSTED
    tests/test_host_cases.py:447:    temp = Path(sdlc.tempfile.gettempdir()).resolve()
    tests/test_factory_agent.py:2514:    full name, and a token and the base branch's `[evidence] redact` match as `<redacted>`."""
    tests/test_factory_agent.py:2533:    assert row["cited"] == "ls <path-to-clone>/src --key=<redacted> --tag=<redacted>", row
    tests/test_factory_agent.py:2535:    assert row["named"] == [f"ls {work} --tag=<redacted>"], row
    tests/test_factory_agent.py:2541:    assert json.loads(line)["cited"] == f"cat <path-to-clone>/.sdlc/work/{NAME}/a <redacted>"
    tests/test_round_gate.py:190:temp=$("$STUB_PYTHON" -c 'import tempfile; print(tempfile.gettempdir())')
    tests/test_autopilot.py:4037:# ---------------------------------------------------------------- 440: autopilot's replies redacted
    tests/test_autopilot.py:4045:def test_autopilots_replies_are_filed_redacted(tmp_path, capsys, monkeypatch, task, redact) -> None:
    tests/test_autopilot.py:4047:    the intent-writer's `intents/<seed>.md` hold no match of it, each written `<redacted>` as a
    tests/test_autopilot.py:4067:        assert filed == "Planned: <redacted> first, then <redacted>.\n"
    tests/test_factory_gate.py:450:    """A temp directory as short as Linux's `/tmp` is a substring of `/var/tmp` and `/tmpfoo`:
    tests/test_factory_seed.py:485:def test_a_seed_spec_draft_is_filed_redacted(tmp_path, capsys, monkeypatch, redact) -> None:
    tests/test_factory_seed.py:488:    of it, each written `<redacted>`; with none set, it is filed as `_placeholders()` leaves it."""
    tests/test_factory_seed.py:502:        assert "One table, as <redacted> keeps it." in draft
    tests/test_modules.py:314:    "_redacted", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
    tests/test_modules.py:952:    rules = ("## Evidence", "$ <command>", "<redacted>", "pipefail", "`! `", "runs/unrecorded",
    builder.sessions
    machine-use.jsonl
    session-start.jsonl

### Call 5

Command:
    sed -n 385,520p tests/test_factory_gate.py; grep -n "^DEFUSE\|TERM_MARK =\|KNOWN_MARKS\|def _placeholders\|_placeholders =" -A8 scripts/run_records.py plugins/factory/scripts/factory.py; grep -n "whole path\|as a whole" -r docs plugins/factory/README.md .sdlc/*.md plugins/factory/scripts scripts | head -20; grep -rn "\[\\\\w.-\]\|_marked\b" --include=*.py scripts plugins tests | grep -v "run_records.py" | head; sed -n 746,768p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        `$`, backtick or backslash. The main checkout and the session's own are marked first, so
        neither, nor a worktree under the main one, is ever written so."""
        try:
            words = shlex.split(arg)
        except ValueError:
            return False
        if len(words) != 1 or not words[0].startswith(f"{BARE_TMP}/"):
            return False
        return ".." not in words[0].split("/") and not any(c in arg for c in "$`\\")


    def _home_calls(calls: list[dict], own: str) -> list[dict]:
        """The calls of `calls` (refused ones already left out) that ran from the session's own
        checkout `own`, as the record writes it (305, 322 R6): those that started there
        (`_home_walk()`) and every `cd`, `pushd` or `popd` of which (`CD_MOVES_RE`) names `own`, one
        into the main checkout a move when the session ran in a worktree."""
        return _home_walk(calls, own)[1]


    def _home_walk(calls: list[dict], own: str) -> tuple[list[dict], list[dict]]:

### Call 6

Command:
    TMPDIR=/tmp uv run --quiet --group dev pytest -q tests/test_evidence_record.py tests/test_factory_gate.py -n 4 2>&1 | tail -15; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
            step = "perl -ni -e 'print unless /^```/' spec.md && uv run sdlc.py vet --strict"
            home = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
            for into in ("<tmp>/tmp.a1/host", '"<tmp>/tmp.a1/a host/"'):
                moving = _call(f"cd {into} && {step}", 1, "001: spec.md is unfilled")
    >           assert _tree_runs(tmp_path, home, [moving, _call(PYTEST, 0, "4 passed")]) == [], into
    E           AssertionError: <tmp>/tmp.a1/host
    E           assert ['build/round...et --strict`'] == []
    E
    E             Left contains one more item: "build/round-1.md: `cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && uv run pytest -q t.py`: the session never ran it; it ran `cd <tmp><tmp>.a1/host && perl -ni -e 'print unless /^```/' sp
    E             Use -v to get more diff

    tests/test_evidence_record.py:2183: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
    1 failed, 244 passed in 19.80s
    ?? .sdlc/work/548-tmp-marked-once/
    1

### Call 7

Command:
    python3 - <<'E'
    p='tests/test_factory_gate.py'
    s=open(p,encoding='utf-8').read()
    a='''def test_every_reply_is_filed_without_this_machine_s_paths(
    '''
    assert s.count(a)==1
    s=s.replace(a,'''def _temp_at_tmp(tmp_path: Path, monkeypatch, resolved: str) -> Path:
        """A change's checkout on a machine whose temp folder is `/tmp`, which resolves to `resolved`,
        whatever this machine's own is."""
        real = Path.resolve

        def resolve(self: Path, strict: bool = False) -> Path:
            return Path(resolved) if self == Path("/tmp") else real(self, strict)

        monkeypatch.setattr(Path, "resolve", resolve)
        monkeypatch.setattr(tempfile, "tempdir", "/tmp")
        monkeypatch.setenv("HOME", str(tmp_path / "home"))
        return _change(tmp_path)


    def test_a_path_right_after_a_mark_is_not_marked_again(tmp_path, monkeypatch) -> None:
        """548: with the temp folder at `/tmp`, as on Linux, `mktemp -d`'s `/tmp/tmp.a1` is marked
        once however often its text is, and a path after any other mark is part of that mark's."""
        root = _temp_at_tmp(tmp_path, monkeypatch, "/tmp")
        once = factory._placeholders("cd /tmp/tmp.a1/host\\n", root)
        assert once == "cd <tmp>/tmp.a1/host\\n"
        assert factory._placeholders(once, root) == once
        for kept in ("<path-to-clone>/tmp/x", "<home>/tmp/x", "<tmp>/pytest-of-<user>/tmp.a1"):
            assert factory._placeholders(kept, root) == kept


    def test_a_temp_folder_with_two_spellings_is_marked_once(tmp_path, monkeypatch) -> None:
        """548: on a Mac with `TMPDIR=/tmp`, `/tmp` is a link to `/private/tmp`: a path marked by the
        longer spelling isn't marked again by the shorter."""
        root = _temp_at_tmp(tmp_path, monkeypatch, "/private/tmp")
        text = "/private/tmp/tmp.a1 and /tmp/tmp.a1\\n"
        assert factory._placeholders(text, root) == "<tmp>/tmp.a1 and <tmp>/tmp.a1\\n"


    def test_a_redirect_s_path_is_still_marked(tmp_path, monkeypatch) -> None:
        """548: only a mark's own `>` keeps the path after it: a redirect's doesn't, nor does a line's
        start, a space, a quote or an `=`."""
        root = _temp_at_tmp(tmp_path, monkeypatch, "/tmp")
        text = "/tmp/a >/tmp/b 2>>/tmp/c '/tmp/d' \\"/tmp/e\\" F=/tmp/f /var/tmp/g /tmpfoo\\n"
        assert factory._placeholders(text, root) == (
            "<tmp>/a ><tmp>/b 2>><tmp>/c '<tmp>/d' \\"<tmp>/e\\" F=<tmp>/f /var/tmp/g /tmpfoo\\n"
        )


    '''+a)
    open(p,'w',encoding='utf-8').write(s)
    p='tests/test_evidence_record.py'
    s=open(p,encoding='utf-8').read()
    a='''def test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing(tmp_path) -> None:
    '''
    assert s.count(a)==1
    s=s.replace(a,'''@pytest.mark.parametrize("temp", [None, "/tmp"], ids=["own-temp", "linux-temp"])
    def test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing(
        tmp_path, monkeypatch, temp
    ) -> None:
    ''')
    b='''    home, is judged by that run's own exit. The step itself still didn't run at home."""
    '''
    assert s.count(b)==1
    s=s.replace(b,'''    home, is judged by that run's own exit. The step itself still didn't run at home. The same
        whether the temp folder is this machine's own or Linux's `/tmp` (548)."""
        if temp:
            monkeypatch.setattr(tempfile, "tempdir", temp)
    ''')
    s=s.replace("import json\nimport re\nfrom pathlib","import json\nimport re\nimport tempfile\nfrom pathlib",1)
    open(p,'w',encoding='utf-8').write(s)
    E
    uv run --quiet --group dev pytest -q tests/test_evidence_record.py tests/test_factory_gate.py -k "scratch or right_after_a_mark or two_spellings or redirect_s or whole_path" 2>&1 | grep -E "^E  |^FAILED|passed"
Exit: 0
Output:
    E           assert ['build/round...et --strict`'] == []
    E
    E             Left contains one more item: "build/round-1.md: `cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && uv run pytest -q t.py`: the session never ran it; it ran `cd <tmp><tmp>.a1/host && perl -ni -e 'print unless /^```/' sp
    E             Use -v to get more diff
    E       AssertionError: assert 'cd <tmp><tmp>.a1/host\n' == 'cd <tmp>/tmp.a1/host\n'
    E
    E         - cd <tmp>/tmp.a1/host
    E         ?         ^
    E         + cd <tmp><tmp>.a1/host
    E         ?         ^   +
    E       AssertionError: assert '<tmp><tmp>.a...tmp>/tmp.a1\n' == '<tmp>/tmp.a1...tmp>/tmp.a1\n'
    E
    E         - <tmp>/tmp.a1 and <tmp>/tmp.a1
    E         ?      ^
    E         + <tmp><tmp>.a1 and <tmp>/tmp.a1
    E         ?      ^   +
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing[linux-temp]
    FAILED tests/test_factory_gate.py::test_a_path_right_after_a_mark_is_not_marked_again
    FAILED tests/test_factory_gate.py::test_a_temp_folder_with_two_spellings_is_marked_once
    3 failed, 4 passed, 242 deselected in 2.75s

### Call 8

Command:
    python3 - <<'E'
    p='scripts/run_records.py'
    s=open(p,encoding='utf-8').read()
    old='''    a whole path: never inside a longer one."""
        forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
        for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
            text = re.sub(rf"(?<![\\w.-]){re.escape(form)}(?![\\w-])", mark, text)
    '''
    new='''    a whole path: never inside a longer one, nor right after a mark, whose path it is part of
        (548), so a text marked twice reads as it did once. Any other `>`, a redirect's, is no mark."""
        forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
        marks = "".join(f"(?<!{re.escape(m)})" for m in (CLONE_MARK, HOME_MARK, TMP_MARK, USER_MARK))
        for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
            text = re.sub(rf"(?<![\\w.-]){marks}{re.escape(form)}(?![\\w-])", mark, text)
    '''
    assert s.count(old)==1
    open(p,'w',encoding='utf-8').write(s.replace(old,new))
    E
    git diff scripts
Exit: 0
Output:
    diff --git a/scripts/run_records.py b/scripts/run_records.py
    index e5c47a8f..2b81d8ce 100644
    --- a/scripts/run_records.py
    +++ b/scripts/run_records.py
    @@ -3082,10 +3082,12 @@ def placeholders(text: str, root: Path, main: Path) -> str:

     def _marked(text: str, path: Path, mark: str) -> str:
         """`text` with `path` written as `mark`, as given and resolved, in its POSIX form too, only as
    -    a whole path: never inside a longer one."""
    +    a whole path: never inside a longer one, nor right after a mark, whose path it is part of
    +    (548), so a text marked twice reads as it did once. Any other `>`, a redirect's, is no mark."""
         forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
    +    marks = "".join(f"(?<!{re.escape(m)})" for m in (CLONE_MARK, HOME_MARK, TMP_MARK, USER_MARK))
         for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
    -        text = re.sub(rf"(?<![\w.-]){re.escape(form)}(?![\w-])", mark, text)
    +        text = re.sub(rf"(?<![\w.-]){marks}{re.escape(form)}(?![\w-])", mark, text)
         return text

### Call 9

Command:
    uv run --quiet --group dev pytest -q tests/test_evidence_record.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 40%]
    ........................................................................ [ 54%]
    ........................................................................ [ 67%]
    ........................................................................ [ 81%]
    ........................................................................ [ 95%]
    ..........................                                               [100%]
    530 passed in 116.50s (0:01:56)

### Call 10

Command:
    uv run --quiet --group dev pytest -q tests/test_factory_gate.py -k "right_after_a_mark or two_spellings or redirect_s" 2>&1 | grep -E "^E  |^FAILED|passed"
Exit: 0
Output:
    E       assert '<tmp>/a >/tm...p/g /tmpfoo\n' == '<tmp>/a ><tm...p/g /tmpfoo\n'
    E
    E         - <tmp>/a ><tmp>/b 2>><tmp>/c '<tmp>/d' "<tmp>/e" F=<tmp>/f /var/tmp/g /tmpfoo
    E         ?          ^   -      ^   -
    E         + <tmp>/a >/tmp/b 2>>/tmp/c '<tmp>/d' "<tmp>/e" F=<tmp>/f /var/tmp/g /tmpfoo
    E         ?          ^         ^
    FAILED tests/test_factory_gate.py::test_a_redirect_s_path_is_still_marked - a...
    1 failed, 2 passed, 120 deselected in 0.32s

### Call 11

Command:
    uv run --quiet --group dev pytest -q tests/test_factory_gate.py -k "right_after_a_mark or two_spellings or redirect_s" 2>&1 | grep -E "^E  |^FAILED|passed"
Exit: 0
Output:
    E           AssertionError: assert '<tmp>/pytest...user><tmp>.a1' == '<tmp>/pytest...<user>/tmp.a1'
    E
    E             - <tmp>/pytest-of-<user>/tmp.a1
    E             ?                       ^
    E             + <tmp>/pytest-of-<user><tmp>.a1
    E             ?                       ^   +
    FAILED tests/test_factory_gate.py::test_a_path_right_after_a_mark_is_not_marked_again
    1 failed, 2 passed, 120 deselected in 0.34s

### Call 12

Command:
    TMPDIR=/tmp uv run --quiet --group dev pytest -q tests/test_evidence_record.py tests/test_factory_gate.py
Exit: 0
Output:
    ........................................................................ [ 28%]
    ........................................................................ [ 57%]
    ........................................................................ [ 86%]
    .................................                                        [100%]
    249 passed in 57.00s

### Call 13

Command:
    uv run --quiet --group dev pytest -q tests/test_evidence_record.py tests/test_factory_gate.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 28%]
    ........................................................................ [ 56%]
    ........................................................................ [ 84%]
    .........................................                                [100%]
    257 passed in 59.80s

### Call 14

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    458 files already formatted

### Call 15

Command:
    git diff --stat; git status --short
Exit: 0
Output:
     scripts/run_records.py        |  6 ++++--
     tests/test_evidence_record.py | 11 +++++++++--
     tests/test_factory_gate.py    | 43 +++++++++++++++++++++++++++++++++++++++++++
     3 files changed, 56 insertions(+), 4 deletions(-)
     M scripts/run_records.py
     M tests/test_evidence_record.py
     M tests/test_factory_gate.py
    ?? .sdlc/work/548-tmp-marked-once/

