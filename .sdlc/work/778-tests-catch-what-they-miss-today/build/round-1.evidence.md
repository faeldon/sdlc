# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6339d65e-3623-4190-be04-12669a2dea48
Task: build

### Call 1

Command:
    ls .sdlc/work/778-tests-catch-what-they-miss-today/ && cat .sdlc/work/778-tests-catch-what-they-miss-today/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    its list, both ways. A small made-up source holding an unlisted write proves that the scan finds one. Then correct
    AGENTS.md's two paragraphs.

    **The stranger's comment.** Beside `test_another_clone_finishes_a_renamed_entry_once`, the same finish with the filed
    comment's association set to `NONE`. The fresh id skips the one the comment names, since an id seen on GitHub is
    never given again. No existing assertion changes.

    **The retrospective's fill.** In `tests/test_bugs.py`, a fixture whose reworked change closed with a plugin version, its
    fix within 28 days, and a retrospective dated more than 28 days after that version's newest change, asserting the
    version's row counts the link.

    **`_git`.** `factory_helpers._git` names the encoding; the two helpers import it, so no test file changes its import.

    **The agent's session.** `made` clears the variable itself with `pytest.MonkeyPatch.context()`, as
    `tests/test_deploy_lifecycle.py` does. The put-back test undoes only the two stand-ins it set, in a context of its
    own. Check both with the variable set.
    ?? .sdlc/work/
    8fd1869c Close 769-trial-code-review-beside-ours
    464cc44e Trial /code-review beside our code reviewer on Opus, and measure which to keep
    d206ad22 Close 761-a-landing-knows-what-was-reviewed-and-what-moved

### Call 2

Command:
    grep -n "write before its WAIT\|write with no WAIT\|def _tree\|def _lines\|def _said_of" tests/test_modules.py | head -50
Exit: 0
Stages: 0 0
Output:
    607:def _tree(path: Path) -> ast.Module:
    619:def _lines(path: Path) -> list[str]:
    3286:def _said_of(path: Path, name: str) -> str:
    3305:BEFORE_WAIT = "a write before its WAIT, by a named exception"
    3306:NO_WAIT = "a write with no WAIT, state like the main lock"

### Call 3

Command:
    sed -n 600,630p tests/test_modules.py && sed -n 3270,3420p tests/test_modules.py
Exit: 0
Output:
        """291 R11: `HELD` is `runs/held.md`, and `held()` reads none with no record; 303 R9: what an
        unspent hold approves."""
        records = _load("run_records_held", RECORDS_PY)
        assert records.HELD.as_posix() == "runs/held.md"
        assert records.held(tmp_path) is None and records.held_approves(tmp_path) is None
        (tmp_path / "runs").mkdir()
        (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\n")
        want = {2: None, 6: "build", 7: "spec"}.get(HELD_TEXTS.index(text))
        assert records.held_approves(tmp_path) == want, text


    @pytest.mark.portable
    @pytest.mark.parametrize("text", HELD_TEXTS)
    def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
        """455 R8: core's `held_since()` reads `runs/held.md`'s `SINCE:` as `holding.held_record()`
        does, and gives None wherever that gives no record."""
        records = _load("run_records_held_since", RECORDS_PY)
        factory = _load("factory_held_since", FACTORY_PY)
        assert records.held_since(tmp_path) is None
        (tmp_path / "runs").mkdir()

### Call 4

Command:
    git grep -n "named exception\|state like the main lock" -- scripts plugins/factory/scripts | head -40; git grep -n "write before its WAIT\|write with no WAIT\|git grep" AGENTS.md
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2728:    Spending it, before the build question, is a write before its WAIT, by a named exception: it
    plugins/factory/scripts/factory.py:13773:    WAIT, by a named exception: it moves only the change's own branch, with the undo."""
    plugins/factory/scripts/factory.py:15151:    The seed path's folder is a write before its WAIT, by a named exception: the folder, which
    plugins/factory/scripts/factory.py:16651:    `begin`'s worktree, branch and `state.json` are a write before its WAIT, by a named exception
    plugins/factory/scripts/landing.py:1028:# --asking` (`write_shown()`), never committed: a write with no WAIT, state like the main lock. A
    scripts/ci_reading.py:40:# The base branch's CI reading: a write with no WAIT, state like the main lock, in the git common
    scripts/closing.py:2563:    For `new`, `base`, `resolve` and `pull-base`, a write before its WAIT, by a named exception
    scripts/pull_review.py:65:# The review's workspace in the git common dir: a write before its WAIT, by a named exception,
    scripts/register_github.py:106:# The issues register's reading (558): a write with no WAIT, state like the main lock, in the git
    scripts/retro.py:3623:# alone, in the git common dir, never in a tree: a write with no WAIT, state like the main lock.
    scripts/sdlc.py:4750:# a write with no WAIT, state like the main lock, one file per change, so two ships never race.
    scripts/sdlc.py:8590:    Ship's, a write before its WAIT, by a named exception (004's spec): it moves
    scripts/sdlc.py:8919:    Ship's, a write before its WAIT, by a named exception, as `base` is (`cmd_base()`): it moves
    scripts/sdlc.py:9234:# Both the rounds and the blobs are a write with no WAIT, state like the main lock.
    scripts/updates.py:8:`sdlc-update.json` in the git common dir (`UPDATE_CACHE`), state like the main lock, never in a
    scripts/updates.py:45:# The update check's answer: a write with no WAIT, state like the main lock, in the git common
    scripts/upstream.py:15:dir, state like the main lock, so neither dirties a checkout. The body's first line opens with
    AGENTS.md:132:comment says why it decides nothing the yes hasn't seen, in the words `a write before its WAIT, by
    AGENTS.md:133:a named exception`: `git grep` for them prints the list, and `tests/test_modules.py` holds that
    AGENTS.md:257:checkout. Each says so beside its constant, in the words `a write with no WAIT, state like the

### Call 5

