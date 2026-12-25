# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 67f045b9-01d7-4aa9-88d1-0fb905d39fe7
Task: patch

### Call 1

Command:
    grep -n "ids\|Failed:\|FAILED_\|def shard\|def bisect\|TIME_TAG" tests/remote_gate.py | head -40; ls .sdlc/work/576-shards-split-by-time/build; cat .sdlc/work/576-shards-split-by-time/build/patch-1.md 2>/dev/null | head -40
Exit: 0
Output:
    28:The shards split by measured time (576). Each shard prints a `TIME_TAG` line per file it ran with
    91:TIME_TAG = "remote-gate-time"
    92:TIME_LINE = re.compile(rf"^{TIME_TAG} (\d+(?:\.\d+)?) (\S+\.py)$")
    231:def shard_command(i: int, n: int, root: Path, env: dict[str, str]) -> tuple[list[str], dict]:
    262:def shard(i: int, n: int, root: Path, env: dict[str, str]) -> int:
    264:    the whole suite in their place. After pytest, one `TIME_TAG` line for each file it ran with
    280:            print(f"{TIME_TAG} {times[path]:.3f} {path}", flush=True)
    342:    """The `{file: seconds}` the shards' `TIME_TAG` lines in `gh run view --log`'s `log` give,
    land-1.behaviour.evidence.md
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/576-shards-split-by-time/.sdlc/work/576-shards-split-by-time && cat build/patch-1.ask.md; grep -n -i "ids\|bisect\|Failed:\|stack\|resolution\|572" build/land-1.md | head -30
Exit: 0
Output:
    KEPT: land-1: code: tests/remote_gate.py:333: `shard()` prints a `remote-gate-time` line for every file it ran, including on a bisect run (`ids` set). That run executes only the named failing tests, so each file's time is a fraction of its
    BASE-TREE: ef440e977d661007b3349f59ca5bdb042fd53299
    4:- **572 (kept as it was):**
    6:  - `FAILED_LINE` and `IDS_ENV`;
    7:  - `failed_ids()` and `pytest_args()`;
    8:  - the `ids` parameter of `shard_command`.
    13:- **Where both touched `shard_command`:** it keeps 572's `ids` handling and 576's read of the measured times from `TIMES_PATH`. The times go into `split()` along with the light set.
    14:- **Where both touched `shard()`:** it reads `Failed:` ids from the scratch commit, as 572 does, and builds pytest's arguments with `pytest_args(ids)`. It also runs pytest with `--junitxml`, as 576 does, and prints one `remote-gate-time`
    17:- I dropped 576's `_changed_of` helper and wrote its one-line body inline in `shard()`. The 572 side already had `shard_command` read `runner_changed` directly.

### Call 3

Command:
    grep -n "IDS_ENV\|def failed_ids\|def pytest_args\|def shard\b\|def shard(" <path-to-clone>/tests/remote_gate.py | head; ls <path-to-clone>/.claude/worktrees/ | grep -E "^57[0-9]"
Exit: 0
Output:
    44:ids in `SDLC_FAILED_IDS` (`failed_gate.IDS_ENV`), which `conftest.py` reads as it reads the red
    107:IDS_ENV = failed_gate.IDS_ENV
    214:def failed_ids(message: str) -> list[str]:
    219:def pytest_args(ids: list[str]) -> list[str]:
    232:    run_env = {k: v for k, v in env.items() if k not in ("SDLC_CHANGED", IDS_ENV)}
    236:        run_env[IDS_ENV] = "\n".join(ids)
    250:def shard(i: int, n: int, root: Path, env: dict[str, str]) -> int:
    572-landing-gate-runs-remote
    574-short-runs-teach-history
    575-remote-runs-when-it-pays
    576-shards-split-by-time
    577-remote-check-books-remote-cores

### Call 4

Command:
    sed -n 205,275p <path-to-clone>/tests/remote_gate.py; grep -n "TIME_TAG\|junit" <path-to-clone>/tests/remote_gate.py | head -3
Exit: 0
Output:
        files, run_env = shard_command(i, n, root, env, ids)
        if not files:
            print(f"shard {i} of {n} has no test files", flush=True)
            return PASSED
        argv = [sys.executable, *pytest_args(ids), *files]
        return subprocess.run(argv, cwd=root, env=run_env).returncode


    def started(run: dict) -> bool:
        """Whether any job of `run` has left the queue."""
        return any(job.get("status") not in ("queued", "waiting", "pending", "requested")
                   for job in run.get("jobs") or [])  # fmt: skip


    def verdict(run: dict) -> tuple[int, str] | None:
        """What a run, as `gh run view --json status,conclusion,jobs` gives it, says: None while it
        goes; 1 when a gate step failed; 0 when every job and every step succeeded, each job with its
        `pytest` step; 75 with why in every other case."""
        if run.get("status") != "completed":
            return None

### Call 5

Command:
    grep -n "def failed_ids" <path-to-clone>/.claude/worktrees/576-shards-split-by-time/tests/remote_gate.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    grep -n "def failed_ids" <path-to-clone>/tests/remote_gate.py
Exit: 0
Output:
    214:def failed_ids(message: str) -> list[str]:

## Run 2

Session: 67f045b9-01d7-4aa9-88d1-0fb905d39fe7
Task: patch-mend
Replaced: 7e56956fd7b346ec

### Call 1

Command:
    grep -n "def failed_ids" <path-to-clone>/.claude/worktrees/576-shards-split-by-time/tests/remote_gate.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    /usr/bin/grep -n "def failed_ids" <path-to-clone>/.claude/worktrees/576-shards-split-by-time/tests/remote_gate.py
Exit: 1
Output:

### Call 3

Command:
    /usr/bin/grep -n "def failed_ids" <path-to-clone>/tests/remote_gate.py
Exit: 0
Output:
    214:def failed_ids(message: str) -> list[str]:

