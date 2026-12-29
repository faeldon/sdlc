# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 24085616-0609-4b5e-8516-6d1e34573eb3
Task: build

### Call 1

Command:
    git status --short && git diff --stat && git log --oneline -1
Exit: 0
Output:
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_archive.py
     M tests/test_register_lands.py
     M tests/test_release.py
     M tests/test_retro.py
     M tests/test_train.py
    ?? .sdlc/work/672-close-and-retro-read-committed-text-once/
     scripts/closing.py           | 248 +++++++++++++++++++++++---------------
     scripts/retro.py             |  90 ++++++++++++--
     scripts/sdlc.py              | 187 +++++++++++++++++++++++------
     tests/test_archive.py        | 143 ++++++++++++++++++++++
     tests/test_register_lands.py |  85 ++++++++++++-
     tests/test_release.py        | 139 ++++++++++++++++++++++
     tests/test_retro.py          | 278 ++++++++++++++++++++++++++++++++++++++++++-
     tests/test_train.py          |   4 +-
     8 files changed, 1018 insertions(+), 156 deletions(-)
    3c47abd0 File 2026-12-29-5, 2026-12-29-6

### Call 2

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "once_after_the_merge" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('intent.md', [('show', '001-thing:.sdlc/work/001-thing/intent.md'), ('show', '001-thing:.sdlc/work/001-thing/intent.m...tent.md'), ('show', '001-thing:.sdlc/work/001-thing/intent.md'), ('show', '001-thing:.sdlc/
    E           assert 5 <= 2
    1 failed, 215 deselected in 0.55s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "own_moments" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: under the lock
    E       assert 0 == 1
    1 failed, 215 deselected in 0.54s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "no_byte_of" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 215 deselected in 0.94s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "no_byte_of" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('Close 001-t...da6b429bf71a') == ('Close 001-t...b1bb74166b92')
    1 failed, 215 deselected in 1.03s

### Call 6

Command:
    git diff scripts/closing.py | grep -nE "or True|and False|if False|None if name|decision.md\"\)\)" ; git diff scripts/ | grep -cE "^\+.*(or True|and False|if False)"; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1; uv run --group dev pytest -q tests/test_archive.py -k "once_after_the_merge or own_moments or no_byte_of or one_reading" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    0
    All checks passed!
    234 files already formatted
    4 passed, 212 deselected in 1.90s

### Call 7

Command:
    git grep -nE "tag --contains|_release_of|GIT_PER_CHANGE|cat-file --batch|_blobs|_change_base\(|_records_at|rev-parse --verify.*resolve|_rule_items" -- README.md docs/ AGENTS.md plugins/factory/README.md .sdlc/*.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    sed -n 1135,1140p scripts/sdlc.py; uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py
Exit: 1
Output:
    # What git has been asked while `git_memo()` holds it open, keyed by root and argv (429 R11), and
    # `_blobs()`'s answers by root and spec (672 R6), else None. Opened only by `retro.py`'s `retro()`, `retro_report()`, `retro_insights()` and `tune()`.
    _GIT_MEMO: dict | None = None
    # The git verbs whose answer depends on refs and objects alone, which the memo keeps; and those
    # that read the working tree or the index, which it never keeps. Copies of `factory.py`'s.
    _GIT_KEPT = frozenset(
    E501 Line too long (150 > 100)
        --> scripts/sdlc.py:1136:101
         |
    1135 | …keyed by root and argv (429 R11), and
    1136 | … Opened only by `retro.py`'s `retro()`, `retro_report()`, `retro_insights()` and `tune()`.
         |                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1137 | …
    1138 | …ne, which the memo keeps; and those
         |

    Found 1 error.

### Call 9

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    234 files already formatted

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 672 > /tmp/672_check.log 2>&1; echo "exit $?"; tail -25 /tmp/672_check.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b10pckn57. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-672-close-and-retro-read-committed-text-once/24085616-0609-4b5e-8516-6d1e34573eb

### Call 11

Command:
    for i in $(seq 85); do grep -q "^exit" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-672-close-and-retro-read-committed-text-once/24085616-0609-4b5e-8516-6d1e34573eb3/tasks/b10pckn57.output 2>/dev/null && break; sleep 10; done; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-672-close-and-retro-read-committed-text-once/24085616-0609-4b5e-8516-6d1e34573eb3/tasks/b10pckn57.output | tail -30; tail -5 /tmp/672_check.log
Exit: 0
Output:
    remote-gate-time 0.194 tests/test_session_temp.py
    remote-gate-time 4.306 tests/test_setup_lifecycle.py
    remote-gate-time 2.401 tests/test_ship_rounds.py
    remote-gate-time 3.437 tests/test_suite_shape.py
    remote-gate-time 2.996 tests/test_unrun.py
    remote-gate-time 2.478 tests/test_update.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_retro_hosts.py::test_host_reads_are_log_and_show_only - AssertionError: ['git', '-C', '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_host_reads_are_log_and_sh0/zebracorp-ledger', 'cat-file', '--batch']
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_retro.py] - AssertionError: test_retro.py: a portable test's helper names no encoding at ['_git:67', '_repo:80']
    FAILED tests/test_factory_agent.py::test_the_never_ran_record_decides_nothing - AssertionError: retro.py
    Remote gate red (red at gate (2): pytest, gate (1): pytest): run 52536197426
    672-close-and-retro-read-committed-text-once: the remote gate warns: the gate mirror's Actions budget runs out in about 2.1 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $6 would carry it there

    [exited with code 0]
    FAILED tests/test_retro_hosts.py::test_host_reads_are_log_and_show_only - AssertionError: ['git', '-C', '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_host_reads_are_log_and_sh0/zebracorp-ledger', 'cat-file', '--batch']
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_retro.py] - AssertionError: test_retro.py: a portable test's helper names no encoding at ['_git:67', '_repo:80']
    FAILED tests/test_factory_agent.py::test_the_never_ran_record_decides_nothing - AssertionError: retro.py
    Remote gate red (red at gate (2): pytest, gate (1): pytest): run 52536197426
    672-close-and-retro-read-committed-text-once: the remote gate warns: the gate mirror's Actions budget runs out in about 2.1 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $6 would carry it there

### Call 12

Command:
    grep -n "def test_host_reads_are_log_and_show_only" -A30 tests/test_retro_hosts.py; grep -n "def test_the_never_ran_record_decides_nothing" -A30 tests/test_factory_agent.py
Exit: 0
Output:
    2537-    board = sdlc._load_board()
    2538-
    2539-    def steady(value):
    2540-        """`value` with its clock (`now`, every `*_ago`) left out, at any depth."""
    2541-        if isinstance(value, dict):
    2542-            return {k: steady(v) for k, v in value.items() if k != "now" and not k.endswith("_ago")}
    2543-        return [steady(v) for v in value] if isinstance(value, list) else value
    2544-
    2545-    def readings() -> tuple:
    2546-        status = sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False))
    2547-        said = json.loads(capsys.readouterr().out)
    2548-        mine = {c["change"]: c for c in said["changes"]}[NAME]
    2549-        # The card's `files` lists every file in the folder, whatever it holds: no reading of it.
    2550-        # Its clock (`now`, its ages) ticks between readings.
    2551-        cards = {c["change"]: c for c in board.state(root)["changes"]}[NAME]
    2552-        cards = steady({k: v for k, v in cards.items() if k != "files"})
    2553-        return (
    2554-            _verdicts(root, capsys), _run(capsys, factory.landing.cmd_land_verdicts, root, "008"),
    2555-            status, steady(mine), cards, factory.mended(folder), factory.reasked(folder),
    2556-        )  # fmt: skip

### Call 13

Command:
    grep -n "def test_every_portable_test_s_helpers_name_their_encoding" -B5 -A40 tests/test_windows.py | head -80
Exit: 0
Stages: 0 0
Output:
    540-        "def _read(p):\n"
    541-        "    return p.read_text()\n"
    542-        "def _fine(p):\n"
    543-        '    subprocess.run(["git"], text=True, encoding="utf-8")\n'
    544-        '    p.write_text("x", encoding="utf-8", newline="\\n")\n'
    545-        "    subprocess.run(['git'], capture_output=True)\n"
    546-        "def _unreached(p):\n"
    547-        "    p.read_text()\n"
    548-        "@pytest.fixture\n"
    549-        "def plugin(base):\n"
    550-        '    base.write_text("x", encoding="utf-8")\n'
    551-        "@pytest.fixture\n"
    552-        "def base(tmp_path):\n"
    553-        "    return tmp_path.read_text()\n"
    554-        "@pytest.fixture\n"
    555-        "def unrequested(p):\n"
    556-        "    p.read_text()\n"
    557-        "@pytest.mark.portable\n"
    558-        "def test_a(p, plugin):\n"
    559-        "    _git(p)\n"

### Call 14

Command:
    git grep -nE "log.{0,10}and.{0,10}show|cat-file" -- docs/ README.md scripts/retro.py | head; grep -n "never-ran\|NEVER_RAN" tests/test_factory_agent.py | head; sed -n 2556,2600p tests/test_factory_agent.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_an_agent_session_is_marked_and_tell_refuses_inside_one(tmp_path, capsys, monkeypatch):
        """378 R4: every `claude` session `_claude()` starts is given `AGENT_SESSION_ENV`, and an
        agent's own commands keep it (`_run_unheld()`, as `command-run` runs them); `tell` run with it
        set refuses, writing nothing and keeping the words file."""
        seen = []

        def run(argv, *args, **kwargs):
            seen.append(kwargs.get("env") or {})
            return _Done(_event("result", "Built it."))

        monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
        monkeypatch.setattr(factory.subprocess, "run", run)
        monkeypatch.setattr(
            factory, "_session", lambda argv, cwd, share, told: (run(argv, env=told), None)
        )
        factory._claude(["claude"], tmp_path)
        assert seen[-1].get(factory.AGENT_SESSION_ENV), seen[-1].keys()
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")

### Call 15

Command:
    grep -n '"AUTOPILOT_NOTES", "NEVER_RAN"' scripts/retro.py; grep -n "named - set(sdlc.retro.RECORD_NAMES)" tests/test_retro.py
Exit: 0
Output:
    1439:    "AUTOPILOT_NOTES", "NEVER_RAN", "LAND_STEP", "LAND_TRAIN", "STEP", "LAND_ACCEPT",
    8801:    assert named - set(sdlc.retro.RECORD_NAMES) == set()

### Call 16

Command:
    grep -n "^def _blob_repo" -A10 tests/test_retro.py
Exit: 0
Output:
    8540:def _blob_repo(tmp_path: Path) -> tuple[Path, str]:
    8541-    root = _repo(tmp_path)
    8542-    for rel, data in BLOBS.items():
    8543-        (root / rel).parent.mkdir(parents=True, exist_ok=True)
    8544-        (root / rel).write_bytes(data)
    8545-    _git(root, "-c", "core.autocrlf=false", "add", "-A")
    8546-    _git(root, "commit", "-q", "-m", "blobs")
    8547-    return root, _git(root, "rev-parse", "HEAD")
    8548-
    8549-
    8550-@pytest.mark.portable

### Call 17

Command:
    grep -n '_git(root, "add", "-A")\|_git(root, "commit", "-q", "-m", "latin")' tests/test_retro.py | head
Exit: 0
Stages: 0 0
Output:
    82:    _git(root, "add", "-A")
    123:        _git(root, "add", "-A")
    149:    _git(root, "add", "-A")
    157:        _git(root, "add", "-A")
    176:    _git(root, "add", "-A")
    336:    _git(root, "add", "-A")
    344:    _git(root, "add", "-A")
    465:    _git(root, "add", "-A")
    978:    _git(root, "add", "-A")
    1008:    _git(root, "add", "-A")

### Call 18

Command:
    grep -n "cat-file" tests/test_retro_hosts.py; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1; uv run --group dev python /tmp/672_count.py 2>&1 | tail -1; uv run --group dev pytest -q tests/test_retro_hosts.py tests/test_windows.py tests/test_factory_agent.py::test_the_never_ran_record_decides_nothing tests/test_retro.py -k "host_reads or portable_test_s_helpers or never_ran or batch or every_path_a_record or grow_by or repeats_no_kept or recorder_sees or records_are_read" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head
Exit: 0
Stages: 1 0 0
Output:
    316:    # `cat-file`: the batch reader's one read of many blobs (672 R5), a read as `show` is.
    317:    allowed = {"log", "show", "cat-file", "rev-parse", "symbolic-ref", "for-each-ref", "rev-list"}
    All checks passed!
    234 files already formatted
    [75, 123] 16.0
    E       AssertionError: [74, 122]
    E       assert ((122 - 74) / 3) <= 15
    FAILED tests/test_retro.py::test_git_reads_grow_by_at_most_the_bound_per_change
    1 failed, 152 passed, 737 deselected in 25.72s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "grow_by or every_path_a_record or batch_reader_changes" 2>&1 | tail -1; uv run --group dev ruff check tests/test_retro.py && uv run --group dev ruff format --check tests/test_retro.py
Exit: 0
Output:
    6 passed, 461 deselected in 11.41s
    All checks passed!
    1 file already formatted

### Call 20

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 672 > /tmp/672_check2.log 2>&1; echo "exit $?" >> /tmp/672_check2.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b97qxxawk. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-672-close-and-retro-read-committed-text-once/24085616-0609-4b5e-8516-6d1e34573eb

### Call 21

Command:
    for i in $(seq 85); do grep -q "^exit" /tmp/672_check2.log 2>/dev/null && break; sleep 10; done; tail -8 /tmp/672_check2.log
Exit: 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    672-close-and-retro-read-committed-text-once: the remote gate warns: the gate mirror's Actions budget runs out in about 2.1 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $7 would carry it there
    exit 0

### Call 22

Command:
    grep -E "passed|failed|Remote gate|green|red" /tmp/672_check2.log | tail -8; cd <path-to-clone>/.claude/worktrees/672-close-and-retro-read-committed-text-once && git status --short
Exit: 0
Output:
    8 passed, 724 deselected in 1.43s
    Remote gate run 52538816834 dispatched
    Remote gate passed: run 52538816834
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_archive.py
     M tests/test_register_lands.py
     M tests/test_release.py
     M tests/test_retro.py
     M tests/test_retro_hosts.py
     M tests/test_train.py
    ?? .sdlc/work/672-close-and-retro-read-committed-text-once/