Command:
    grep -n "^SDLC_PY\|^FACTORY_PY\|^CLOSING_PY\|^UPSTREAM_PY\|^PULL_REVIEW_PY\|^AUTOPILOT_PY\|^UPDATES_PY\|^CI_READING_PY\|^PR_READING_PY\|^REGISTER_GITHUB_PY\|^LANDING_PY\|^ROOT\b\|^ROOT =" tests/test_modules.py tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_modules.py:39:LANDING_PY = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
    tests/test_modules.py:41:AUTOPILOT_PY = ROOT / "plugins" / "factory" / "scripts" / "autopilot.py"
    tests/factory_helpers.py:18:ROOT = Path(__file__).resolve().parents[1]
    tests/factory_helpers.py:407:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/lifecycles.py:26:ROOT = Path(__file__).resolve().parents[1]
    tests/suite_tally.py:57:ROOT = os.path.dirname(HERE)
    tests/test_acceptance.py:23:ROOT = Path(__file__).resolve().parents[1]
    tests/test_archive.py:34:ROOT = Path(__file__).resolve().parents[1]
    tests/test_autopilot.py:46:ROOT = Path(__file__).resolve().parents[1]
    tests/test_base_ci.py:20:ROOT = Path(__file__).resolve().parents[1]
    tests/test_board_browser.py:26:ROOT = Path(__file__).resolve().parent.parent
    tests/test_board.py:30:ROOT = Path(__file__).resolve().parent.parent
    tests/test_bugs.py:21:ROOT = Path(__file__).resolve().parents[1]
    tests/test_ci.py:16:ROOT = Path(__file__).resolve().parent.parent
    tests/test_cleanup.py:15:ROOT = Path(__file__).resolve().parents[1]
    tests/test_comment_health.py:18:ROOT = Path(__file__).resolve().parents[1]
    tests/test_config_resolution.py:17:ROOT = Path(__file__).resolve().parents[1]
    tests/test_decision_alternatives.py:13:ROOT = Path(__file__).resolve().parents[1]
    tests/test_defaults.py:24:ROOT = Path(__file__).resolve().parents[1]
    tests/test_deploy.py:24:ROOT = Path(__file__).resolve().parents[1]

### Call 6

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''def test_each_write_with_no_wait_says_so() -> None:'''
    new='''# 778: the scripts the reverse scan reads, the skills' own exceptions left to test_skills.py.
    SCANNED_SCRIPTS = (ROOT / "scripts", ROOT / "scripts" / "trackers", ROOT / "plugins" / "factory" / "scripts")


    def _sayings(path: Path):
        """Each top-level function and constant in the file at `path`, with what `_said_of()` reads
        of it, its spaces squeezed."""
        for node in _tree(path).body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                yield node.name, _said_of(path, node.name)
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        yield target.id, _said_of(path, target.id)


    def _carrying(phrase: str, files) -> set[tuple[Path, str]]:
        """Each `(path, name)` among `files` whose docstring or comment carries `phrase`, however
        it wraps."""
        return {(path, name) for path in files for name, said in _sayings(path) if phrase in said}


    def _scripts() -> list[Path]:
        return sorted(p for folder in SCANNED_SCRIPTS for p in folder.glob("*.py"))


    def _unlisted(phrase: str, listed, files) -> list[str]:
        return sorted(f"{p.name}: {n}" for p, n in _carrying(phrase, files) - set(listed))


    @pytest.mark.parametrize(
        ("phrase", "listed"),
        [(BEFORE_WAIT, WRITES_BEFORE_A_WAIT), (NO_WAIT, WRITES_WITH_NO_WAIT)],
        ids=["before-a-wait", "no-wait"],
    )
    def test_every_write_saying_so_is_listed(phrase, listed) -> None:
        """778: the reverse of the two tests above. Every top-level function's docstring and
        constant's comment in the plugin's scripts that carries the words, wrapped or not, is on its
        list, so a new write can't say so and go unlisted. A write that carries no words at all
        still passes: nothing in the source tells it apart, which is why the lists stay."""
        unlisted = _unlisted(phrase, listed, _scripts())
        assert not unlisted, f"{phrase!r} is said of {unlisted}, not on its list in test_modules.py"


    def test_the_reverse_scan_finds_an_unlisted_write(tmp_path) -> None:
        """778: the scan finds a made-up write that says so over two lines and is on no list, and
        passes over a listed one and one whose words name no write."""
        source = tmp_path / "made_up.py"
        source.write_text(
            "# The made-up cache: a write with no WAIT, state like the\\n"
            "# main lock.\\n"
            "MADE_UP_CACHE = 'x'\\n\\n\\n"
            "def listed():\\n"
            '    """A write before its WAIT,\\n    by a named exception? No: a write before its WAIT, by a named\\n'
            '    exception."""\\n\\n\\n'
            "def quiet():\\n"
            '    """Writes nothing."""\\n',
            encoding="utf-8",
            newline="\\n",
        )
        assert _unlisted(NO_WAIT, (), [source]) == ["made_up.py: MADE_UP_CACHE"]
        assert _unlisted(BEFORE_WAIT, ((source, "listed"),), [source]) == []
        assert _unlisted(BEFORE_WAIT, (), [source]) == ["made_up.py: listed"]


    def test_each_write_with_no_wait_says_so() -> None:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "reverse_scan or saying_so_is_listed" 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 13ms
    ...                                                                      [100%]
    3 passed, 241 deselected in 1.26s

### Call 7

Command:
    grep -n '    (FACTORY_PY, "cmd_spike"),\|    (LANDING_PY, "LAND_SHOWN"),' tests/test_modules.py
Exit: 0
Output:
    3318:    (FACTORY_PY, "cmd_spike"),
    3328:    (LANDING_PY, "LAND_SHOWN"),

### Call 8

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "saying_so_is_listed" 2>&1 | grep -E "AssertionError|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: 'a write before its WAIT, by a named exception' is said of ['factory.py: cmd_spike'], not on its list in test_modules.py
    tests/test_modules.py:3384: AssertionError
    E       AssertionError: 'a write with no WAIT, state like the main lock' is said of ['landing.py: LAND_SHOWN'], not on its list in test_modules.py
    tests/test_modules.py:3384: AssertionError
    2 failed, 242 deselected in 2.68s

### Call 9

Command:
    sed -n 3305,3330p tests/test_modules.py
Exit: 0
Output:
        (CLOSING_PY, "pull_base"),
        (SDLC_PY, "findings_entries"),
        (UPSTREAM_PY, "UPSTREAM_INPUT"),
        (PULL_REVIEW_PY, "REVIEW_DIR"),
        (FACTORY_PY, "cmd_seed"),
        (FACTORY_PY, "cmd_start"),
        (AUTOPILOT_PY, "RANKING_FILE"),
    )
    WRITES_WITH_NO_WAIT = (
        (UPDATES_PY, "UPDATE_CACHE"),
        (CI_READING_PY, "CI_CACHE"),
        (PR_READING_PY, "PR_CACHE"),
        (SDLC_PY, "SHIP_MARKER"),
        (SDLC_PY, "SHIP_ROUNDS"),
        (REGISTER_GITHUB_PY, "REGISTER_CACHE"),
        (ROOT / "scripts" / "retro.py", "TESTS_READING"),
    )


    def test_each_write_before_a_wait_says_so() -> None:

### Call 10

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "reverse_scan or saying_so_is_listed" 2>&1 | grep -E "AssertionError|^E  .*assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: the scan misses listed ['autopilot.py: RANKING_FILE', 'pull_review.py: REVIEW_DIR', 'upstream.py: UPSTREAM_INPUT']
    E       assert not ['autopilot.py: RANKING_FILE', 'pull_review.py: REVIEW_DIR', 'upstream.py: UPSTREAM_INPUT']
    tests/test_modules.py:3387: AssertionError
    E       AssertionError: the scan misses listed ['ci_reading.py: CI_CACHE', 'landing.py: LAND_SHOWN', 'pr_reading.py: PR_CACHE', 'register_github.py: REGISTER_CACHE', 'retro.py: TESTS_READING', 'sdlc.py: SHIP_MARKER', 'sdlc.py: SHIP_ROUNDS',
    E       assert not ['ci_reading.py: CI_CACHE', 'landing.py: LAND_SHOWN', 'pr_reading.py: PR_CACHE', 'register_github.py: REGISTER_CACHE', 'retro.py: TESTS_READING', 'sdlc.py: SHIP_MARKER', ...]
    tests/test_modules.py:3387: AssertionError
    E       AssertionError: assert [] == ['made_up.py: MADE_UP_CACHE']
    tests/test_modules.py:3408: AssertionError
    3 failed, 241 deselected in 2.97s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "reverse_scan or saying_so_is_listed or write_before_a_wait or write_with_no_wait" 2>&1 | tail -2; grep -n "SCANNED_SCRIPTS = " tests/test_modules.py
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 239 deselected in 4.91s
    3346:SCANNED_SCRIPTS = (ROOT / "scripts", ROOT / "scripts" / "trackers", ROOT / "plugins" / "factory" / "scripts")

### Call 12

Command:
    sed -n 130,137p AGENTS.md; echo ---; sed -n 252,261p AGENTS.md; git grep -n "prints the list" -- . ':!.sdlc/work'
Exit: 0
Output:
    **Writes before a WAIT.** Each is a named exception to confirm-before-writing, whose docstring or
    comment says why it decides nothing the yes hasn't seen, in the words `a write before its WAIT, by
    a named exception`: `git grep` for them prints the list, and `tests/test_modules.py` holds that
    each says so. A new one says so too, and is added to that test's list. Never a stash (the stack is
    shared across worktrees), and never a merge of `main` into the branch, which close would put on
    `main`'s first-parent line, where `closed_changes()` walks.

    ---
    **Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, at a session's
    `startup`, which only advises, never updates, and reaches the network at most once a day
    (`scripts/updates.py`'s docstring). Beside the writes before a WAIT, a few are made with no WAIT
    at all: each is state in the git common dir like the main lock, not an artifact, and dirties no
    checkout. Each says so beside its constant, in the words `a write with no WAIT, state like the
    main lock`, which `tests/test_modules.py` holds for each. `update` writes and reaches the network,
    so it is not in `READ_ONLY`. REFERENCE.md, *After an update*.

    **Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
    AGENTS.md:133:a named exception`: `git grep` for them prints the list, and `tests/test_modules.py` holds that
    tests/test_modules.py:3334:    the words AGENTS.md gives to search for, so `git grep` prints the list."""

### Call 13

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old="""comment says why it decides nothing the yes hasn't seen, in the words `a write before its WAIT, by
    a named exception`: `git grep` for them prints the list, and `tests/test_modules.py` holds that
    each says so. A new one says so too, and is added to that test's list. Never a stash (the stack is"""
    new="""comment says why it decides nothing the yes hasn't seen, in the words `a write before its WAIT, by
    a named exception`, which may wrap over two lines, so a plain `git grep` misses some.
    `tests/test_modules.py` keeps their list and compares it both ways with the scripts' docstrings
    and comments. A new one says so too, and is added to that test's list. Never a stash (the stack is"""
    assert s.count(old)==1; s=s.replace(old,new)
    old="""main lock`, which `tests/test_modules.py` holds for each. `update` writes and reaches the network,"""
    new="""main lock`, and `tests/test_modules.py` keeps their list, compared both ways as the writes before
    a WAIT are. `update` writes and reaches the network,"""
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_modules.py'
    s=open(p).read()
    old="the words AGENTS.md gives to search for, so `git grep` prints the list.\"\"\""
    new="the words AGENTS.md gives to search for.\"\"\""
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 252,262p AGENTS.md
Exit: 0
Output:
    **Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, at a session's
    `startup`, which only advises, never updates, and reaches the network at most once a day
    (`scripts/updates.py`'s docstring). Beside the writes before a WAIT, a few are made with no WAIT
    at all: each is state in the git common dir like the main lock, not an artifact, and dirties no
    checkout. Each says so beside its constant, in the words `a write with no WAIT, state like the
    main lock`, and `tests/test_modules.py` keeps their list, compared both ways as the writes before
    a WAIT are. `update` writes and reaches the network,
    so it is not in `READ_ONLY`. REFERENCE.md, *After an update*.

### Call 14

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old="""a WAIT are. `update` writes and reaches the network,
    so it is not in `READ_ONLY`."""
    new="""a WAIT are. `update` writes and reaches the network, so it is not in `READ_ONLY`."""
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    git grep -n "test_modules\|AGENTS.md" tests/test_*.py | grep -i "agents.md" | grep -v test_modules.py | head; grep -n "AGENTS" tests/test_docs*.py 2>/dev/null | head
Exit: 0
Stages: 1 0
Output:
    tests/test_archive.py:761:        # CLAUDE.md only imports AGENTS.md, which nearly every change edits.
    tests/test_config_resolution.py:62:        "AGENTS.md",
    tests/test_config_resolution.py:90:    (tmp_path / "AGENTS.md").write_text("# agents\n", encoding="utf-8")
    tests/test_config_resolution.py:92:    assert cfg["docs"]["policy"] == "AGENTS.md"
    tests/test_config_resolution.py:96:    (tmp_path / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    tests/test_factory_docs.py:121:        '[docs]\ncontext = ["AGENTS.md"]\nreviewed = ["site/", "docs/*.md"]\n',
    tests/test_factory_docs.py:122:        ("AGENTS.md", "agents\n"),
    tests/test_factory_docs.py:128:    assert factory._docs_at(root, "main") == (["AGENTS.md"], ["site/", "docs/*.md"])
    tests/test_factory_docs.py:130:        "AGENTS.md",
    tests/test_factory_docs.py:162:    test-only diff alone. The doc is no `CLAUDE.md` or `AGENTS.md`, which (c) calls in for any
    (eval):10: no matches found: tests/test_docs*.py

### Call 15

Command:
    grep -n "def test_another_clone_finishes_a_renamed_entry_once" tests/test_register_github.py
Exit: 0
Output:
    1032:def test_another_clone_finishes_a_renamed_entry_once(tmp_path, gh, capsys, monkeypatch) -> None:

### Call 16

Command:
    sed -n 960,1100p tests/test_register_github.py
Exit: 0
Output:
    def test_an_id_a_close_gave_is_never_given_again(tmp_path, gh) -> None:
        """739 R7: `next-entry` counts each id a close recorded as given."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        assert sdlc.next_entry_ids(root, "2026-12-02") == ["2026-12-02-1"]
        sdlc.register_github.give(root, "004-thing", {"2026-12-02-1": "2026-12-02-5"})
        assert sdlc.next_entry_ids(root, "2026-12-02") == ["2026-12-02-6"]
        assert sdlc.next_entry_ids(root, "2026-12-03") == ["2026-12-03-1"]


    NIT_THEIRS = """## [{id}] [nit] Name the reopen button in the docs
    Theme: docs
    Paths: `docs/drafts.md`
    Cost: S
    Value: low
    Raised by: 003-other (docs)

    A teammate's, filed at the same moment.
    """

### Call 17

Command:
    grep -n -i "association\|MEMBER\b\|\"NONE\"" scripts/register_github.py scripts/trackers/github.py tests/test_register_github.py tests/fake*gh* tests/*gh*.py 2>/dev/null | head -40; grep -n "^GIVEN\|^TAKEN\|^THEIRS\|def _held_as\|def _marks" tests/test_register_github.py
Exit: 0
Output:
    scripts/register_github.py:1509:    """The text below the mark line of issue `issue`'s newest member comment whose first line is
    scripts/register_github.py:1514:        if first.strip() == mark and c.get("association") in TRUSTED:
    scripts/register_github.py:1524:    member comment under its mark is this one: `listed()` says so from the listing its caller
    scripts/register_github.py:1566:    """Each issue's newest verdict comment by a member (`verdict_comment()`), by number: its
    scripts/register_github.py:1577:    """Issue `issue`'s newest verdict comment by a member, as `verdicts()` gives it; None."""
    scripts/register_github.py:1582:        if lines[0].strip() != VERDICT_MARK or c.get("association") not in TRUSTED:
    scripts/register_github.py:1619:    member's marks alone, a marker on the first line, as `view()` reads them:
    scripts/register_github.py:1638:        if c.get("association") not in TRUSTED:
    scripts/register_github.py:1677:    """Every entry a member retired on GitHub, whenever (R5's rule, `history_of()`), as `id` and
    scripts/register_github.py:1694:    """Each of `ids`' entries, open or retired, as `parse_entries()` reads it from a member's
    scripts/trackers/github.py:224:        return "none"
    scripts/trackers/github.py:1066:        (from its URL), author, `association` and creation time."""
    scripts/trackers/github.py:1073:                "association": c.get("authorAssociation") or "NONE",
    scripts/trackers/github.py:1136:        `stateReason`, `createdAt`, `closedAt` and `comments`, each comment its `association` and
    scripts/trackers/github.py:1155:                {"association": c.get("authorAssociation") or "NONE", "body": c.get("body") or ""}
    scripts/trackers/github.py:1164:        `author`, `association`, `body`, `created` and `updated`; (comments, None), or (None,
    681:THEIRS = """## [2026-12-02-1] [idea] Pin a draft
    928:TAKEN, GIVEN = "2026-12-02-1", "2026-12-02-2"
    941:def _marks(state: dict, ident: str) -> list[str]:
    948:def _held_as(state: dict) -> list[str]:

### Call 18

Command:
    sed -n 665,720p scripts/register_github.py; sed -n 925,958p tests/test_register_github.py; grep -n "authorAssociation" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    def _held_as(state: dict) -> list[str]:
        """Each id an entry comment holds the change's nit under, by its title."""
        return [c["body"].splitlines()[0] for i in state["issues"] for c in i["comments"]
                if "Say where a reopened draft goes" in c["body"]]  # fmt: skip


    def test_a_local_close_files_a_taken_id_under_the_next(tmp_path, gh, capsys, monkeypatch) -> None:
        """739 R1: a teammate filed the id the change holds first, so the local close files it under
        the day's next free one, and what the change's other entry says of it follows."""
        said: list = []
        got, _ = _a_close(tmp_path, capsys, monkeypatch, "local", None, taken=True, said=said,
    tests/fake_gh.py:237:            out["authorAssociation"] = env.get("FAKE_GH_ASSOC", "OWNER")
    tests/fake_gh.py:416:                    "author_association": c.get("authorAssociation") or "NONE",
    tests/issue_history.py:57:        "body": body, "author": {"login": who}, "authorAssociation": assoc,
    tests/test_archive.py:3786:        "comments": [{"body": body, "author": {"login": "pat"}, "authorAssociation": "MEMBER",
    tests/test_archive.py:3861:    return {"body": body, "authorAssociation": assoc, "author": {"login": who},
    tests/test_groom.py:349:                   "author": {"login": "me"}, "authorAssociation": "OWNER",
    tests/test_register_github.py:92:        "body": body, "author": {"login": who}, "authorAssociation": assoc,
    tests/test_register_github.py:2383:            and c.get("authorAssociation") in sdlc.register_github.TRUSTED]  # fmt: skip

### Call 19

Command:
    grep -n "def _entry_of" -A25 scripts/register_github.py
Exit: 0
Output:
    274-    m = MARK_RE.match(first)
    275-    if not m:
    276-        return (
    277-            f"{where} holds an entry marker below its first line" if "sdlc:entry:" in body else None
    278-        )
    279-    kind, ident = m.group(1), m.group(2)
    280-    if kind != "entry":
    281-        return None
    282-    if comment.get("association") not in TRUSTED:
    283-        return f"{where} ({ident}) is by {comment.get('author') or 'someone'}, who isn't a member"
    284-    if len(body) > ENTRY_CAP:
    285-        return f"{where} ({ident}) is longer than {ENTRY_CAP} characters"
    286-    lines = rest.splitlines(keepends=True)
    287-    spans = sdlc._entry_spans(lines)
    288-    lead = [line for line in lines[: spans[0][1]] if line.strip()] if spans else lines
    289-    if not spans or spans[0][0] != ident or lead:
    290-        return f"{where}: its text doesn't start with entry {ident}'s heading"
    291-    _, start, end = spans[0]
    292-    text = "".join(lines[start:end]).rstrip("\n") + "\n"
    293-    if sum(bool(sdlc.FENCE_RE.match(line)) for line in text.splitlines()) % 2:

### Call 20

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "strangers_copy or finishes_a_renamed_entry_once" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    4 passed, 152 deselected in 21.69s

### Call 21

Command:
    uv run --group dev pytest -q "tests/test_register_github.py::test_another_clone_files_again_past_a_strangers_copy" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['<!-- sdlc:e...-12-02-2 -->'] == ['<!-- sdlc:e...-12-02-3 -->']
    E
    E         Right contains one more item: '<!-- sdlc:entry:2026-12-02-3 -->'
    E         Use -v to get more diff
    1 failed in 12.98s

### Call 22

Command:
    git diff --stat scripts/; uv run --group dev pytest -q "tests/test_register_github.py::test_another_clone_files_again_past_a_strangers_copy" 2>&1 | tail -1; grep -n "rework_splits" scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    1 passed in 13.62s
    2866:def rework_splits(
    2895:    `rework_splits()`'s, beside its counts) and escapes, and
    3211:def _rework_splits_text(rework: dict) -> str:
    4439:        ) + _rework_splits_text(process["rework"]),
    4824:    splits = rework_splits(changes, rework, every, today)

### Call 23

Command:
    sed -n 4790,4835p scripts/retro.py; sed -n 2866,2895p scripts/retro.py
Exit: 0
Output:
        counts = Counter(_approval(of.get(r["reworks"])) for r in rework)
        by_approval = {}
        for a in APPROVALS:
            closed = sum(_approval(c) == a for c in changes)
            by_approval[a] = {"links": counts[a], "changes": closed,
                              "per_change": _share(counts[a], closed)}  # fmt: skip
        links, _ = _declared_links(history, {n: c["close_date"] for n, c in of.items()}, {})
        hits = [(r["reworks"], of[r["change"]]["close_date"]) for r in links]
        by_version = _version_split(of, hits, today, "links", "per_change")
        return {"by_approval": by_approval, "by_version": by_version}


    def process_views(
        changes: list[dict], dropped: list[dict], rework: list[dict], questions: list[dict],
        bugs: dict, since: dict | None, today: date, previous: list[dict] | None = None,
        splits: dict | None = None,
    ) -> dict:  # fmt: skip
        """The retrospective's process views, the report's figures: cycle time, throughput, where the
        time went, how many changes ran at once and what that did to them, rework (with `splits`,
        `rework_splits()`'s, beside its counts) and escapes, and

### Call 24

Command:
    grep -n "def fixed_bugs" -A40 scripts/retro.py; grep -n "def _declared_links" -A30 scripts/retro.py | head -50; grep -n "def _version_split" -A30 scripts/retro.py
Exit: 0
Output:
    6782-    of: dict[str, str] = {}
    6783-    rows: dict[str, dict] = {}
    6784-    for name, rec in history.items():
    6785-        version = _plugin_version(rec)
    6786-        if version in ("mixed", "unrecorded") or not rec.get("close_date"):
    6787-            continue
    6788-        of[name] = version
    6789-        row = rows.setdefault(version, {"changes": 0, "hits": 0, "newest": rec["close_date"]})
    6790-        row["changes"] += 1
    6791-        row["newest"] = max(row["newest"], rec["close_date"])
    6792-    for name, day in hits:
    6793-        if name not in of:
    6794-            continue
    6795-        days = sdlc._days_between(history[name]["close_date"], day)
    6796-        if days is not None and days <= horizon:
    6797-            rows[of[name]]["hits"] += 1
    6798-    shown, not_yet = [], []
    6799-    for version in sorted(rows, key=_version_order):
    6800-        row = rows[version]
    6801-        age = sdlc._days_between(row["newest"], today.isoformat())

### Call 25

Command:
    grep -n "771\|fixed_bugs\|def test_\|by_version" tests/test_bugs.py | head -80
Exit: 0
Stages: 0 0
Output:
    1321:def test_check_is_quiet_on_an_untagged_seed_a_change_names(tmp_path: Path) -> None:
    1333:def test_a_dropped_change_gives_its_seed_back(tmp_path: Path, capsys) -> None:
    1393:def test_config_names_the_filed_notes_folder(tmp_path: Path, capsys) -> None:
    1406:def test_inbox_commit_names_where_the_notes_go(tmp_path: Path, capsys, where) -> None:
    1424:def test_a_split_s_after_line_names_a_sibling_filed_with_it(
    1447:def test_inbox_commit_refuses_notes_for_what_it_doesnt_file(tmp_path: Path, capsys, form) -> None:
    1462:def test_inbox_commit_gives_no_path_git_doesnt_ignore(tmp_path: Path, capsys) -> None:
    1477:def test_inbox_commit_without_notes_is_as_before(tmp_path: Path, capsys) -> None:
    1488:def test_a_retirement_removes_the_seeds_notes(tmp_path: Path, capsys, case: str) -> None:
    1526:def test_filed_notes_never_dirty_the_checkout(tmp_path: Path, capsys) -> None:
    1544:def test_notes_join_whole_texts_once() -> None:
    1580:def test_take_notes_moves_a_changes_filed_notes(
    1625:def test_take_notes_refuses_and_is_never_preapproved(tmp_path: Path, capsys) -> None:
    1661:def test_a_drop_puts_the_notes_back(tmp_path: Path, capsys, monkeypatch) -> None:
    1703:def test_a_drop_with_no_notes_says_none(tmp_path: Path, capsys) -> None:
    1739:def test_bugs_on_issues_come_from_the_issues(tmp_path: Path, gh) -> None:
    1754:def test_a_switched_window_sums_both_spans(tmp_path: Path, gh) -> None:
    1789:def test_an_escaped_bug_s_text_on_issues_names_its_finding(tmp_path: Path, gh) -> None:
    1820:def test_an_unreadable_github_is_said_never_zeroed(tmp_path: Path, gh, monkeypatch) -> None:
    1854:# ---------------------------------------------------------- a fixed bug's details on issues (771)

### Call 26

Command:
    sed -n 1160,1230p tests/test_bugs.py; sed -n 1854,2000p tests/test_bugs.py
Exit: 0
Output:
        cfg, day = sdlc.load_config(root)[0], date(2026, 11, 25)
        bugs = sdlc.retro.retro(root, cfg, day)["bugs"]
        assert bugs["fixed"] == {"unknown": 1}
        seen = bugs["unknown_details"]
        assert seen["count"] == 1 and "boom" in seen["why"], seen
        report = sdlc.retro.retro_report(root, cfg, day)
        assert "1 fixed bug has unknown details" in report, report
        assert seen["why"] in report


    def test_a_file_register_s_unknown_fix_asks_github_nothing(tmp_path: Path, gh) -> None:
        """771: with the register in a file, a fix recorded `unknown` is read as recorded, and the
        retrospective asks GitHub nothing for it."""
        import issue_history as h

        root = _fixed_unknown(tmp_path, h.ON_FILE)
        bugs = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 25))["bugs"]
        assert bugs["fixed"] == {"unknown": 1} and "unknown_details" not in bugs
        calls = json.loads((tmp_path / "gh.json").read_text(encoding="utf-8"))["calls"]
        assert not [c for c in calls if c[:2] == ["issue", "list"]], calls

### Call 27

Command:
    grep -n "splits" scripts/retro.py | head; grep -n "def _reviewed" -A15 tests/test_bugs.py; grep -n "def _close\b\|def _close(" -A12 tests/test_bugs.py
Exit: 0
Output:
    911-    if findings:
    912-        (folder / "findings.md").write_text(findings, encoding="utf-8")
    913-    (root / path).parent.mkdir(parents=True, exist_ok=True)
    914-    (root / path).write_text(f"{name}\n", encoding="utf-8")
    915-    _git(root, "add", "-A")
    916-    _git(root, "commit", "-q", "-m", f"Ship {name}", *(["-m", trailer] if trailer else []))
    917-    _git(root, "rm", "-rq", f".sdlc/work/{name}")
    88:def _close(root: Path, name: str, path: str) -> None:
    89-    """A change that edits `path`, landed on main and closed, as close leaves history."""
    90-    number, slug = name.split("-", 1)
    91-    folder = root / ".sdlc" / "work" / name
    92-    folder.mkdir(parents=True)
    93-    (folder / "intent.md").write_text(INTENT.format(id=number, slug=slug), encoding="utf-8")
    94-    (root / path).parent.mkdir(parents=True, exist_ok=True)
    95-    (root / path).write_text(f"{name}\n", encoding="utf-8")
    96-    _git(root, "add", "-A")
    97-    _git(root, "commit", "-q", "-m", f"Ship {name}")
    98-    _git(root, "rm", "-rq", f".sdlc/work/{name}")
    99-    _git(root, "commit", "-q", "-m", f"Close {name}")
    100-

### Call 28

Command:
    uv run --group dev pytest -q "tests/test_bugs.py::test_the_rework_by_version_reads_a_past_unknown_fix_filled" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 1.49s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "unknown_fix or can_t_fill or 771" 2>&1 | grep -E "^E |passed|failed|FAILED" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [{'version': '1.9.0', 'changes': 1, 'links': 0, 'per_change': 0.0}]
    E       assert [('1.9.0', 0)] == [('1.9.0', 1)]
    E
    E         At index 0 diff: ('1.9.0', 0) != ('1.9.0', 1)
    E         Use -v to get more diff
    FAILED tests/test_bugs.py::test_the_rework_by_version_reads_a_past_unknown_fix_filled
    1 failed, 3 passed, 119 deselected in 12.07s

### Call 30

Command:
    git diff --stat scripts/; uv run --group dev pytest -q "tests/test_bugs.py::test_the_rework_by_version_reads_a_past_unknown_fix_filled" 2>&1 | tail -1; grep -n "def _git" -A12 tests/factory_helpers.py tests/land_helpers.py tests/train_helpers.py; grep -n "^from\|^import" tests/land_helpers.py tests/train_helpers.py
Exit: 0
Output:
    tests/train_helpers.py-35-def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    tests/train_helpers.py-36-    capsys.readouterr()
    tests/train_helpers.py-37-    code = fn(*args, **kwargs)
    tests/train_helpers.py-38-    return code, json.loads(capsys.readouterr().out)
    tests/train_helpers.py-39-
    tests/train_helpers.py-40-
    tests/land_helpers.py:6:from __future__ import annotations
    tests/land_helpers.py:8:import json
    tests/land_helpers.py:9:import subprocess
    tests/land_helpers.py:10:from pathlib import Path
    tests/land_helpers.py:12:import intents
    tests/land_helpers.py:13:from factory_helpers import ROOT, _folder, _load, _recorded, said_calls
    tests/train_helpers.py:6:from __future__ import annotations
    tests/train_helpers.py:8:import json
    tests/train_helpers.py:9:import subprocess
    tests/train_helpers.py:10:from pathlib import Path
    tests/train_helpers.py:12:import intents
    tests/train_helpers.py:13:import pytest
    tests/train_helpers.py:14:from factory_helpers import ROOT, _folder, _load, _recorded
    tests/train_helpers.py:15:from train_driver import asked, drive_train, verdict, verified

### Call 31

Command:
    python3 - <<'EOF'
    import re
    p='tests/factory_helpers.py'; s=open(p).read()
    old='["git", "-C", str(root), *args], capture_output=True, text=True, check=True'
    new='["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True'
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    for p,imp in [('tests/land_helpers.py','from factory_helpers import ROOT, _folder, _load, _recorded, said_calls'),('tests/train_helpers.py','from factory_helpers import ROOT, _folder, _load, _recorded')]:
        s=open(p).read()
        block='''def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
        )
        return out.stdout.strip()


    '''
        assert s.count(block)==1; s=s.replace(block,'')
        assert s.count(imp)==1; s=s.replace(imp, imp.replace('_folder,','_folder, _git,'))
        open(p,'w').write(s)
    EOF
    grep -c "subprocess" tests/land_helpers.py tests/train_helpers.py; grep -n "^from factory_helpers" tests/land_helpers.py tests/train_helpers.py
Exit: 0
Output:
    tests/land_helpers.py:1
    tests/train_helpers.py:2
    tests/land_helpers.py:13:from factory_helpers import ROOT, _folder, _git, _load, _recorded, said_calls
    tests/train_helpers.py:14:from factory_helpers import ROOT, _folder, _git, _load, _recorded

### Call 32

Command:
    sed -i '' '/^import subprocess$/d' tests/land_helpers.py && grep -n subprocess tests/land_helpers.py tests/train_helpers.py; grep -rln "from land_helpers import\|from train_helpers import\|land_helpers\._git\|train_helpers\._git" tests | head -20
Exit: 0
Stages: 0 0
Output:
    tests/train_helpers.py:9:import subprocess
    tests/train_helpers.py:327:    """`train --run` in process, its own steps each a subprocess: exit, JSON, progress lines."""
    tests/test_land_checks.py
    tests/test_train_marshal.py
    tests/test_land_question.py
    tests/test_train_lifecycle.py
    tests/test_train_resolve.py
    tests/test_train.py
    tests/test_train_gate.py
    tests/test_train_loop.py
    tests/test_land_base.py
    tests/test_close_lock.py
    tests/test_land.py
    tests/test_train_patch.py

### Call 33

Command:
    ls tests/ | grep -- "-E\|helpers.py." ; grep -n "subprocess\." tests/train_helpers.py; uv run --group dev ruff check tests/ 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    9 | from pathlib import Path
      |

    Found 3 errors.
    [*] 1 fixable with `--fix`.

### Call 34

Command:
    uv run --group dev ruff check tests/ 2>&1 | grep -E "^[A-Z]+[0-9]+|-->" 
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (109 > 100)
        --> tests/test_modules.py:3346:101
    E501 Line too long (110 > 100)
        --> tests/test_modules.py:3401:101
    F401 [*] `subprocess` imported but unused
      --> tests/train_helpers.py:9:8

### Call 35

Command:
    sed -n 3399,3403p tests/test_modules.py
Exit: 0
Output:
            "MADE_UP_CACHE = 'x'\n\n\n"
            "def listed():\n"
            '    """A write before its WAIT,\n    by a named exception? No: a write before its WAIT, by a named\n'
            '    exception."""\n\n\n'
            "def quiet():\n"

### Call 36

Command:
    uv run --group dev ruff check tests/ && uv run --group dev ruff format tests/ && uv run --group dev pytest -q tests/test_modules.py -k "reverse_scan or saying_so_is_listed or write_before_a_wait or write_with_no_wait" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    243 files left unchanged
    5 passed, 239 deselected in 2.20s

### Call 37

Command:
    SDLC_FACTORY_AGENT_SESSION=1 uv run --group dev pytest -q -n 4 tests/test_train_lifecycle.py "tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit" 2>&1 | grep -E "FAILED|passed|failed"; grep -n "SDLC_FACTORY_AGENT_SESSION\|MonkeyPatch.context" tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/train_helpers.py tests/factory_helpers.py tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    1 failed, 32 passed, 11 errors in 14.13s
    tests/test_deploy_lifecycle.py:70:    with pytest.MonkeyPatch.context() as patched:
    tests/conftest.py:281:    with pytest.MonkeyPatch.context() as patched:
    tests/conftest.py:302:    with pytest.MonkeyPatch.context() as patched:
    tests/conftest.py:315:    with pytest.MonkeyPatch.context() as patched:
    tests/conftest.py:326:    with pytest.MonkeyPatch.context() as patched:
    tests/conftest.py:365:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/conftest.py:368:    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)

### Call 38

Command:
    sed -n 360,372p tests/conftest.py; sed -n 60,85p tests/test_deploy_lifecycle.py; grep -n "def made\|@pytest.fixture" -A22 tests/test_train_lifecycle.py | head -50
Exit: 0
Stages: 0 0
Output:
    478:@pytest.fixture(scope="module")
    479-def stood(tmp_path_factory) -> Path:
    480-    """Change 008 landing at `stage: test` on a branch of two commits, the base's gate named, each
    481-    record a reader asked below looks in. `_stands()` puts it in a train; copied for each reader."""
    482-    root = _member(tmp_path_factory.mktemp("stood"), None, _passed)
    483-    folder = root / ".sdlc" / "work" / NAME
    484-    (folder / "decisions.md").write_text(
    485-        "- [ ] D1 (code round 1, finding): Slow.\n"
    486-        "- [x] D2 (code round 1, default): Log it? → settled by the approver: spec R4\n",
    487-        encoding="utf-8",
    488-    )
    489-    below = root / ".sdlc" / "work" / "007-below"
    490-    below.mkdir()
    491-    (below / "intent.md").write_text("---\nid: 007\nstage: test\n---\n", encoding="utf-8")
    492-    _git(root, "add", "-A")
    493-    _git(root, "commit", "-q", "-m", "below")
    494-    (root / "mine.txt").write_text("mine\n", encoding="utf-8")
    495-    _git(root, "add", "-A")
    496-    _git(root, "commit", "-q", "-m", "mine\n\nSdlc-Landed: by=auto")
    497-    return root

### Call 39

Command:
    grep -n "def test_a_put_back_change_takes_its_patch_into_its_landing_commit" -A45 tests/test_train_gate.py | grep -n "monkeypatch\|undo\|def " 
Exit: 0
Stages: 0 0
Output:
    1:820:def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    2:821-    tmp_path, capsys, monkeypatch
    14:833-    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    15:834-    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    20:839-    monkeypatch.undo()
    34:853-    def spy(where, *args):
    39:858-    monkeypatch.setattr(factory, "_git", spy)
    43:862-    monkeypatch.setattr(factory, "_git", real)

### Call 40

Command:
    sed -n 820,875p tests/test_train_gate.py; sed -n 1,60p tests/test_train_gate.py | grep -n "fixture\|as_the_person\|in_process" 
Exit: 0
Stages: 0 0
Output:
        monkeypatch.setattr(factory, "_git", spy)
        code, out = _run(capsys, factory.landing.cmd_land, bb, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert added and all(a[:2] == ("--literal-pathspecs", "add") for a in added), added
        monkeypatch.setattr(factory, "_git", real)
        body = _git(bb, "log", "-1", "--format=%B")
        paragraphs = body.split("\n\n")
        line = "Patched (patch-1): land-1: behaviour: bb.txt:1: say more"
        assert paragraphs[-2] == line and paragraphs[-1].startswith("Sdlc-"), paragraphs
        assert _git(bb, "show", "HEAD:bb.txt") == "said more"
        amended = factory.patch_path(folder, 1, "amended")
        assert amended.read_text(encoding="utf-8") == "bb.txt\n"
        assert factory.vouched(bb, folder, amended)
        head = _git(bb, "rev-parse", "HEAD")
        assert _run(capsys, factory.landing.cmd_land, bb, "001", "person")[0] == 0
        assert _git(bb, "rev-parse", "HEAD") == head and body.count("Patched (patch-1)") == 1
        assert _git(bb, "status", "--porcelain") == ""

    21:import in_process
    60:# A fixture of the family's, found by its name.

### Call 41

Command:
    python3 - <<'EOF'
    p='tests/test_train_gate.py'; s=open(p).read()
    old='''    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        _begin(root, capsys, "autopilot")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
        monkeypatch.undo()
    '''
    new='''    with pytest.MonkeyPatch.context() as patched:
            patched.setattr(factory, "by_refusal", lambda *a: None)
            patched.setattr(factory, "autopilot_running", lambda root: True)
            _begin(root, capsys, "autopilot")
            review, arbitrate = _keeping(bb.name)
            first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
    '''
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    grep -n "^import pytest" tests/test_train_gate.py; for v in 1 ""; do SDLC_FACTORY_AGENT_SESSION=$v uv run --group dev pytest -q -n 4 tests/test_train_lifecycle.py "tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit" 2>&1 | grep -E "FAILED|ERROR|passed|failed"; done
Exit: 0
Output:
    22:import pytest
    44 passed in 14.48s
    44 passed in 12.59s

### Call 42

Command:
    echo "cpus=$SDLC_CPUS agent=${SDLC_FACTORY_AGENT_SESSION-unset}"; env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 4 tests/test_train_lifecycle.py "tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    cpus=1 agent=1
    44 passed in 11.93s

### Call 43

Command:
    git grep -n "named exception\|state like the main lock\|WRITES_BEFORE_A_WAIT\|WRITES_WITH_NO_WAIT" -- README.md docs/ plugins/factory/README.md AGENTS.md; git grep -n "_git\b" -- docs/CONTRIBUTING.md | head -3
Exit: 0
Stages: 0 0
Output:
    AGENTS.md:131:**Writes before a WAIT.** Each is a named exception to confirm-before-writing, whose docstring or
    AGENTS.md:133:a named exception`, which may wrap over two lines, so a plain `git grep` misses some.
    docs/CONTRIBUTING.md:118:(`tests/test_spawn_git.py` pins both). `SDLC_TESTS_FORK_GIT=1`, the suite's own switch, turns it

### Call 44

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 778 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    778-tests-catch-what-they-miss-today: waiting for cores (4.2 of 18 reserved, load 12.2; this step needs 11.3)
    All checks passed!
    552 files already formatted
    F.......                                                                 [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [260] == []
    E
    E         Left contains one more item: 260
    E         Use -v to get more diff

    tests/test_feature_map.py:376: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [2...
    1 failed, 7 passed, 783 deselected in 1.40s

### Call 45

Command:
    python3 - <<'EOF'
    p='AGENTS.md'; s=open(p).read()
    old="""main lock`, and `tests/test_modules.py` keeps their list, compared both ways as the writes before
    a WAIT are. `update` writes and reaches the network, so it is not in `READ_ONLY`. REFERENCE.md, *After an update*."""
    new="""main lock`, and `tests/test_modules.py` keeps their list, compared both ways as the writes before
    a WAIT are. `update` writes and reaches the network, so it is not in `READ_ONLY`. REFERENCE.md,
    *After an update*."""
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    awk 'length>100{print NR}' AGENTS.md; uv run --group dev pytest -q --static tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Stages: 4 0
Output:
    12
    no tests ran in 0.03s

### Call 46

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 778 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/778-tests-catch-what-they-miss-today/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 47

Command:
    git status --short; git diff --stat
Exit: 0
Output:
     M AGENTS.md
     M tests/factory_helpers.py
     M tests/land_helpers.py
     M tests/test_bugs.py
     M tests/test_modules.py
     M tests/test_register_github.py
     M tests/test_train_gate.py
     M tests/test_train_lifecycle.py
     M tests/train_helpers.py
    ?? .sdlc/work/
     AGENTS.md                     | 10 +++---
     tests/factory_helpers.py      |  2 +-
     tests/land_helpers.py         | 10 +-----
     tests/test_bugs.py            | 23 ++++++++++++++
     tests/test_modules.py         | 74 ++++++++++++++++++++++++++++++++++++++++++-
     tests/test_register_github.py | 23 ++++++++++++++
     tests/test_train_gate.py      | 12 +++----
     tests/test_train_lifecycle.py |  5 ++-
     tests/train_helpers.py        | 10 +-----
     9 files changed, 138 insertions(+), 31 deletions(-)

