# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 922bb6e3-ed0a-4fd5-b68e-d314ce34cd57
Task: build

### Call 1

Command:
    ls .sdlc/work/310-gate-faster && cat .sdlc/work/310-gate-faster/intent.md .sdlc/work/310-gate-faster/spec.md && cat .sdlc/work/310-gate-faster/plan.md && git status --short && git log --oneline -3
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    ?? .sdlc/work/310-gate-faster/
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue

### Call 2

Command:
    ls .sdlc/work/310-gate-faster/runs && wc -l plugins/factory/scripts/*.py tests/test_train.py tests/factory_helpers.py && grep -n "def _git\b\|def _git_z\|def _git(" -A30 plugins/factory/scripts/factory.py | head -90
Exit: 0
Output:
    530-
    531-
    532-def _utf8_streams() -> None:
    533-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    534-    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    535-    for stream in (sys.stdout, sys.stderr):
    536-        with suppress(AttributeError, ValueError, OSError):
    537-            stream.reconfigure(encoding="utf-8")
    538-
    539-
    540-def _sh(command: str) -> list[str]:
    541-    """The argv that runs the host's gate, and `[ui]`'s server and screenshots, through `sh -c`
    542-    on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on
    543-    PATH, Git for Windows', never `cmd.exe`. Raises OSError when Windows has none. Copied from
    544-    `sdlc.py`, pinned by a test."""
    545-    if os.name != "nt":
    546-        return ["/bin/sh", "-c", command]
    547-    found = shutil.which("sh")
    548-    if found is None:
    549-        raise OSError("no sh on PATH: install Git for Windows, whose sh runs a host's commands")

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/310-gate-faster/.sdlc/work/310-gate-faster/runs && cat held.md step.md spec-questions.md | head -80
Exit: 0
Output:
    SINCE: 2026-12-07T23:36:13Z
    STEP: build
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, test, behaviour
    SINCE: 2026-12-08T00:15:10Z
    DEPTH: light

    Resolved from the code:
    - **Is one reading one process?** Not always. The skill and the tests read in process, and only `train --run` reads in a subprocess per step (`_run_loop()` → `_run_one(main, ["train"], main)`). So the memo is a scope around `_train_reading(
    - **Where do the repeated `rev-parse` calls come from?** Mostly `_rebasing()` and `current_branch()` (`rev-parse --git-path`, four calls between them per change per use), `_landing_commit()` and `_base_command()`'s config read at the base b
    - **Do all of the reading's git calls go through `_git`?** No. `landing.py` has 11 direct `subprocess.run(["git", …])` sites, so the design routes the ones a reading reaches through one runner.
    - **Which serial-suite figure?** The sum of junit `time` attributes from this repo's own `retro.test_times` command (`.sdlc/config.toml`), which is how the retro's 2,899 s was read. No 48-minute serial run is needed.
    - **Which slow tests are in scope?** Six. The intent names five, and the register entry it takes in adds `test_unchanged_checks_run_as_stacked_without_a_stop` (28.2 s), which falls within the intent's "28 to 35 seconds".
    - **Nits:** the intent takes in none (two ideas, 2026-11-22-48 and 2026-11-20-50), so the spec has no `Nits taken in:` line.

    Left for the person:
    - **R2's bound: at most half of today's git count for a driven train of three.** A tighter bound pins more of the gain but may push the build towards the `cat-file --batch` design rejected above. A looser one lets the count creep back up.
    - **R8's line: 15 seconds per test on the build's machine.** "Well under 28 to 35" is the intent's phrase, and 15 is my reading of it. Timing lines vary by machine, which is why R8 is a `checks.md` section run once at accept, not a gate tes
    - **Who decides a drifted test's removal: the review, or you?** The register entry says the review decides. The spec has the builder record each verdict and the review weigh it, with a test of unclear intent left in and asked about rather t

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/310-gate-faster && cat .sdlc/config.toml | grep -n -B2 -A6 "test_times\|check =" ; cat check.sh; grep -n "def cmd_check" -A60 plugins/factory/scripts/factory.py | head -90
Exit: 0
Output:
    5626-        )
    5627-        if busy:
    5628-            print(f"{folder.name}: {parking.busy_line(busy)}", file=sys.stderr, flush=True)
    5629-    return done.returncode
    5630-
    5631-
    5632-@command(
    5633-    "check",
    5634-    "the base branch's check, in a gate slot, recording nothing",
    5635-    arg("id"),
    5636-)
    5637-def cli_check(root: Path, args) -> int:
    5638-    return cmd_check(root, args.id)
    5639-
    5640-
    5641-def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    5642-    """Run the base branch's `[commands] check` in the change's worktree on its newest build, and
    5643-    add the attempt to `build/round-<N>.gate.md`; with `land`, on the change as a landing rebased
    5644-    it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
    5645-    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,

### Call 5

Command:
    grep -n "def _run_check" -A40 plugins/factory/scripts/factory.py | grep -n "CPUS\|cpu\|env" 
Exit: 0
Output:
    3:5528-    `jobs` in `SDLC_CPUS`: the one place this script runs a host's command, for `gate` (`capture`,
    6:5531-    Its environment is `child_env(jobs)`. Raises what `subprocess.run` raises."""
    10:5535-            stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT, env=child_env(jobs),
    14:5539-        env=child_env(jobs),

### Call 6

Command:
    mkdir -p /tmp/310 && f=/tmp/310/junit-before.xml; s=$(date +%s); uv run --group dev pytest -q -n auto --junitxml="$f" >/tmp/310/suite-before.log 2>&1; e=$(date +%s); echo "wall $((e-s))" > /tmp/310/suite-before.wall; tail -3 /tmp/310/suite-before.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bis38k3yr. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-310-gate-faster/922bb6e3-ed0a-4fd5-b68e-d314ce34cd57/tasks/bis38k3yr.output. You

### Call 7

Command:
    grep -n "def _train_reading" -A80 plugins/factory/scripts/landing.py | head -150; grep -n "subprocess.run" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2792-        if not _stacked(state, name):
    2793-            if mine.get("on") == onto and not mine.get("stacked"):
    2794-                _fresh_round(tree / factory.work_rel(tree) / name, mine)
    2795-                mine["stacked"] = head  # already there: it never moved
    2796-            else:
    2797-                return done("stack", name, onto=onto)
    2798-        elif head != mine["stacked"] and _tree_changed(tree, mine["stacked"], head):
    2799-            mine["stacked"] = head  # a fix amended in: what is above re-stacks on it
    1785:        subprocess.run(
    1803:        done = subprocess.run(
    1850:        done = subprocess.run(
    2051:            done = subprocess.run(
    2427:    done = subprocess.run(
    2508:    done = subprocess.run(
    3248:    done = subprocess.run(
    3540:    done = subprocess.run(["git", "-C", str(root), "rebase", "-q", "--onto", onto, upstream],
    3547:        done = subprocess.run(["git", "-C", str(root), "rebase", "--continue"],
    3616:    shown = subprocess.run(["git", "-C", str(root), "show", f"{pre}:{rel}"], capture_output=True)
    3636:        got = subprocess.run(["git", "-C", str(root), "cat-file", "blob", sha], capture_output=True)
    3892:    done = subprocess.run(["git", "-C", str(root), "rebase", "--continue"], capture_output=True,

### Call 8

Command:
    sed -n 2799,2960p plugins/factory/scripts/landing.py; grep -n "def cmd_train\b\|def cmd_train(" -A60 plugins/factory/scripts/landing.py | grep -n "_train_reading" 
Exit: 0
Output:
        stacked commit; `stop` when the last one there is red. Never bisected: a slow build that
        needs what no change caused is the person's to read."""
        base = state["base"]
        live = train_live(state)
        if factory._base_command(main, base, "build") is None:
            return None
        if not any(build_due(trees[name], base) for name in live):
            return None
        if forged := _read_builds(main, state, trees):
            return {"next": "stop", "reason": _forged_reason(forged)}
        tip = live[-1]
        stacked = state["changes"][tip].get("stacked")
        builds = state["builds"]
        if any(b["verdict"] == "PASS" and _is_ancestor(main, stacked, b["commit"]) for b in builds):
            return None
        mine = [b for b in builds if b["commit"] == stacked]
        if not mine:
            return {"next": "build", "change": tip}
        last = mine[-1]
    55:2577-    return _train_reading(main, cfg, state)

### Call 9

Command:
    grep -n "^def \|^    def \|^@pytest\|^@" tests/factory_helpers.py | head -60; grep -n "def drive_train" -A60 tests/*.py | head -90
Exit: 0
Output:
    tests/train_driver.py-105-        readings.append(out)
    tests/train_driver.py-106-        nxt = out.get("next")
    tests/train_driver.py-107-        if until is not None and until(out):
    tests/train_driver.py-108-            return readings
    tests/train_driver.py-109-        if nxt in (None, "done"):
    tests/train_driver.py-110-            return readings
    tests/train_driver.py-111-        if nxt == "stop":
    tests/train_driver.py-112-            assert not strict, out
    tests/train_driver.py-113-            code, stopped = _run(capsys, factory.landing.cmd_train, root, stop=True)
    tests/train_driver.py-114-            assert code == 0, stopped
    tests/train_driver.py-115-            readings.append(stopped)
    tests/train_driver.py-116-            return readings
    tests/train_driver.py-117-        tree, num = Path(out["worktree"]), out["change"].split("-")[0]
    tests/train_driver.py-118-        folder = folder_of(tree)
    tests/train_driver.py-119-        if nxt == "commit":
    tests/train_driver.py-120-            for first in out["before"]:
    tests/train_driver.py-121-                assert _run(capsys, getattr(factory, f"cmd_{first}"), tree, num)[0] == 0
    tests/train_driver.py-122-            code, done = _run(capsys, factory.landing.cmd_land, tree, num, out["by"])
    tests/train_driver.py-123-            assert code == 0, done
    tests/train_driver.py-124-        elif nxt == "stack":

### Call 10

Command:
    sed -n 1,63p tests/train_driver.py; sed -n 124,260p tests/train_driver.py
Exit: 0
Output:
                cmd = None

    argv = sys.argv[1:]
    agent = argv[argv.index("--agent") + 1].split(":")[-1]
    cwd = Path.cwd()
    plan = json.loads(Path(os.environ["TRAIN_AGENTS"]).read_text(encoding="utf-8"))
    start = time.time()
    entry = plan.get(f"{cwd.name}:{agent}") or plan.get(agent) or {}
    markers = [n for n in ("SDLC_FACTORY_AUTOPILOT_RUN", "SDLC_FACTORY_TRAIN_RUN") if n in os.environ]
    log = Path(os.environ["TRAIN_AGENTS_LOG"])
    lines = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
    calls = [json.loads(x) for x in lines]
    again = entry.get("once") and any(c["agent"] == agent and c["change"] == cwd.name for c in calls)
    if again:
        entry = {"reply": entry.get("then_reply")}
    for path, text in (entry.get("write") or {}).items():
        (cwd / path).parent.mkdir(parents=True, exist_ok=True)
        (cwd / path).write_text(text, encoding="utf-8")
    if entry.get("block"):
        flag = Path(entry["block"])

### Call 11

Command:
    grep -n '\["git"' plugins/factory/scripts/*.py | grep -v "^.*#"
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:1337:        ["git", "-C", str(main), "merge-base", "--is-ancestor", sha, upstream],
    plugins/factory/scripts/factory.py:512:            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    plugins/factory/scripts/factory.py:525:            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    plugins/factory/scripts/factory.py:4728:        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
    plugins/factory/scripts/factory.py:8644:            ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=U", "-z"],
    plugins/factory/scripts/factory.py:8684:            ["git", "-C", str(root), "ls-files", "--stage", "-z"],
    plugins/factory/scripts/landing.py:1786:            ["git", "-C", str(root), "commit", "-q", "-F", "-"], input=message,
    plugins/factory/scripts/landing.py:1804:            ["git", "-C", str(root), "status", "--porcelain", "-z", "--untracked-files=all"],
    plugins/factory/scripts/landing.py:1851:            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    plugins/factory/scripts/landing.py:2052:                ["git", "-C", str(root), "rebase", "-q", "--onto", onto, mine["on"]],
    plugins/factory/scripts/landing.py:2428:        ["git", "-C", str(root), "diff", "--quiet", a, b, "--", ".",
    plugins/factory/scripts/landing.py:2509:        ["git", "-C", str(tree), "reset", "-q", "--keep", mine["pre"]],
    plugins/factory/scripts/landing.py:3540:    done = subprocess.run(["git", "-C", str(root), "rebase", "-q", "--onto", onto, upstream],
    plugins/factory/scripts/landing.py:3547:        done = subprocess.run(["git", "-C", str(root), "rebase", "--continue"],
    plugins/factory/scripts/landing.py:3616:    shown = subprocess.run(["git", "-C", str(root), "show", f"{pre}:{rel}"], capture_output=True)
    plugins/factory/scripts/landing.py:3636:        got = subprocess.run(["git", "-C", str(root), "cat-file", "blob", sha], capture_output=True)
    plugins/factory/scripts/landing.py:3892:    done = subprocess.run(["git", "-C", str(root), "rebase", "--continue"], capture_output=True,

### Call 12

Command:
    sed -n 1795,1870p plugins/factory/scripts/landing.py; sed -n 2415,2440p plugins/factory/scripts/landing.py; sed -n 3240,3260p plugins/factory/scripts/landing.py; grep -n "def _is_ancestor" -A12 plugins/factory/scripts/landing.py
Exit: 0
Output:
        except ValueError:
            data = None
        return done.returncode, data if isinstance(data, dict) else None, done.stderr or done.stdout


    def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
        """Commands of this script started together and waited for, each a subprocess writing to a
    2416:def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    2417-    return (
    2418-        bool(older and newer)
    2419-        and factory._git(root, "merge-base", "--is-ancestor", older, newer) is not None
    2420-    )
    2421-
    2422-
    2423-def _tree_changed(root: Path, a: str, b: str) -> bool:
    2424-    """Whether commits `a` and `b` differ outside `.sdlc/work/`: a fix amended into a stacked
    2425-    change, which what is above it must re-stack on; never the records, nor the `Close` commits'
    2426-    removals, which a rebase past them brings."""
    2427-    done = subprocess.run(
    2428-        ["git", "-C", str(root), "diff", "--quiet", a, b, "--", ".",

### Call 13

Command:
    sed -n 1,140p tests/test_train.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_close_holds_the_lock_from_its_merge_to_its_close(tmp_path, capsys, monkeypatch) -> None:
        """R13: with close paused after its merge, a session filing an idea under the lock waits, so
        no `File` commit can land between the change's commit and its `Close`."""
        root = _plain_repo(tmp_path)
        tree, folder = _shipped(root, "reopen")
        paused, go = threading.Event(), threading.Event()
        real = sdlc.closing.measure_change

        def pausing(main, branch, cfg):
            paused.set()  # just after the merge, before the Close commit
            assert go.wait(10)
            return real(main, branch, cfg)

        monkeypatch.setattr(sdlc.closing, "measure_change", pausing)
        results: dict = {}

        def closing() -> None:

### Call 14

Command:
    grep -n "^def _three\|^def _train_repo\|^def _factory_change\|^def _made\b\|^def _three(" -A50 tests/test_train.py | head -150
Exit: 0
Output:
    504-        assert _git(trees[k], "rev-parse", "HEAD^") == heads[k - 1], f"{k + 1} on {k}"
    505-        own = _git(trees[k], "rev-list", f"main..{trees[k].name}").splitlines()
    506-        assert own == list(reversed(heads[: k + 1])), "exactly changes 1..k, one commit each"
    507-        dirty = _git(trees[k], "status", "--porcelain").splitlines()
    508-        assert all(f".sdlc/work/{trees[k].name}/" in d for d in dirty), (
    509-            "only the folder's records are uncommitted, for the close to amend in; nothing stashed"
    510-        )
    511-    stacked = readings[-1]["changes"]
    512-    assert [stacked[t.name]["stacked"] for t in trees] == heads
    513-    assert all(stacked[t.name]["pre"] != stacked[t.name]["stacked"] for t in trees[1:])
    514-    assert stacked[trees[0].name]["pre"] == heads[0], "the first change didn't move"
    515-    assert "merge" not in " ".join(_git(root, "reflog", "--format=%gs").splitlines()[:5])
    516-
    517-
    518-@needs_uv
    519-def test_a_train_of_three_lands_as_three_closes(tmp_path, capsys) -> None:
    520-    """R9: the base branch's first-parent line reads A, Close A, B, Close B, C, Close C, and
    521-    `closed_changes()` reads three records in that order, each `sha` its `Close`'s parent, each
    522-    intent shipped with its metrics from its `Close` commit."""
    523-    root, trees = _three(tmp_path)

### Call 15

Command:
    sed -n 380,472p tests/test_train.py
Exit: 0
Output:
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=names, by=by)
        assert code == 0 and out["state"] == "begun", out
        return out


    def _keeping(name: str):
        """Stand-ins for a landing round in which change `name`'s behaviour check asks for a change
        and the arbiter keeps it; every other reply passes."""

        def review(folder: Path, n: int, role: str) -> None:
            asks = folder.name == name and role == "behaviour"
            text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
            text = text or verdict(factory, role)
            (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
            _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

        def arbitrate(folder: Path, found: dict) -> None:
            verified(factory, folder, found["round"], kept=asked(found))

        return review, arbitrate

### Call 16

Command:
    sed -n 290,380p tests/test_train.py
Exit: 0
Output:
        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(folder, 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in REVIEWED:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(verdict(factory, role), "utf-8")
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
        return tree


    def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name


    def _move(root: Path, n: int) -> None:
        """The base branch moves on, touching nothing a change does."""
        (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", f"elsewhere-{n}.txt")

### Call 17

Command:
    sed -n 1,56p tests/factory_helpers.py
Exit: 0
Output:
    impact: minor
    stage: {stage}
    created: 2026-10-01
    updated: 2026-10-02
    idea:
    ---

    # 008 — Reopen saved drafts

    ## Problem

    Real prose, not a template.
    """


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
        )
        return out.stdout.strip()

### Call 18

Command:
    grep -n "^import\|^from\|_load(\"" tests/test_land.py | head; grep -n "factory_helpers import\|factory = " tests/test_train.py | head
Exit: 0
Output:
    9:from __future__ import annotations
    11:import contextlib
    12:import importlib.util
    13:import io
    14:import json
    15:import re
    16:import shutil
    17:import subprocess
    18:import sys
    19:from pathlib import Path
    29:from factory_helpers import _recorded, said_calls
    44:factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

### Call 19

Command:
    time uv run --group dev pytest -q -n 0 tests/test_zz_measure310.py -p no:randomly 2>&1 | tail -5; cat /tmp/310/measure.txt | head -60
Exit: 0
Output:
    1 log -1 --format=%B 08db4c652de45ce66664dc5f25fa9a741d282b94
    1 show 08db4c652de45ce66664dc5f25fa9a741d282b94:.sdlc/work/001-aa/intent.md
    1 log -1 --format=%B c881ea10c69b447420171b75962575ddd6b4e082
    1 show c881ea10c69b447420171b75962575ddd6b4e082:.sdlc/work/002-bb/intent.md
    1 log -1 --format=%B a182c9de77b8ed92ad15c3de2577952e65e54ffe
    1 show a182c9de77b8ed92ad15c3de2577952e65e54ffe:.sdlc/work/003-cc/intent.md
    1 rev-parse --git-path rebase-merge
    1 rev-parse --git-path rebase-apply
    1 ls-files --cached --others --exclude-standard
    1 merge-base main HEAD
    1 diff --name-only -z --no-renames 63cf00d9c99708978087d7a85dc1ab76699c59cd
    1 ls-files -z --others --exclude-standard
    1 merge-base --is-ancestor c881ea10c69b447420171b75962575ddd6b4e082 a182c9de77b8ed92ad15c3de2577952e65e54ffe
    1 ls-files --cached --others --exclude-standard
    1 merge-base main HEAD
    1 diff --name-only -z --no-renames 63cf00d9c99708978087d7a85dc1ab76699c59cd
    1 ls-files -z --others --exclude-standard
    1 merge-base --is-ancestor a182c9de77b8ed92ad15c3de2577952e65e54ffe a182c9de77b8ed92ad15c3de2577952e65e54ffe
    readings 14 total reading git calls 965
    by verb [('rev-parse', 437), ('show', 281), ('worktree', 68), ('branch', 50), ('ls-files', 39), ('merge-base', 36), ('log', 33), ('diff', 21)]

### Call 20

Command:
    grep -n "^def _sdlc" -A25 plugins/factory/scripts/factory.py | head -40; grep -n "def _land_readiness" -A40 plugins/factory/scripts/landing.py | grep -n "_sdlc\|subprocess\|preflight" 
Exit: 0
Output:
    8162-    uv = shutil.which("uv")
    8163-    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
    8164-    env = {k: v for k, v in os.environ.items() if k not in UNSET_FOR_SDLC}
    8165-    if pinned:
    8166-        env[OWN_SCRIPT_ENV] = "factory"
    8167-    try:
    8168-        done = subprocess.run(
    8169-            [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
    8170-            errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=SDLC_TIMEOUT,
    8171-        )  # fmt: skip
    8172-    except (OSError, subprocess.TimeoutExpired) as e:
    8173-        return 1, None, f"sdlc.py {args[0]} couldn't run: {e}"
    8174-    try:
    8175-        data = json.loads(done.stdout)
    8176-    except ValueError:
    8177-        data = None
    8178-    return done.returncode, data if isinstance(data, dict) else None, done.stdout + done.stderr
    8179-
    32:1620-    pre, said = _preflight(folder, root)
    34:1622-        return {**out, "refusal": f"preflight couldn't be read: {said.strip()[-300:]}"}

### Call 21

Command:
    grep -n "^def cmd_train" -A75 plugins/factory/scripts/landing.py | head -120; grep -n "^def _landing_commit" -A25 plugins/factory/scripts/landing.py
Exit: 0
Output:
    2490-    body = factory._git(tree, "log", "-1", "--format=%B", head) or ""
    2491-    if f"\n{factory.LANDED}: " not in "\n" + body:
    2492-        return None
    2493-    intent = factory._git(tree, "show", f"{head}:{factory.work_rel(tree)}/{name}/intent.md") or ""
    2494-    return head if factory.frontmatter(intent).get("stage") == "shipped" else None
    2495-
    2496-
    2497-def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
    2498-    """A change's branch back at its pre-train commit, `git reset --keep`, its records from the
    2499-    train's attempt (the gate files, its landing round, its steps) checked out into its folder
    2500-    for the caller to record over and amend in: the undo, and why it couldn't."""
    2501-    if factory._rebasing(tree):
    2502-        factory._git(tree, "rebase", "--abort")
    2503-    head = factory._git(tree, "rev-parse", "HEAD") or ""
    2504-    if not mine.get("pre") or head == mine["pre"]:
    2505-        return None, None
    2506-    _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
    2507-    kept = factory._git(tree, "rev-parse", "HEAD") or head
    2508-    done = subprocess.run(
    2509-        ["git", "-C", str(tree), "reset", "-q", "--keep", mine["pre"]],

### Call 22

Command:
    sed -n 2597,2720p plugins/factory/scripts/landing.py
Exit: 0
Output:
        for name, part in given.items():
            tree = Path(next(r["worktree"] for r in picked if r["change"] == name))
            if read_impact(tree / factory.work_rel(tree) / name) != part:
                out[name] = part
        return out, None


    def _change_checkouts(main: Path) -> dict[str, Path]:
        """Each change's checkout by its branch, one mid-rebase included (its HEAD detached, its
        branch read from the rebase's own state, `current_branch()`), which `worktrees()` leaves out."""
        found = {}
        for path in factory._all_checkouts(main):
            branch = factory.current_branch(path)
            if factory.DIR_RE.match(branch):
                found[branch] = path
        return found


    def _train_reading(main: Path, cfg: dict, state: dict) -> int:
        base = state["base"]

### Call 23

Command:
    grep -n "^def _fresh_round" -A25 plugins/factory/scripts/landing.py; grep -n "^def _record_land" -A40 plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    3959-        "limit": load_config(root)[0]["land"]["moves"],
    3960-    }  # fmt: skip
    3961-    train = read_train(root)
    3962-    if train and folder.name in train["order"]:
    3963-        out["moves"] = train["moves"]
    3964-        out["train"] = {"k": train["order"].index(folder.name) + 1, "n": len(train["order"])}
    3965-    if waits:
    3966-        out["waits"] = waits
    3967-    same = old and old["step"] == step and old["round"] == out["round"]
    3968-    now = _utc_now()
    3969-    since = old["since"] if same and old["since"] else now
    3970-    after = None
    3971-    if step in ("stop", "eject") and old:
    3972-        after = old["after"] if old["step"] in ("stop", "eject") else old["step"]
    3973-    path.parent.mkdir(parents=True, exist_ok=True)
    3974-    if old and not same and old["since"] and old["step"] not in ("stop", "eject"):
    3975-        fmt = "%Y-%m-%dT%H:%M:%SZ"
    3976-        took = datetime.strptime(now, fmt) - datetime.strptime(old["since"], fmt)
    3977-        row = {"step": old["step"], "round": old["round"],
    3978-               "seconds": max(0.0, took.total_seconds()), "since": old["since"]}  # fmt: skip

### Call 24

Command:
    tail -30 tests/test_train.py; grep -n "def train_onto" -A15 plugins/factory/scripts/landing.py
Exit: 0
Output:
        out = json.loads(capsys.readouterr().out)
        assert code == 0 and len(ran) == 2, (out, ran)
        assert sorted(r["change"] for r in out["released"]) == [
            "003-held", "004-plain", "005-first"], out["released"]  # fmt: skip
    2350:def train_onto(state: dict, name: str) -> str | None:
    2351-    """What change `name` stacks on: the stacked commit of the live change before it, or, first
    2352-    in the train as it stands, `base_tip` (the base's tip at the start, the last landed change's
    2353-    stacked commit, or the base's tip after a move)."""
    2354-    live = train_live(state)
    2355-    before = live[: live.index(name)] if name in live else []
    2356-    return state["changes"][before[-1]]["stacked"] if before else state["base_tip"]
    2357-
    2358-
    2359-def _stacked(state: dict, name: str) -> bool:
    2360-    """Whether `name` sits where the train wants it: stacked, and on what it should stack on."""
    2361-    mine = state["changes"][name]
    2362-    onto = train_onto(state, name)
    2363-    return bool(mine.get("stacked")) and onto is not None and mine.get("on") == onto
    2364-
    2365-

### Call 25

Command:
    cat >> tests/test_train.py <<'EOF'


    # ---------------------------------------------------------------- one reading asks git once (310)

    # The git calls the plain readings of a driven train of three start, at most: under half the 965
    # the readings started before the memo (310 R2, notes.md's `## Gate time`).
    READING_GIT_BOUND = 480


    def _counted_readings(monkeypatch, calls: list) -> list[tuple[int, int]]:
        """Each plain reading's stretch of `calls` (`git_calls()`), as `(start, end)`: `cmd_train`
        wrapped where the driver reaches it, its steps (`--eject`, `--stop`) left out."""
        spans: list[tuple[int, int]] = []
        real = factory.landing.cmd_train

        def reading(root, **kwargs):
            if kwargs:
                return real(root, **kwargs)
            start = len(calls)
            try:
                return real(root)
            finally:
                spans.append((start, len(calls)))

        monkeypatch.setattr(factory.landing, "cmd_train", reading)
        return spans


    @needs_uv
    def test_a_reading_asks_git_each_question_once(tmp_path, capsys, monkeypatch) -> None:
        """310 R1: at a train of three's first `close`, one more reading asks git each question the
        memo keeps once a checkout: no branch tip, `--git-path`, config at the base or intent at a
        commit read twice."""
        root, _ = _three(tmp_path)
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
        calls = git_calls(monkeypatch)
        code, out = _run(capsys, factory.landing.cmd_train, root)
        assert (code, out["next"]) == (0, "close"), out
        kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
        assert any(c[2] == "rev-parse" for c in kept) and any(c[2] == "show" for c in kept), calls
        twice = sorted({c for c in kept if kept.count(c) > 1})
        assert not twice, f"asked git twice in one reading: {twice}"


    @needs_uv
    def test_a_driven_train_reads_git_within_its_bound(tmp_path, capsys, monkeypatch) -> None:
        """310 R2: the plain readings of a train of three driven to `done` start no more git calls
        than `READING_GIT_BOUND`, under half what they started before the memo."""
        root, _ = _three(tmp_path, check="true")
        _begin(root, capsys)
        calls = git_calls(monkeypatch)
        spans = _counted_readings(monkeypatch, calls)
        readings = drive_train(factory, root, capsys, strict=True)
        assert readings[-1]["next"] == "done", readings[-1]
        counted = sum(end - start for start, end in spans)
        assert counted <= READING_GIT_BOUND, f"{counted} git calls in {len(spans)} readings"


    @needs_uv
    def test_the_memo_changes_no_reading(tmp_path, capsys, monkeypatch) -> None:
        """310 R3: through a train that stacks, gates, bisects and ejects, each reading taken with the
        memo off and again with it on, the state file and every `runs/land-step.md` put back between
        the two, prints the same JSON."""
        root, trees = _three(tmp_path, check="test ! -f bb.txt")
        _begin(root, capsys)
        real, memo = factory.landing.cmd_train, factory.git_memo
        state = _state_file(root)
        steps = [_folder(t) / factory.LAND_STEP for t in trees]
        compared: list[str] = []

        def both(root_, **kwargs):
            if kwargs:
                return real(root_, **kwargs)
            kept = {p: p.read_bytes() if p.exists() else None for p in [state, *steps]}
            monkeypatch.setattr(factory, "git_memo", contextlib.nullcontext)
            capsys.readouterr()
            real(root_)
            off = capsys.readouterr().out
            for p, data in kept.items():
                if data is None:
                    p.unlink(missing_ok=True)
                else:
                    p.write_bytes(data)
            monkeypatch.setattr(factory, "git_memo", memo)
            code = real(root_)
            on = capsys.readouterr().out
            assert json.loads(off) == json.loads(on), (off, on)
            compared.append(json.loads(on)["next"])
            print(on, end="")
            return code

        monkeypatch.setattr(factory.landing, "cmd_train", both)
        drive_train(factory, root, capsys, until=lambda o: bool(o.get("ejected")))
        assert {"stack", "gate", "eject"} <= set(compared), compared
        assert compared.count("gate") >= 3, f"a tip gate, then a bisected prefix or two: {compared}"


    def _a_landed_change(tmp_path: Path) -> tuple[Path, Path]:
        """A repo with one change committed as its landing commits it (`Sdlc-Landed:`, its intent
        shipped) and a train over it under way, its state written as `train --begin` writes it: git
        and the scripts in process alone, no `uv`. Returns the main checkout and the worktree."""
        root = _plain_repo(tmp_path)
        tree, folder = _shipped(root, "reopen")
        _git(tree, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "--amend", "-q", "-m",
             f"ship {tree.name}\n\n{factory.LANDED}: by=auto")  # fmt: skip
        tip = _git(root, "rev-parse", "main")
        mine = {"worktree": str(tree), "pre": None, "on": None, "stacked": None, "stacking": None,
                "landed": None, "ejected": None, "failed": None, "fault": None,
                "rounds_before": 0, "checks_sha": None, "checks": []}  # fmt: skip
        factory.landing.write_train(root, {
            "base": "main", "by": "auto", "order": [tree.name], "changes": {tree.name: mine},
            "base_tip": tip, "expected": tip, "moves": 0, "register_moves": 0, "gates": [],
            "ejections": [], "began": factory._utc_now(),
        })  # fmt: skip
        return root, tree


    @pytest.mark.portable
    def test_the_memo_lives_for_one_reading(tmp_path, capsys, monkeypatch) -> None:
        """310 R4: nothing outlives a reading. A fix amended into the change between two readings is
        the second's `stacked` tip, and once a reading returns the memo is gone, so a `_git` call
        runs git again."""
        root, tree = _a_landed_change(tmp_path)
        code, first = _run(capsys, factory.landing.cmd_train, root)
        assert (code, first["next"]) == (0, "close"), first
        assert factory._GIT_MEMO is None, "the memo outlived its reading"
        (tree / f"{tree.name}.txt").write_text("the change, fixed\n", encoding="utf-8")
        _git(tree, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-a", "--amend",
             "--no-edit")  # fmt: skip
        fixed = _git(tree, "rev-parse", "HEAD")
        assert fixed != first["changes"][tree.name]["stacked"]
        code, second = _run(capsys, factory.landing.cmd_train, root)
        assert second["changes"][tree.name]["stacked"] == fixed, second
        calls = git_calls(monkeypatch)
        for _ in range(2):
            assert factory._git(tree, "rev-parse", f"refs/heads/{tree.name}") == fixed
        assert len(calls) == 2, f"each call outside a reading runs git: {calls}"


    @pytest.mark.portable
    def test_a_git_write_empties_the_memo(tmp_path, monkeypatch) -> None:
        """310 R5: inside one scope a branch tip is read once; a commit made through `_git` (a
        command the memo doesn't know as a read) empties it, so the next read is git's new tip."""
        root = _plain_repo(tmp_path)
        calls = git_calls(monkeypatch)
        with factory.git_memo():
            old = factory._git(root, "rev-parse", "refs/heads/main")
            assert factory._git(root, "rev-parse", "refs/heads/main") == old
            assert len(calls) == 1, f"the second read is the memo's: {calls}"
            assert factory._git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit",
                                "--allow-empty", "-q", "-m", "moved") is not None  # fmt: skip
            new = factory._git(root, "rev-parse", "refs/heads/main")
        assert new and new != old, "the read after the write was the memo's"
        assert new == _git(root, "rev-parse", "main")


    @pytest.mark.portable
    def test_the_memo_keeps_git_z_unstripped(tmp_path, monkeypatch) -> None:
        """310 R6, 246: `_git()` and `_git_z()` are kept under keys of their own, so a listing whose
        first path starts with a space keeps it, read through `_git_z()` after `_git()` asked the
        same, and again from the memo."""
        root = _plain_repo(tmp_path)
        old = _git(root, "rev-parse", "HEAD")
        (root / " lead.txt").write_text("x\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "lead")
        args = ("diff", "--name-only", "-z", old, "HEAD")
        calls = git_calls(monkeypatch)
        with factory.git_memo():
            assert factory._git(root, *args) == "lead.txt\0", "`_git()` strips, as ever"
            assert factory._git_z(root, *args) == [" lead.txt"]
            assert factory._git_z(root, *args) == [" lead.txt"]
        assert len(calls) == 2, f"one call a kind, the second `_git_z()` the memo's: {calls}"
    EOF
    grep -n "^from factory_helpers" tests/test_train.py
Exit: 0
Output:
    29:from factory_helpers import _recorded, said_calls

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); t=p.read_text()
    t=t.replace("from factory_helpers import _recorded, said_calls","from factory_helpers import _recorded, git_calls, said_calls",1)
    p.write_text(t)
    EOF
    rm tests/test_zz_measure310.py; uv run --group dev pytest -q -n 4 tests/test_train.py -k "memo or git_each or within_its_bound" 2>&1 | tail -15
Exit: 0
Output:
            args = ("diff", "--name-only", "-z", old, "HEAD")
            calls = git_calls(monkeypatch)
    >       with factory.git_memo():
                 ^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_train' has no attribute 'git_memo'

    tests/test_train.py:4132: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_memo_lives_for_one_reading - AttributeEr...
    FAILED tests/test_train.py::test_the_memo_changes_no_reading - AttributeError...
    FAILED tests/test_train.py::test_a_reading_asks_git_each_question_once - Attr...
    FAILED tests/test_train.py::test_a_git_write_empties_the_memo - AttributeErro...
    FAILED tests/test_train.py::test_a_driven_train_reads_git_within_its_bound - ...
    FAILED tests/test_train.py::test_the_memo_keeps_git_z_unstripped - AttributeE...
    6 failed in 42.25s

### Call 27

Command:
    uv run --group dev pytest -q -n 0 tests/test_train.py -k "within_its_bound" 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E       AssertionError: 743 git calls in 12 readings
    E       assert 743 <= 480

### Call 28

Command:
    sed -n 1,60p plugins/factory/scripts/factory.py | grep -n "import\|contextmanager"; grep -n "^from contextlib\|^import contextlib" plugins/factory/scripts/factory.py
Exit: 0
Output:
    14:It never imports `sdlc.py`. Installed from the marketplace, each plugin is cached on its own, so
    127:from contextlib import contextmanager, suppress

### Call 29

Command:
    grep -n "factory._git(\|_git(tree\|_git(main\|_git(root" plugins/factory/scripts/landing.py | wc -l; grep -n "def _rebasing\|def current_branch\|def _all_checkouts\|def _base_command\|def _base_check\|def _slot_dir\|def _changed_paths\|def worktrees\|def _base(" -A14 plugins/factory/scripts/factory.py | grep -n "subprocess\|_git\|def " 
Exit: 0
Output:
    20:665-    branch = _git(root, "branch", "--show-current") or ""
    24:669-        where = _git(root, "rev-parse", "--git-path", f"{name}/head-name")
    33:678:def _rebasing(root: Path) -> bool:
    37:682-        where = _git(root, "rev-parse", "--git-path", name)
    46:691:def _all_checkouts(root: Path) -> list[Path]:
    48:693-    out = _git(root, "worktree", "list", "--porcelain") or ""
    54:699-def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    62:1033:def _base(root: Path) -> str | None:
    72:1043-        if isinstance(ref, str) and ref and _git(root, "rev-parse", "--verify", "-q", ref):
    78:1153:def _base_command(root: Path, base: str, key: str) -> str | None:
    83:1158-        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    91:1166:def _base_check(root: Path, base: str) -> str | None:
    96:1171:def _changed_paths(root: Path, base: str) -> list[str]:
    100:1175-    fork = _git(root, "merge-base", base, "HEAD")
    101:1176-    tracked = _git_z(root, "diff", "--name-only", "-z", "--no-renames", fork) if fork else None
    102:1177-    untracked = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard")
    107:1182-def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    112:5052:def _slot_dir(root: Path) -> Path | None:
    113:5053-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    117:5057-def _try_lock(fd: int) -> bool:

### Call 30

Command:
    grep -rn "_train_reading" plugins scripts tests docs AGENTS.md | grep -v "^plugins/factory/scripts/landing.py:2719"
Exit: 0
Output:
    plugins/factory/scripts/factory.py:518:    """One train reading's memo of git's answers (310): opened by `landing._train_reading()`
    plugins/factory/scripts/landing.py:2577:    return _train_reading(main, cfg, state)
    tests/test_modules.py:86:    "_train_reading",
    tests/test_train.py:2179:    """147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit (its own `done()`
    tests/test_train.py:2184:        re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.landing._train_reading))

### Call 31

Command:
    sed -n 60,120p tests/test_modules.py; sed -n 2175,2195p tests/test_train.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_the_train_driver_takes_every_step_a_reading_names() -> None:
        """147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit (its own `done()`
        calls, `_train_gate()`'s and the landing round's, as `land_verdict()` names them), and both
        the shared test driver and the loop (`RUN_STEPS`, a stop in `RUN_STOPS`, or `done`) take
        each; no test file keeps a driver of its own."""
        emitted = set(
            re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.landing._train_reading))
        )
        for steps in (factory.landing._train_gate, factory.landing._train_build):
            emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
        emitted |= {"checks"}  # `checks_clearance()`'s `step`, named through `done()`
        verdicts = inspect.getsource(factory.landing.land_verdict)
        emitted |= set(re.findall(r'out\["next"\](?:, out\["\w+"\])? = \(?\s*"(\w+)"', verdicts))
        emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
        emitted.discard("pass")  # a passing round goes on to the next change, never a step
        assert {"commit", "stack", "gate", "build", "review", "close", "fix", "done"} <= emitted
        assert emitted <= set(factory.landing.TRAIN_STEPS), emitted - set(factory.landing.TRAIN_STEPS)
        assert set(factory.landing.TRAIN_STEPS) <= DRIVER_STEPS

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/landing.py"); t=p.read_text()
    old="def _train_reading(main: Path, cfg: dict, state: dict) -> int:\n    base = state[\"base\"]\n"
    new='''def _train_reading(main: Path, cfg: dict, state: dict) -> int:
        """One plain reading of the train (`_train_steps()`), git's answers kept for it alone
        (`factory.git_memo()`, 310): each fact asked once, nothing kept past its return."""
        with factory.git_memo():
            return _train_steps(main, cfg, state)


    def _train_steps(main: Path, cfg: dict, state: dict) -> int:
        base = state["base"]
    '''
    assert t.count(old)==1; t=t.replace(old,new); p.write_text(t)
    p=Path("tests/test_train.py"); t=p.read_text()
    o="""    \"\"\"147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit"""
    assert o in t; t=t.replace(o,"""    \"\"\"147 R15: `TRAIN_STEPS` lists every `next` a reading (`_train_steps()`) can emit""")
    o="inspect.getsource(factory.landing._train_reading))"
    assert o in t; t=t.replace(o,"inspect.getsource(factory.landing._train_steps))")
    p.write_text(t)
    p=Path("tests/test_modules.py"); t=p.read_text()
    t=t.replace('    "_train_reading",\n','    "_train_reading",\n    "_train_steps",\n',1); p.write_text(t)
    EOF
    grep -n "_train_steps" tests/test_modules.py
Exit: 0
Output:
    87:    "_train_steps",

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/landing.py"); t=p.read_text()
    reps=[
    ("""    try:
            done = subprocess.run(
                ["git", "-C", str(root), "status", "--porcelain", "-z", "--untracked-files=all"],
                capture_output=True, encoding="utf-8", check=True,
            )  # fmt: skip
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None
        entries, found = done.stdout.split("\\0"), []
    ""","""    code, out = factory._git_call(
            root, ("status", "--porcelain", "-z", "--untracked-files=all"), "z"
        )
        if code != 0:
            return None
        entries, found = out.split("\\0"), []
    """),
    ("""    through `_git()`, whose strip takes a leading space. None when git fails.\"\"\"
        try:
            done = subprocess.run(
                ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
            )
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None
        return [f for f in done.stdout.split("\\0") if f]
    ""","""    through `_git()`, whose strip takes a leading space. None when git fails.\"\"\"
        return factory._git_z(root, *args)
    """),
    ("""    done = subprocess.run(
            ["git", "-C", str(root), "diff", "--quiet", a, b, "--", ".",
             f":(exclude){factory.work_rel(root)}"],
            capture_output=True, encoding="utf-8",
        )  # fmt: skip
        return done.returncode == 1
    ""","""    args = ("diff", "--quiet", a, b, "--", ".", f":(exclude){factory.work_rel(root)}")
        return factory._git_call(root, args, "text")[0] == 1
    """),
    ]
    for o,n in reps:
        assert t.count(o)==1,o[:60]; t=t.replace(o,n)
    p.write_text(t)
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    o="""    path, why = sdlc_path()
        if path is None:
            return 1, None, why or ""
        uv = shutil.which("uv")"""
    n="""    path, why = sdlc_path()
        if path is None:
            return 1, None, why or ""
        _git_forget()  # what it runs may move a ref the open memo kept (310)
        uv = shutil.which("uv")"""
    assert t.count(o)==1; t=t.replace(o,n); p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "memo or git_each or within_its_bound or every_step_a_reading" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: asked git twice in one reading: [('-C', '<tmp>/pytest-of-<user>/pytest-3527/popen-gw3/test_a_reading_asks_git_each_q0/host', 'rev-parse', '--path-format=absolute'
    E       assert not [('-C', '<tmp>/pytest-of-<user>/pytest-3527/popen-gw3/test_a_rea.../T/pytest-of-<user>/pytest-3527/popen-gw3/test_a_reading_asks_git_each_q0/host', 'worktree', 'lis
    E       AssertionError: 505 git calls in 12 readings
    E       assert 505 <= 480
    2 failed, 5 passed in 56.28s

### Call 34

Command:
    grep -n "^import\|^from" plugins/factory/scripts/landing.py
Exit: 0
Output:
    37:from __future__ import annotations
    39:import hashlib
    40:import json
    41:import os
    42:import re
    43:import shlex
    44:import subprocess
    45:import sys
    46:import tempfile
    47:import time
    48:from collections.abc import Iterator
    49:from contextlib import ExitStack, contextmanager
    50:from pathlib import Path

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/landing.py"); t=p.read_text()
    # revert the _train_reading/_train_steps split
    o='''def _train_reading(main: Path, cfg: dict, state: dict) -> int:
        """One plain reading of the train (`_train_steps()`), git's answers kept for it alone
        (`factory.git_memo()`, 310): each fact asked once, nothing kept past its return."""
        with factory.git_memo():
            return _train_steps(main, cfg, state)


    def _train_steps(main: Path, cfg: dict, state: dict) -> int:
    '''
    assert o in t; t=t.replace(o,"def _train_reading(main: Path, cfg: dict, state: dict) -> int:\n")
    o='''    writing nothing, but in the loop's own children (`TRAIN_RUN_ENV`)."""
        trees = factory.worktrees(root)
    '''
    n='''    writing nothing, but in the loop's own children (`TRAIN_RUN_ENV`). A plain reading keeps
        git's answers for itself alone (`factory.git_memo()`, 310): each fact asked once, nothing kept
        past its return."""
        if begin or eject or stop or run or cancel:
            return _train_command(root, begin, by, eject, stop, run, cancel, fix, impacts)
        with factory.git_memo():
            return _train_command(root)


    def _train_command(
        root: Path,
        begin: list[str] | None = None,
        by: str | None = None,
        eject: str | None = None,
        stop: bool = False,
        run: bool = False,
        cancel: bool = False,
        fix: list[str] | None = None,
        impacts: list[str] | None = None,
    ) -> int:
        trees = factory.worktrees(root)
    '''
    assert o in t; t=t.replace(o,n); p.write_text(t)
    p=Path("tests/test_train.py"); t=p.read_text()
    t=t.replace("""    \"\"\"147 R15: `TRAIN_STEPS` lists every `next` a reading (`_train_steps()`) can emit""","""    \"\"\"147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit""")
    t=t.replace("inspect.getsource(factory.landing._train_steps))","inspect.getsource(factory.landing._train_reading))")
    p.write_text(t)
    p=Path("tests/test_modules.py"); t=p.read_text()
    t=t.replace('    "_train_steps",\n','    "_train_command",\n',1); p.write_text(t)
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    t=t.replace("""    \"\"\"One train reading's memo of git's answers (310): opened by `landing._train_reading()`
        alone,""","""    \"\"\"One train reading's memo of git's answers (310): opened by `landing.cmd_train()`'s plain
        reading alone,""")
    p.write_text(t)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py |  98 ++++++++++++++++++---
     plugins/factory/scripts/landing.py |  49 ++++++-----
     tests/factory_helpers.py           |  16 ++++
     tests/test_modules.py              |   1 +
     tests/test_train.py                | 176 ++++++++++++++++++++++++++++++++++++-
     5 files changed, 304 insertions(+), 36 deletions(-)

### Call 36

Command:
    cat > tests/test_zz_measure310.py <<'EOF'
    from collections import Counter

    from factory_helpers import git_calls
    from test_train import _begin, _counted_readings, _three, drive_train, factory


    def test_measure(tmp_path, capsys, monkeypatch):
        root, trees = _three(tmp_path, check="true")
        _begin(root, capsys)
        calls = git_calls(monkeypatch)
        spans = _counted_readings(monkeypatch, calls)
        drive_train(factory, root, capsys, strict=True)
        with open("/tmp/310/measure2.txt", "w") as f:
            allc = Counter()
            for s, e in spans:
                f.write(f"--- reading {e - s}\n")
                for k, v in Counter(calls[s:e]).most_common():
                    f.write(f"{v} {factory._git_class(k[2:])} {k[1][-12:]} {' '.join(k[2:])[:90]}\n")
                allc.update(c[2] for c in calls[s:e])
            f.write(f"total {sum(e - s for s, e in spans)} by verb {allc.most_common()}\n")
    EOF
    uv run --group dev pytest -q -n 0 tests/test_zz_measure310.py 2>&1 | tail -1; tail -1 /tmp/310/measure2.txt; grep -c . /tmp/310/measure2.txt; awk '/^--- /{n++} n==6' /tmp/310/measure2.txt | head -70
Exit: 0
Output:
    1 keep easure0/host branch --show-current
    1 keep trees/001-aa branch --show-current
    1 keep trees/002-bb branch --show-current
    1 keep trees/003-cc branch --show-current
    1 keep easure0/host show main:.sdlc/config.toml
    1 keep trees/001-aa rev-parse refs/heads/001-aa
    1 keep trees/001-aa log -1 --format=%B fec3a00ace568ebe14080e79de689cdfca7773fb
    1 keep trees/001-aa show fec3a00ace568ebe14080e79de689cdfca7773fb:.sdlc/work/001-aa/intent.md
    1 keep trees/002-bb rev-parse refs/heads/002-bb
    1 keep trees/002-bb log -1 --format=%B 72c73bdd67e0c6179466e65bb9e8609f3f12c38d
    1 keep trees/002-bb show 72c73bdd67e0c6179466e65bb9e8609f3f12c38d:.sdlc/work/002-bb/intent.md
    1 keep trees/003-cc rev-parse refs/heads/003-cc
    1 keep trees/003-cc log -1 --format=%B b1de1022a58aad0ed38545f417b47427484fcdb0
    1 keep trees/003-cc show b1de1022a58aad0ed38545f417b47427484fcdb0:.sdlc/work/003-cc/intent.md
    1 keep trees/001-aa rev-parse --git-path rebase-merge
    1 keep trees/001-aa rev-parse --git-path rebase-apply
    1 keep trees/002-bb rev-parse --git-path rebase-merge
    1 keep trees/002-bb rev-parse --git-path rebase-apply
    1 keep trees/003-cc rev-parse --git-path rebase-merge
    1 keep trees/003-cc rev-parse --git-path rebase-apply

### Call 37

Command:
    grep -E "^[2-9][0-9]* " /tmp/310/measure2.txt | head; rm tests/test_zz_measure310.py; cat /tmp/310/suite-before.wall; tail -3 /tmp/310/suite-before.log; python3 -c "
    import xml.etree.ElementTree as E
    r=E.parse('/tmp/310/junit-before.xml').getroot()
    cs=list(r.iter('testcase'))
    print('sum',round(sum(float(c.get('time',0)) for c in cs),1),'n',len(cs))
    for c in sorted(cs,key=lambda c:-float(c.get('time',0)))[:15]: print(c.get('time'),c.get('classname'),c.get('name'))
    "
Exit: 0
Output:
    wall 467
    ........................................................................ [ 98%]
    ..................................................................       [100%]
    5076 passed, 30 skipped in 464.44s (0:07:44)
    sum 6483.9 n 5106
    70.993 tests.test_train test_an_ejection_is_recorded_and_amended_in
    58.763 tests.test_train test_train_run_cancels_between_steps
    57.060 tests.test_train test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh
    54.559 tests.test_train test_train_run_stops_at_a_kept_change_and_resumes
    54.520 tests.test_train test_train_run_ejects_a_gate_fault_and_lands_the_rest
    52.703 tests.test_train test_a_train_state_with_one_top_level_fix_still_makes_it
    52.294 tests.test_train test_a_killed_train_run_resumes
    49.662 tests.test_train test_a_kept_landing_change_ejects_only_its_change
    48.761 tests.test_train test_a_train_run_killed_at_its_gate_resumes
    47.961 tests.test_train test_unchanged_checks_run_as_stacked_without_a_stop
    47.577 tests.test_train test_a_move_mid_train_re_stacks_the_rest_and_counts_once
    43.708 tests.test_train test_a_gate_ejected_resolution_is_replayed_on_the_next_stack
    42.872 tests.test_train test_changed_read_only_checks_go_to_the_approver
    42.855 tests.test_train test_failing_acceptance_checks_as_stacked_eject_only_that_change
    42.853 tests.test_train test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change

### Call 38

Command:
    grep " write " /tmp/310/measure2.txt | sort | uniq -c | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    git show c4dd1542^2 --stat 2>/dev/null | head -5; git log --oneline -1 c4dd1542^2; git ls-tree -r --name-only c4dd1542^1 -- .sdlc/work/309-gate-slot-queue/build | head; 
Exit: 0
Output:
    fatal: ambiguous argument 'c4dd1542^2': unknown revision or path not in the working tree.
    Use '--' to separate paths from revisions, like this:
    'git <command> [<revision>...] -- [<file>...]'
    .sdlc/work/309-gate-slot-queue/build/land-1.behaviour.evidence.md
    .sdlc/work/309-gate-slot-queue/build/land-1.evidence.md
    .sdlc/work/309-gate-slot-queue/build/land-1.gate.md
    .sdlc/work/309-gate-slot-queue/build/land-1.md
    .sdlc/work/309-gate-slot-queue/build/round-1.behaviour.evidence.md
    .sdlc/work/309-gate-slot-queue/build/round-1.evidence.md
    .sdlc/work/309-gate-slot-queue/build/round-1.files
    .sdlc/work/309-gate-slot-queue/build/round-1.gate.md
    .sdlc/work/309-gate-slot-queue/build/round-1.md
    .sdlc/work/309-gate-slot-queue/build/round-2.behaviour.evidence.md

### Call 40

Command:
    git show c4dd1542^1:.sdlc/work/309-gate-slot-queue/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 41e4df01375c6f62
    Exit: 0
    Seconds: 388.3
    Waited: 3362.6
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 41

Command:
    git diff > /tmp/310/wip.patch && git apply -R /tmp/310/wip.patch && git status --short && wc -l /tmp/310/wip.patch
Exit: 0
Output:
    ?? .sdlc/work/310-gate-faster/
         436 /tmp/310/wip.patch

### Call 42

Command:
    s=$(date +%s); uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 310 > /tmp/310/round-before.log 2>&1; c=$?; e=$(date +%s); echo "exit $c wall $((e-s))" > /tmp/310/round-before.wall; cat /tmp/310/round-before.wall
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bhzok6ajt. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-310-gate-faster/922bb6e3-ed0a-4fd5-b68e-d314ce34cd57/tasks/bhzok6ajt.output. You

### Call 43

Command:
    for f in records_ledger windows retro_hosts metrics setup_lifecycle update archive readiness upstream retro; do echo "$f $(wc -l < tests/test_$f.py) $(grep -c '^def test_' tests/test_$f.py)"; done; grep -n "^# \|^## \|drift" .sdlc/work/inbox.md | grep -n "2026-11-22-48" ; git log --all --oneline -S"2026-11-22-48" | head -3
Exit: 0
Output:
    records_ledger      244 7
    windows      416 18
    retro_hosts      599 19
    metrics     2222 109
    setup_lifecycle      857 57
    update      595 28
    archive     3073 148
    readiness      411 26
    upstream      492 18
    retro     5941 256
    24:189:## [2026-11-22-48] [idea] Prune the slow and drifted tests
    53830318 Retrospective 2026-12-07
    933d6b7d Close 248-autopilot-runs-its-own-code
    7886ff8c Autopilot runs the code it began with

### Call 44

Command:
    git show 2a9a7d75 -- .sdlc/work/inbox.md 2>/dev/null | grep -A30 "2026-11-22-48" | head -50
Exit: 0
Output:
    (Bash completed with no output)

### Call 45

Command:
    git log --all --format=%h -S"Prune the slow and drifted tests" -- .sdlc/work/inbox.md | tail -1 | xargs -I{} git show {}:.sdlc/work/inbox.md | awk '/2026-11-22-48/{p=1} p{print} /^## /&&p&&!/2026-11-22-48/{exit}' | head -40
Exit: 0
Output:
    ## [2026-11-22-48] [idea] Prune the slow and drifted tests

    The suite takes 2,899 seconds serially (median test 0.2 s), and the gate's round median rose to 261.5 seconds. Candidates to merge, rewrite, move or delete:
    - Slow: the `test_train` tests at 28 to 35 seconds each, every one over 100× the median: `test_an_ejection_is_recorded_and_amended_in` (35 s), `test_train_run_stops_at_a_kept_change_and_resumes` (32.6 s), `test_train_run_ejects_a_gate_fault
    - Drifted, where the code they load changed since:
      - `tests/test_records_ledger.py` (last 199, 21 later changes);
      - `tests/test_windows.py` (214, 14);
      - `tests/test_retro_hosts.py` (208, 12);
      - `tests/test_metrics.py` (216, 11);
      - `tests/test_setup_lifecycle.py` and `tests/test_update.py` (213, 11);
      - `tests/test_archive.py` (209, 10);
      - `tests/test_readiness.py` and `tests/test_upstream.py` (214, 8);
      - `tests/test_retro.py` (216, 7).

    Look at each again in one change, whose review decides.
    Theme: tests
    Raised by the retrospective of 2026-11-22.

    ## [2026-11-22-49] [idea] Pay down the docs nits

### Call 46

Command:
    for t in test_an_ejection_is_recorded_and_amended_in test_train_run_stops_at_a_kept_change_and_resumes test_train_run_ejects_a_gate_fault_and_lands_the_rest test_failing_acceptance_checks_as_stacked_eject_only_that_change test_a_train_run_killed_at_its_gate_resumes test_unchanged_checks_run_as_stacked_without_a_stop; do grep -n "def $t" tests/test_train.py; done
Exit: 0
Output:
    3138:def test_an_ejection_is_recorded_and_amended_in(tmp_path, capsys) -> None:
    2533:def test_train_run_stops_at_a_kept_change_and_resumes(tmp_path, capsys, monkeypatch) -> None:
    2650:def test_train_run_ejects_a_gate_fault_and_lands_the_rest(tmp_path, capsys, monkeypatch) -> None:
    884:def test_failing_acceptance_checks_as_stacked_eject_only_that_change(tmp_path, capsys) -> None:
    3101:def test_a_train_run_killed_at_its_gate_resumes(tmp_path, capsys) -> None:
    3444:def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:

### Call 47

Command:
    sed -n 3020,3230p tests/test_train.py
Exit: 0
Output:
    def test_a_stopped_trains_rows_name_it(tmp_path, capsys) -> None:
        """180 R4: a stopped train leaves a `stop` row in each committed change's commit, each naming
        the train by its `began`, 174's three keys first and `train` last."""
        root, trees = _three(tmp_path)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, until=lambda o: o["next"] == "close")
        moved = [n for n, c in readings[-1]["changes"].items() if c.get("pre")]
        assert len(moved) >= 2, readings[-1]
        began = factory.read_train(root)["began"]
        code, out = _run(capsys, factory.landing.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped" and out["problems"] == [], out
        for tree in (t for t in trees if t.name in moved):
            shown = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/runs/ejections.jsonl")
            rows = [json.loads(x) for x in shown.splitlines()]
            assert [(r["cause"], r["train"]) for r in rows] == [("stop", began)], rows
            assert list(rows[0]) == ["at", "land", "cause", "train"], rows


    @needs_uv
    def test_an_ejection_that_cant_be_recorded_still_ejects(tmp_path, capsys) -> None:

### Call 48

Command:
    for i in $(seq 100); do test -s /tmp/310/round-before.wall && break; sleep 6; done; cat /tmp/310/round-before.wall; tail -5 /tmp/310/round-before.log; grep -E "passed|failed" /tmp/310/round-before.log | tail -2
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bvtdhr4v4). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-310-gate-faster/922bb6e3-ed0a-4f

### Call 49

Command:
    cat /tmp/310/round-before.wall 2>/dev/null; grep -E "passed|failed" /tmp/310/round-before.log | tail -2
Exit: 0
Output:
    All checks passed!

### Call 50

Command:
    cat /tmp/310/round-before.wall 2>/dev/null; tail -c 600 /tmp/310/round-before.log; grep -nE "passed|waiting|slot" /tmp/310/round-before.log | head
Exit: 0
Output:
    .................. [ 88%]
    ........................................................................ [ 90%]
    ........................................................................ [ 91%]
    ........................................................................ [ 93%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    ..............1:310-gate-faster: waiting for a gate slot (1 of 1 in use)
    2:310-gate-faster: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    3:All checks passed!

### Call 51

Command:
    for i in $(seq 90); do test -s /tmp/310/round-before.wall && break; sleep 5; done; cat /tmp/310/round-before.wall; grep -nE "passed|waited|slot" /tmp/310/round-before.log | tail -4
Exit: 0
Output:
    exit 0 wall 837
    3:All checks passed!
    79:5076 passed, 30 skipped in 555.91s (0:09:15)
    127:✔ Validation passed
    167:✔ Validation passed

### Call 52

Command:
    git status --short && git apply /tmp/310/wip.patch && git diff --stat
Exit: 0
Output:
    ?? .sdlc/work/310-gate-faster/
     plugins/factory/scripts/factory.py |  98 ++++++++++++++++++---
     plugins/factory/scripts/landing.py |  49 ++++++-----
     tests/factory_helpers.py           |  16 ++++
     tests/test_modules.py              |   1 +
     tests/test_train.py                | 176 ++++++++++++++++++++++++++++++++++++-
     5 files changed, 304 insertions(+), 36 deletions(-)

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); t=p.read_text()
    o="""# The git calls the plain readings of a driven train of three start, at most: under half the 965
    # the readings started before the memo (310 R2, notes.md's `## Gate time`).
    READING_GIT_BOUND = 480"""
    n="""# The git calls the plain readings of a driven train of three start, at most: under half the 743
    # the same readings started before the memo (310 R2, notes.md's `## Gate time`).
    READING_GIT_BOUND = 370"""
    assert o in t; p.write_text(t.replace(o,n))
    EOF
    uv run --group dev pytest -q -n 8 --durations=0 tests/test_train.py -k "memo or git_each or within_its_bound or every_step_a_reading or test_an_ejection_is_recorded_and_amended_in or test_train_run_stops_at_a_kept_change_and_resumes or test_train_run_ejects_a_gate_fault_and_lands_the_rest or test_failing_acceptance_checks_as_stacked_eject_only_that_change or test_a_train_run_killed_at_its_gate_resumes or test_unchanged_checks_run_as_stacked_without_a_stop" 2>&1 | grep -E "call|passed|failed|^E " | head -30
Exit: 0
Output:
    75.12s call     tests/test_train.py::test_an_ejection_is_recorded_and_amended_in
    67.36s call     tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    66.01s call     tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
    58.67s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    58.55s call     tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes
    50.68s call     tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    50.34s call     tests/test_train.py::test_the_memo_changes_no_reading
    34.62s call     tests/test_train.py::test_a_driven_train_reads_git_within_its_bound
    31.28s call     tests/test_train.py::test_a_reading_asks_git_each_question_once
    1.47s call     tests/test_train.py::test_the_memo_lives_for_one_reading
    0.21s call     tests/test_train.py::test_the_memo_keeps_git_z_unstripped
    0.19s call     tests/test_train.py::test_a_git_write_empties_the_memo
    0.03s call     tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names
    13 passed in 88.39s (0:01:28)

### Call 54

Command:
    cat > /tmp/310/conftest_prof.py <<'EOF'
    import subprocess, time, collections, atexit
    real = subprocess.run
    stats = collections.defaultdict(lambda: [0, 0.0])
    def run(argv, *a, **k):
        t = time.monotonic()
        try:
            return real(argv, *a, **k)
        finally:
            key = "?"
            if isinstance(argv, (list, tuple)) and argv:
                a0 = str(argv[0]).rsplit("/", 1)[-1]
                if a0 == "git":
                    key = "git " + next((x for x in argv[1:] if not str(x).startswith("-") and "/" not in str(x)), "")
                elif a0 == "uv" or "python" in a0:
                    key = a0 + " " + " ".join(str(x).rsplit("/",1)[-1] for x in argv[1:6])
                else:
                    key = a0
            s = stats[key]; s[0] += 1; s[1] += time.monotonic() - t
    subprocess.run = run
    @atexit.register
    def dump():
        with open("/tmp/310/prof.txt", "w") as f:
            for k, (n, t) in sorted(stats.items(), key=lambda kv: -kv[1][1])[:25]:
                f.write(f"{t:7.2f}s {n:5d} {k}\n")
    EOF
    PYTHONPATH=/tmp/310 uv run --group dev python -c "
    import conftest_prof, pytest, sys
    sys.exit(pytest.main(['-q','-n','0','-p','no:cacheprovider','--durations=0','tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change']))" 2>&1 | grep -E "call|setup|passed"; cat /tmp/310/prof.txt
Exit: 0
Output:
       4.23s   258 git show
       3.59s     2 uv run --quiet --script sdlc.py close
       2.04s     3 uv run --quiet --script sdlc.py ship
       1.78s     3 uv run --quiet --script sdlc.py new
       1.22s     3 uv run --quiet --script sdlc.py config
       1.10s     2 uv run --quiet --script sdlc.py accept
       1.04s    65 git ls-files
       0.92s    56 git diff
       0.89s    65 git branch
       0.85s    53 git merge-base
       0.76s    44 git log
       0.76s    46 git worktree
       0.51s     7 git rebase
       0.46s    10 git commit
       0.22s    10 git add
       0.20s    10 git status
       0.06s     1 git reset
       0.02s     1 git init
       0.02s     1 git checkout
       0.02s     2 sh

### Call 55

Command:
    cat > /tmp/310/conftest_prof2.py <<'EOF'
    import subprocess, collections, atexit, traceback
    real = subprocess.run
    stats = collections.Counter()
    def run(argv, *a, **k):
        if isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
            st = traceback.extract_stack(limit=12)[:-1]
            fr = [f"{f.name}" for f in st if "factory" in f.filename or "landing" in f.filename]
            fr = [x for x in fr if x not in ("_git", "_git_call", "_git_z", "run")]
            verb = argv[3] if len(argv) > 3 else "?"
            stats[(verb, " < ".join(reversed(fr[-3:])))] += 1
        return real(argv, *a, **k)
    subprocess.run = run
    @atexit.register
    def dump():
        with open("/tmp/310/prof2.txt", "w") as f:
            for k, n in stats.most_common(30):
                f.write(f"{n:5d} {k[0]} {k[1]}\n")
    EOF
    PYTHONPATH=/tmp/310 uv run --group dev python -c "
    import conftest_prof2, pytest, sys
    sys.exit(pytest.main(['-q','-n','0','-p','no:cacheprovider','tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change']))" 2>&1 | tail -1; cat /tmp/310/prof2.txt
Exit: 0
Output:
       25 rev-parse _base < _base_factory < _ui
       25 show _base_factory < _ui < load_config
       25 rev-parse _base < _base_factory < _gate_jobs
       25 show _base_factory < _gate_jobs < load_config
       25 rev-parse _base < _base_factory < _park
       25 show _base_factory < _park < load_config
       25 rev-parse _base < _base_factory < load_config
       21 diff _changed_paths < depth < _rounds_at_depth
       21 ls-files _changed_paths < depth < _rounds_at_depth
       18 show _docs_at < reviewed_docs < _rounds_at_depth
       18 merge-base _changed_paths < depth < _rounds_at_depth
       16 worktree worktrees < _train_command < cmd_train
       16 rev-parse _slot_dir < run_lock < train_running
       15 rev-parse _slot_dir < vouched_text < vouched
       14 rev-parse _slot_dir < train_path < write_train
       14 show _base_command < _base_check < _ungated
       13 show _base_factory < load_config < _record_land
       10 show _review_list < _sensitive < _rounds_at_depth
       10 rev-parse _base < depth < _rounds_at_depth
       10 show _review_list < _sensitive < depth

### Call 56

Command:
    grep -n "^def load_config" -A60 plugins/factory/scripts/factory.py | head -80; grep -n "^def _base_factory" -A25 plugins/factory/scripts/factory.py; grep -n "_base_factory(" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    788-    it. Each bad entry is a warning that leaves the role's rule (`model_for()`)."""
    789-    if not isinstance(table, dict):
    790-        return {}, ["models must be a table of role = model"]
    791-    out, warnings = {}, []
    792-    for role, model in table.items():
    793-        if role not in ROLES:
    794-            warnings.append(f"unknown role {role!r} in models: one of {', '.join(ROLES)}")
    795-        elif not isinstance(model, str):
    796-            warnings.append(f"models.{role} must be a model name")
    797-        else:
    798-            out[role] = model
    plugins/factory/scripts/factory.py:725:    base_models = _base_factory(root).get("models", {})
    plugins/factory/scripts/factory.py:760:    if "park" in data and data.get("park") != _base_factory(root).get("park"):
    plugins/factory/scripts/factory.py:773:def _base_factory(root: Path) -> dict:
    plugins/factory/scripts/factory.py:805:    mode = _base_factory(root).get("mode", DEFAULTS["mode"])
    plugins/factory/scripts/factory.py:819:    table = _base_factory(root).get("land", {})
    plugins/factory/scripts/factory.py:842:    jobs = _base_factory(root).get("gate_jobs", DEFAULTS["gate_jobs"])
    plugins/factory/scripts/factory.py:857:    return _ui_table(_base_factory(root).get("ui", {}))
    plugins/factory/scripts/autopilot.py:174:    table = factory._base_factory(root).get("autopilot", {})
    plugins/factory/scripts/parking.py:71:    table = factory._base_factory(root).get("park", {})

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    o='''def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
        """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
        never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
        that is the file's text, read in place of this checkout's (`_run_fields()`)."""
        light = DEFAULTS["light"]
    '''
    n='''def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
        """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
        never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
        that is the file's text, read in place of this checkout's (`_run_fields()`). The base
        branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
        with git_memo():
            return _load_config(root, text)


    def _load_config(root: Path, text: str | None) -> tuple[dict, list[str]]:
        light = DEFAULTS["light"]
    '''
    assert t.count(o)==1; t=t.replace(o,n)
    t=t.replace("""    \"\"\"One train reading's memo of git's answers (310): opened by `landing.cmd_train()`'s plain
        reading alone, emptied on its way out,""","""    \"\"\"One train reading's memo of git's answers (310): opened by `landing.cmd_train()`'s plain
        reading, and by one `load_config()` call, emptied on its way out,""")
    p.write_text(t)
    EOF
    grep -n "opened by" -A4 plugins/factory/scripts/factory.py | head -6
    PYTHONPATH=/tmp/310 uv run --group dev python -c "
    import conftest_prof, pytest, sys
    sys.exit(pytest.main(['-q','-n','0','-p','no:cacheprovider','--durations=0','tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change']))" 2>&1 | grep -E "call|passed|failed"; head -8 /tmp/310/prof.txt
Exit: 0
Output:
    518:    """One train reading's memo of git's answers (310): opened by `landing.cmd_train()`'s plain
    519-    reading, and by one `load_config()` call, emptied on its way out, an exception included, so nothing outlives the reading. Opened
    520-    again inside one already open, it is the same memo."""
    521-    global _GIT_MEMO
    522-    if _GIT_MEMO is not None:
    45.81s call     tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    1 passed in 46.93s
      11.80s     7 uv run --quiet --script sdlc.py preflight
       5.02s   297 git rev-parse
       4.59s     2 uv run --quiet --script sdlc.py close
       4.44s     3 uv run --quiet --script sdlc.py ship
       3.66s     3 uv run --quiet --script sdlc.py new
       2.73s   133 git show
       2.71s     3 uv run --quiet --script sdlc.py config
       2.02s     2 uv run --quiet --script sdlc.py accept

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    o="""    \"\"\"One train reading's memo of git's answers (310): opened by `landing.cmd_train()`'s plain
        reading, and by one `load_config()` call, emptied on its way out, an exception included, so nothing outlives the reading. Opened
        again inside one already open, it is the same memo.\"\"\""""
    n="""    \"\"\"A memo of git's answers for one question's span (310): opened by `landing.cmd_train()`'s
        plain reading and by one `load_config()` call, emptied on its way out, an exception included,
        so nothing outlives the call that opened it. Opened again inside one already open, it is the
        same memo.\"\"\""""
    assert o in t; p.write_text(t.replace(o,n))
    EOF
    sed -n 884,960p tests/test_train.py
Exit: 0
Output:
        steps = [(r["next"], r.get("change")) for r in readings]
        assert steps.count(("mend", trees[1].name)) == 1, "mended once"
        assert steps.count(("reask", trees[1].name)) == 1, "asked afresh once, then a stop"
        assert steps.index(("reask", trees[1].name)) < steps.index(("eject", trees[1].name))
        assert "/sdlc:ship" in last["ejected"][0]["reason"], last["ejected"]
        assert ("eject", trees[1].name) in steps
        mended = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/{factory.MENDED.as_posix()}")
        assert mended.split("\n")[0] == "behaviour land-1"
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 2


    def _conflicting(
        tmp_path: Path, check: str | None = "true", tier2: bool = False, extra: dict | None = None
    ) -> tuple[Path, list[Path]]:
        """Two ready changes that edit README's first line: stacking the second conflicts. `extra` is
        more the second writes, which merges without a conflict."""
        root = _repo(tmp_path, check)
        first = _ready(root, "first", {"README.md": "first's one\ntwo\nthree\n"})
        second = _ready(
            root,

### Call 59

Command:
    grep -n "^def cmd_new" -A12 scripts/sdlc.py | head -16; grep -n "_ready(" tests/*.py | wc -l; grep -ln "_ready\b\|import.*_ready" tests/*.py
Exit: 0
Output:
    2241-    root: Path,
    2242-    given_slug: str,
    2243-    tier: int,
    2244-    title: str | None,
    2245-    worktree: bool = False,
    2246-    base: str | None = None,
    2247-) -> int:
    2248-    home = main_root(root)
    2249-    slug = slugify(given_slug)
    2250-    if not slug:
    2251-        print(f"⚠  {given_slug!r} doesn't reduce to a usable slug", file=sys.stderr)
    2252-        return 1
         142
    tests/test_factory_decisions.py
    tests/test_modules.py
    tests/test_readiness.py
    tests/test_land.py
    tests/test_factory_gate.py
    tests/test_sdlc.py
    tests/test_train.py

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); t=p.read_text()
    o='''    """A change made by `sdlc.py new`, built (each path in `edit` written, each in `gone`
        deleted), at `stage: test` with the approver's READY and a minor impact, one build round every
        reviewer passed, as a factory run leaves one. Returns its worktree."""
        code, _, said = factory._sdlc(["new", slug, "--tier", str(tier), "--worktree"], root)
        assert code == 0, said
    '''
    n='''    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
        `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
        test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
        factory run leaves one. Returns its worktree."""
        assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    '''
    assert o in t; p.write_text(t.replace(o,n))
    EOF
    uv run --group dev pytest -q -n 0 --durations=3 tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before 2>&1 | grep -E "call|passed|failed|^E "
Exit: 0
Output:
    38.93s call     tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    22.21s call     tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before
    2 passed in 65.39s (0:01:05)

### Call 61

Command:
    uptime; ps -Ao pcpu,comm -r | head -8
Exit: 0
Output:
     8:45  up 15 days, 20:36, 2 users, load averages: 115.87 80.99 61.36
     %CPU COMM
     28.8 <home>/.cache/uv/environments-v2/sdlc-83bbd59c8700e8d3/bin/python
     27.0 <home>/.cache/uv/environments-v2/sdlc-37e46f307de2b8e8/bin/python
     21.0 <path-to-clone>/.claude/worktrees/311-kept-change-back-to-factory/.venv/bin/python
     20.1 <home>/projects-<term>/<term>-data-platform/.venv/bin/python
     19.0 <home>/.cache/uv/environments-v2/sdlc-a613c2210001c895/bin/python
     16.2 <home>/projects-<term>/<term>-data-platform/.venv/bin/python
     16.0 <home>/.cache/uv/environments-v2/sdlc-37e46f307de2b8e8/bin/python

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); t=p.read_text()
    o_start='''    """174 R4: `--eject` and `--stop` each append one row to `runs/ejections.jsonl` in each change
        they put back, its landing round and cause, amended into the change's commit; no row of
        `costs.jsonl` is rewritten."""
        (tmp_path / "eject").mkdir()
        root, trees = _three(tmp_path / "eject", check="test ! -f bb.txt")'''
    n_start='''    """174 R4: `--eject` appends one row to `runs/ejections.jsonl` in the change it puts back, its
        landing round and cause, amended into the change's commit; no row of `costs.jsonl` is
        rewritten. `--stop`'s rows: `test_a_stopped_trains_rows_name_it`."""
        root, trees = _three(tmp_path, check="test ! -f bb.txt")'''
    assert o_start in t; t=t.replace(o_start,n_start)
    o_stop='''    assert _git(tree, "show", f"HEAD:{rel}/runs/costs.jsonl") + "\\n" == costs, "never rewritten"

        (tmp_path / "stop").mkdir()
        root, trees = _three(tmp_path / "stop")
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, until=lambda o: o["next"] == "close")
        moved = [n for n, c in readings[-1]["changes"].items() if c.get("pre")]
        assert moved, readings[-1]
        code, out = _run(capsys, factory.landing.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped", out
        for tree in trees:
            rel = f".sdlc/work/{tree.name}"
            found = subprocess.run(
                ["git", "-C", str(tree), "show", f"HEAD:{rel}/runs/ejections.jsonl"],
                capture_output=True,
                encoding="utf-8",
            ).stdout
            if tree.name not in moved:
                assert not found, "a change the train never moved has nothing to record"
                continue
            rows = [json.loads(x) for x in found.splitlines()]
            # Nit 2026-11-19-38: a stop's row has the eject's keys, its time and the landing round
            # the change had reached, which its commit still holds.
            land = factory.land_round(_folder(tree))
            assert [(r["land"], r["cause"]) for r in rows] == [(land, "stop")], (tree.name, rows)
            assert re.fullmatch(r"\\d{4}-\\d\\d-\\d\\dT\\d\\d:\\d\\d:\\d\\dZ", rows[0]["at"]), rows
    '''
    assert o_stop in t, "stop"
    t=t.replace(o_stop,'''    assert _git(tree, "show", f"HEAD:{rel}/runs/costs.jsonl") + "\\n" == costs, "never rewritten"
    ''')
    o_rows='''    """180 R4: a stopped train leaves a `stop` row in each committed change's commit, each naming
        the train by its `began`, 174's three keys first and `train` last."""
        root, trees = _three(tmp_path)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, until=lambda o: o["next"] == "close")
        moved = [n for n, c in readings[-1]["changes"].items() if c.get("pre")]
        assert len(moved) >= 2, readings[-1]
        began = factory.read_train(root)["began"]
        code, out = _run(capsys, factory.landing.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped" and out["problems"] == [], out
        for tree in (t for t in trees if t.name in moved):
            shown = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/runs/ejections.jsonl")
            rows = [json.loads(x) for x in shown.splitlines()]
            assert [(r["cause"], r["train"]) for r in rows] == [("stop", began)], rows
            assert list(rows[0]) == ["at", "land", "cause", "train"], rows
    '''
    n_rows='''    """180 R4, 174 R4: a stopped train leaves one `stop` row in each committed change's commit,
        each naming the train by its `began`, 174's three keys first (its time, and the landing round
        the change had reached, which its commit still holds: nit 2026-11-19-38) and `train` last; a
        change the train never moved records nothing."""
        root, trees = _three(tmp_path)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, until=lambda o: o["next"] == "close")
        moved = [n for n, c in readings[-1]["changes"].items() if c.get("pre")]
        assert len(moved) >= 2, readings[-1]
        began = factory.read_train(root)["began"]
        code, out = _run(capsys, factory.landing.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped" and out["problems"] == [], out
        for tree in trees:
            found = subprocess.run(
                ["git", "-C", str(tree), "show", f"HEAD:.sdlc/work/{tree.name}/runs/ejections.jsonl"],
                capture_output=True,
                encoding="utf-8",
            ).stdout
            if tree.name not in moved:
                assert not found, "a change the train never moved has nothing to record"
                continue
            rows = [json.loads(x) for x in found.splitlines()]
            assert [(r["cause"], r["train"]) for r in rows] == [("stop", began)], rows
            assert list(rows[0]) == ["at", "land", "cause", "train"], rows
            assert rows[0]["land"] == factory.land_round(_folder(tree)), (tree.name, rows)
            assert re.fullmatch(r"\\d{4}-\\d\\d-\\d\\dT\\d\\d:\\d\\d:\\d\\dZ", rows[0]["at"]), rows
    '''
    assert o_rows in t, "rows"; t=t.replace(o_rows,n_rows)
    # killed at its gate: two changes
    o_k='''    root, trees = _three(tmp_path, check=f'"{py}" "{script.as_posix()}" "{flag.as_posix()}"')
        _begin(root, capsys)
        loop = subprocess.Popen('''
    n_k='''    # Two changes are enough for "no `Close` carries another's folder" (310).
        root = _repo(tmp_path, check=f'"{py}" "{script.as_posix()}" "{flag.as_posix()}"')
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\\n"}) for slug in ("aa", "bb")]
        _begin(root, capsys)
        loop = subprocess.Popen('''
    assert o_k in t, "k"; t=t.replace(o_k,n_k)
    p.write_text(t)
    EOF
    grep -n "    \"\"\"A \`train --run\` started with \`popen\`" -A4 tests/test_train.py
Exit: 0
Output:
    3056:    """A `train --run` started with `popen`, killed by `kill(proc)` while the host's check blocks
    3057-    at the tip's gate, then run again: the second run gates afresh and ends `done`, each change
    3058-    closed once, and no `Close` commit carries another change's folder. The behaviour checks the
    3059-    stacked changes owe are written as the agent would reply, so no agent starts."""
    3060-    script, flag = tmp_path / "gate.py", tmp_path / "blocked"

### Call 63

Command:
    sed -n 2470,2720p tests/test_train.py
Exit: 0
Output:
            assert "a train is under way" in out["refusals"][0], "past the lock, to its own check"
            code, out = _run(capsys, factory.landing.cmd_train, root, stop=True)
            assert code == 0 and out["state"] == "stopped", out
        with factory.landing.run_lock(root) as held:
            assert held, "let go when its holder ended"


    @needs_uv
    def test_train_run_cancels_between_steps(tmp_path, capsys, monkeypatch) -> None:
        """147 R7: `--cancel` with no loop running refuses; a cancel asked while change two's review
        runs lets that step finish, then the loop exits `cancel`, removes the file and leaves the
        train under way; a rerun lands the batch."""
        root, trees = _three(tmp_path, check="true")
        code, out = _run(capsys, factory.landing.cmd_train, root, cancel=True)
        assert code == 1 and "no train --run is under way" in out["refusals"][0], out
        cancel = [sys.executable, str(SCRIPT), "train", "--cancel"]
        calls = fake_claude(
            tmp_path,
            monkeypatch,
            {

### Call 64

Command:
    grep -n "def test_unchanged_checks_run_as_stacked_without_a_stop" -B30 -A40 tests/test_train.py
Exit: 0
Output:
    3452-    assert out["landed"] == [t.name for t in trees], out
    3453-    accepts = [r for r in readings if r["next"] == "accept"]
    3454-    assert [r["change"] for r in accepts] == [t.name for t in trees], readings
    3455-    assert all(r["checks"] == {"clear": True, "why": "as approved"} for r in accepts), accepts
    3456-    for tree in trees:
    3457-        own = _closes(root)[tree.name]
    3458-        record = _git(root, "show", f"{own}:.sdlc/work/{tree.name}/build/land-accept.md")
    3459-        builds = re.findall(r"^Build: (\w+)$", record, re.M)
    3460-        assert record.startswith("ACCEPT: PASS") and len(builds) == 2, record
    3461-        assert builds[0] != builds[1], "run again on the stacked commit"
    3462-
    3463-
    3464-@needs_uv
    3465-def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    3466-    """185 R3: a check that passes alone and fails once stacked: the loop runs it, reads the train
    3467-    again, and stops at the reading's ejection with cause `review`, which pauses; never a failed
    3468-    command's stop, and the loop ejects nothing itself."""
    3469-    root, trees = _three(tmp_path, check="true")
    3470-    _checks(trees[1], ("No aa.txt", "test ! -f aa.txt"))
    3471-    fake_claude(tmp_path, monkeypatch)

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); t=p.read_text()
    def rep(o,n):
        global t
        assert t.count(o)==1,o[:80]; t=t.replace(o,n)
    rep('''def _three(tmp_path: Path, check: str | None = None) -> tuple[Path, list[Path]]:
        """A host with three ready changes, each editing a file of its own."""
        root = _repo(tmp_path, check)
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\\n"}) for slug in ("aa", "bb", "cc")]
        return root, trees
    ''','''def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
        """A host with three ready changes (or the first `n`), each editing a file of its own."""
        root = _repo(tmp_path, check)
        slugs = ("aa", "bb", "cc")[:n]
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\\n"}) for slug in slugs]
        return root, trees
    ''')
    # acceptance
    rep('''    """R8: change 2's acceptance check passes on its own but fails once stacked on change 1
        (whose file it forbids): the check runs again on its stacked commit, and 2 alone is ejected,
        with the check's record named; 1 and 3 land."""
        root, trees = _three(tmp_path, check="true")''','''    """R8: change 2's acceptance check passes on its own but fails once stacked on change 1
        (whose file it forbids): the check runs again on its stacked commit, and 2 alone is ejected,
        with the check's record named; 1 lands. (A change after the ejected one re-stacks and lands:
        `test_a_kept_landing_change_ejects_only_its_change`, 310.)"""
        root, trees = _three(tmp_path, check="true", n=2)''')
    rep('''    assert last["next"] == "done", last
        assert last["landed"] == [trees[0].name, trees[2].name]
        assert [e["change"] for e in last["ejected"]] == [trees[1].name]
        assert "acceptance checks failed" in last["ejected"][0]["reason"], last["ejected"]''','''    assert last["next"] == "done", last
        assert last["landed"] == [trees[0].name]
        assert [e["change"] for e in last["ejected"]] == [trees[1].name]
        assert "acceptance checks failed" in last["ejected"][0]["reason"], last["ejected"]''')
    rep('''    assert record.startswith("ACCEPT: FAIL") and record.count("## Attempt") == 2, record
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 2
    ''','''    assert record.startswith("ACCEPT: FAIL") and record.count("## Attempt") == 2, record
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 1
    ''')
    # kept change
    rep('''    `runs/land-step.md`; two is still at its stacked commit, and nothing is closed. Then it
        resumes."""
        root, trees = _three(tmp_path, check="true")''','''    `runs/land-step.md`; two is still at its stacked commit, and nothing is closed. Then it
        resumes. Two changes (310): one after the ejected one is `test_a_kept_landing_change_ejects_
        only_its_change`'s."""
        root, trees = _three(tmp_path, check="true", n=2)''')
    rep('''    # 147 R5, R16: the person's `train --eject <two>` keeps the cause, then `train --run` lands
        # one and three, its exit listing two's ejection with that cause.
        code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=trees[1].name)
        assert code == 0 and ejected["cause"] == "review", ejected
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[0].name, trees[2].name]''','''    # 147 R5, R16: the person's `train --eject <two>` keeps the cause, then `train --run` lands
        # one, its exit listing two's ejection with that cause.
        code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=trees[1].name)
        assert code == 0 and ejected["cause"] == "review", ejected
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[0].name]''')
    # gate fault
    rep('''    """147 R5: a check that fails whenever change two's file exists: one `train --run` ends
        `done` with one and three landed; two is back at its pre-train commit, its committed
        `runs/land-step.md` says `eject` and names its gate file, and the exit JSON lists it under
        `ejected` with cause `gate` and the undo `--eject` printed."""
        root, trees = _three(tmp_path, check="test ! -f bb.txt")''','''    """147 R5: a check that fails whenever change two's file exists: one `train --run` ends
        `done` with one landed; two is back at its pre-train commit, its committed
        `runs/land-step.md` says `eject` and names its gate file, and the exit JSON lists it under
        `ejected` with cause `gate` and the undo `--eject` printed. Two changes (310): a third,
        re-stacked and landed past the fault, is `test_an_ejection_is_recorded_and_amended_in`'s."""
        root, trees = _three(tmp_path, check="test ! -f bb.txt", n=2)''')
    rep('''    assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[0].name, trees[2].name]
        [ejected] = out["ejected"]''','''    assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[0].name]
        [ejected] = out["ejected"]''')
    p.write_text(t)
    EOF
    grep -n "test_a_kept_landing_change_ejects_only_its_change" -A16 tests/test_train.py | grep -n "landed\|_three" 
Exit: 0
Output:
    3:843-    root, trees = _three(tmp_path, check="true")
    12:852-    assert last["landed"] == [trees[0].name, trees[2].name]
    20:890-    root, trees = _three(tmp_path, check="true", n=2)
    29:899-    assert last["landed"] == [trees[0].name]

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); t=p.read_text()
    def rep(o,n):
        global t
        assert t.count(o)==1,o[:80]; t=t.replace(o,n)
    rep('''    resumes. Two changes (310): one after the ejected one is `test_a_kept_landing_change_ejects_
        only_its_change`'s."""''','''    resumes. Two changes (310): a change after the ejected one is
        `test_a_kept_landing_change_ejects_only_its_change`'s."""''')
    rep('''    readings = drive_train(factory, root, capsys)
        assert [e["change"] for e in readings[-1]["ejected"]] == [tree.name]
        assert _git(tree, "status", "--porcelain") == "", "the record is in its commit"''','''    readings = drive_train(factory, root, capsys)
        assert [e["change"] for e in readings[-1]["ejected"]] == [tree.name]
        assert readings[-1]["landed"] == [trees[0].name, trees[2].name], "the rest re-stack and land"
        assert _git(tree, "status", "--porcelain") == "", "the record is in its commit"''')
    p.write_text(t)
    EOF
    uv run --group dev ruff check tests/test_train.py tests/factory_helpers.py plugins/factory/scripts && uv run --group dev ruff format --check tests plugins
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    186 files already formatted
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 67

Command:
    uv run --group dev pytest -q -n 8 tests/test_train.py tests/test_modules.py tests/test_land.py tests/test_windows.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 78%]
    ........................................................................ [ 89%]
    ..................................................................       [100%]
    641 passed, 1 skipped in 462.30s (0:07:42)

### Call 68

Command:
    sed -n 275,315p tests/test_setup_lifecycle.py; grep -rn "target_stops" scripts plugins docs defaults guide | head; sed -n 520,545p tests/test_setup_lifecycle.py; sed -n 745,810p tests/test_setup_lifecycle.py
Exit: 0
Output:
    def test_uninstall_keeps_other_settings_text_as_written(repo: Path, plugin: Path) -> None:
        _setup(repo, {"note": "réglages partagés"})
        assert sdlc.cmd_uninstall(repo) == 0
        text = (repo / ".claude" / "settings.json").read_text(encoding="utf-8")
        assert "réglages partagés" in text and "sdlc.py" not in text


    def test_uninstall_removes_the_settings_file_setup_created(repo: Path, plugin: Path) -> None:
        _setup(repo)
        manifest = json.loads((repo / ".sdlc" / "setup.json").read_text())
        manifest["created"].append(".claude/settings.json")
        (repo / ".sdlc" / "setup.json").write_text(json.dumps(manifest))
        _git(repo, "commit", "-qam", "record the settings")
        assert sdlc.cmd_uninstall(repo) == 0
        assert not (repo / ".claude" / "settings.json").exists()


    # ── The review doc: the host's answers, read beside the plugin's guide ─────────────────────────

### Call 69

Command:
    sed -n 238,256p tests/test_config_resolution.py; grep -n "test_landed_by_autopilot_is_its_own_value" -A14 tests/test_metrics.py; sed -n 1608,1622p scripts/metrics.py
Exit: 0
Output:
    1035-    back = metrics.parse_trailers("\n".join(metrics.trailers(s)))
    1036-    assert back["totals"]["autopilot"] == 1 and back["totals"]["auto"] == 0
    1037-    assert back["totals"]["unreviewed"] == 1
    1038-    person = metrics.summarize([*LANDED, say(9, "approve")], {}, CFG, "factory", 1, "person")
    1039-    assert "autopilot" not in person["totals"], "only an autopilot landing says it"
    1040-    first = metrics.happy(LANDED, s, None, 1, metrics.rework(LANDED, s, None, None, 1), 0,
    1041-                          "autopilot")  # fmt: skip
            rules["ship"] = rules["close"] = "sdlc-factory:land" not in revised
        out: dict = {}
        for stage in HAPPY_STAGES:
            if stage == "design" and tier < 2:
                continue
            if landed in ("auto", "autopilot") and stage in ("ship", "close"):
                out[stage] = landed
                continue
            mark = "yes" if rules[stage] else "fixed" if stage == "ship" and ship_fixed else "no"
            out[stage] = mark if stage in seen or (landed and stage == "close") else "unknown"
        out["first"] = sum(1 for v in out.values() if v in ("yes", "fixed"))
        out["of"] = sum(1 for v in out.values() if v in ("yes", "fixed", "no"))
        return out

### Call 70

Command:
    sed -n 1040,1046p tests/test_metrics.py; grep -n "^LANDED\b\|^LANDED =" -A8 tests/test_metrics.py | head -12
Exit: 0
Output:
        first = metrics.happy(LANDED, s, None, 1, metrics.rework(LANDED, s, None, None, 1), 0,
                              "autopilot")  # fmt: skip
        assert (first["ship"], first["close"]) == ("autopilot", "autopilot")
        assert first["first"] == first["of"] - 0 and "autopilot" not in ("yes", "fixed", "no")


    def test_sdlc_landed_reads_back_impact_and_proposed() -> None:
    1002:LANDED = [
    1003-    skill(0, "sdlc:intent"), say(1, "approve"), stage(2, "plan"),
    1004-    skill(3, "sdlc-factory:build"), say(4, "approve"), stage(5, "build"), edit(6, "code", 50),
    1005-    stage(7, "test"), skill(8, "sdlc-factory:land"),
    1006-]  # fmt: skip
    1007-
    1008-
    1009-@pytest.mark.parametrize("by, auto", [("auto", 1), ("person", 0)])
    1010-def test_a_landed_change_owes_one_gate_for_ship_and_close_and_an_auto_pass_is_apart(

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_metrics.py"); t=p.read_text()
    o='''    assert (first["ship"], first["close"]) == ("autopilot", "autopilot")
        assert first["first"] == first["of"] - 0 and "autopilot" not in ("yes", "fixed", "no")
    '''
    n='''    assert (first["ship"], first["close"]) == ("autopilot", "autopilot")
        # The same change landed by the person counts its ship and close; autopilot's counts neither.
        by_person = metrics.happy(LANDED, s, None, 1, metrics.rework(LANDED, s, None, None, 1), 0,
                                  "person")  # fmt: skip
        counted = sum(by_person[st] in ("yes", "fixed", "no") for st in ("ship", "close"))
        assert counted and by_person["of"] - first["of"] == counted, (by_person, first)
    '''
    assert o in t; p.write_text(t.replace(o,n))
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py -k landed_by_autopilot 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 215 deselected in 0.54s

### Call 72

Command:
    sed -n 20,45p tests/test_windows.py; ls .sdlc/*.py; sed -n 30,52p .sdlc/evidence.py; sed -n 335,352p tests/test_windows.py
Exit: 0
Output:
        return json.loads(out)

        assert _unencoded("pytestmark = pytest.mark.portable\ndef test_c(p):\n    p.read_text()\n") == [
            3
        ]


    def test_every_script_is_a_windows_script() -> None:
        """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
        rules, so a module split out later fails here until it is listed."""
        found = {
            *(REPO / "scripts").rglob("*.py"),
            *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
        }
        assert not found - set(SCRIPTS), sorted(p.name for p in found - set(SCRIPTS))


    def test_no_script_imports_a_one_platform_module_at_the_top() -> None:
        """R1: `fcntl` and `msvcrt` exist on one platform each, so only a branch may import them."""
        for script in SCRIPTS:

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_windows.py"); t=p.read_text()
    def rep(o,n):
        global t
        assert t.count(o)==1,o[:60]; t=t.replace(o,n)
    rep('''    # This repo's own retro indicator, which the retrospective runs on Windows as anywhere.
        REPO / ".sdlc" / "function-heat.py",
        REPO / ".sdlc" / "comment-health.py",
    ]''','''    # This repo's own retro indicators and evidence, which the retrospective runs on Windows as
        # anywhere.
        REPO / ".sdlc" / "function-heat.py",
        REPO / ".sdlc" / "comment-health.py",
        REPO / ".sdlc" / "evidence.py",
    ]''')
    rep('''    """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
        rules, so a module split out later fails here until it is listed."""
        found = {
            *(REPO / "scripts").rglob("*.py"),
            *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
        }''','''    """299: every Python script the plugin runs, core's and the factory's, and this repo's own
        the retrospective runs (`.sdlc/*.py`, 310), is held to the Windows rules, so a module split
        out later fails here until it is listed."""
        found = {
            *(REPO / "scripts").rglob("*.py"),
            *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
            *(REPO / ".sdlc").glob("*.py"),
        }''')
    p.write_text(t)
    p=Path(".sdlc/evidence.py"); t=p.read_text()
    assert t.count("cwd=root, capture_output=True, text=True, check=True,")==2
    t=t.replace("cwd=root, capture_output=True, text=True, check=True,","cwd=root, capture_output=True, encoding=\"utf-8\", check=True,")
    p.write_text(t)
    EOF
    grep -n "subprocess.run\|open(\|write_text" .sdlc/evidence.py; uv run --group dev pytest -q -n 0 tests/test_windows.py 2>&1 | tail -2
Exit: 0
Output:
    36:    out = subprocess.run(
    46:    out = subprocess.run(
    .......................................................................  [100%]
    143 passed in 41.02s

### Call 74

Command:
    sed -n 140,160p tests/test_readiness.py; grep -n "^READ_ONLY" -A6 scripts/sdlc.py
Exit: 0
Output:
    def test_the_allowlist_covers_only_subcommands_that_read() -> None:
        for writer in ("new", "ship", "close", "release", "publish", "retro-commit", "accept"):
            assert not any(f"sdlc.py {writer} " in r for r in sdlc.ALLOW_RULES)
        # `retro` writes nothing, but it runs the host's `retro.evidence`: outside the skill, it asks.
        assert not any("sdlc.py retro" in r for r in sdlc.ALLOW_RULES)


    def test_the_defaults_setup_copies_from_exist(tmp_path: Path, capsys) -> None:
        out = _readiness(_repo(tmp_path), capsys)
        assert Path(out["defaults"]["process"]).is_file() and Path(out["defaults"]["review"]).is_file()

    10154:READ_ONLY = (
    10155-    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    10156-    "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    10157-)  # fmt: skip
    10158-ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    10159-SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
    10160-# Each person's own settings, which override the shared ones: read, never written.

### Call 75

Command:
    grep -oE '^@command\(\s*"[a-z-]+"' scripts/sdlc.py | head -3; grep -n "^COMMANDS\b\|^COMMANDS =" scripts/sdlc.py; grep -c "add_parser(" scripts/sdlc.py
Exit: 0
Output:
    @command("config"
    @command("next"
    @command("intake"
    90:COMMANDS: dict[str, Command] = {}
    1

### Call 76

Command:
    grep -ozE '@command\(\s*"[a-z-]+"' scripts/*.py | tr '\0' '\n' | grep -oE '"[a-z-]+"' | tr -d '"' | sort | tr '\n' ' '
Exit: 0
Output:
    accept base board bugs cases checks close closes config context drift drop findings gate groups hosts inbox-commit intake lookup mark-spec mark-triaged name name name needs-info new next next-entry nits preflight publish readiness record re

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_readiness.py"); t=p.read_text()
    o='''def test_the_allowlist_covers_only_subcommands_that_read() -> None:
        for writer in ("new", "ship", "close", "release", "publish", "retro-commit", "accept"):
            assert not any(f"sdlc.py {writer} " in r for r in sdlc.ALLOW_RULES)
    '''
    n='''def test_the_allowlist_covers_only_subcommands_that_read() -> None:
        """The allow rules name exactly the commands that only read, pinned here (310: a hand list of
        writers went stale as commands were added), so a new rule is a question for the review; every
        other command, each a writer or one that asks, has none."""
        readers = {
            "status", "vet", "config", "next", "undone", "checks", "context", "readiness",
            "unreleased", "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits",
            "findings", "groups",
        }  # fmt: skip
        allowed = {r.split("sdlc.py ", 1)[1].split(" ", 1)[0] for r in sdlc.ALLOW_RULES}
        assert allowed == readers, allowed ^ readers
        others = set(sdlc.COMMANDS) - readers
        assert {"new", "ship", "close", "release", "publish", "retro-commit", "accept"} <= others
        for writer in others:
            assert not any(f"sdlc.py {writer} " in r for r in sdlc.ALLOW_RULES), writer
    '''
    assert o in t; p.write_text(t.replace(o,n))
    EOF
    uv run --group dev pytest -q -n 0 tests/test_readiness.py -k allowlist 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 30 deselected in 0.26s

### Call 78

Command:
    sed -n 2456,2462p tests/test_retro.py; sed -n 4428,4440p tests/test_retro.py; sed -n 3974,3986p tests/test_retro.py; sed -n 1822,1834p tests/test_retro.py; sed -n 1336,1348p tests/test_retro.py
Exit: 0
Output:
        _junit(root / "junit.xml", [round(0.001 * n, 3) for n in range(1, 5001)])
        _config(root, '[retro]\ntest_times = ["cat junit.xml"]\n')
        out = _retro(root)
        assert out["tests"]["times"]["tests"] == 5000
        assert "output" not in out["tests"]["times"]["commands"][0]
        assert len(json.dumps(out["tests"])) < 8000


            "Sdlc-Spike: segments=2 elapsed=40 agent=12 in=1 cache_create=1 cache_read=1 out=1 "
            "edits=5 lines=80",
        ))  # fmt: skip
        out = _retro(root)
        group = out["metrics"]["groups"]["tier 2, manual"]["in_change"]
        assert group["first_time"] == {"intent": 1.0, "design": 0.5, "build": 0.5, "test": 1.0,
                                       "ship": 1.0, "close": 1.0}  # fmt: skip
        assert group["all_first"] == 0.5
        assert group["rework"]["revise"] == 1 and group["rework"]["rewrite"] == 200
        assert group["spike"] == {"changes": 1, "segments": 2, "agent": 12, "edits": 5}
        assert "rework" in out, "retro's own rework, a later change fixing one, is still there"
        assert group["ship_fixed"] == 0.0

### Call 79

Command:
    sed -n 240,262p scripts/retro.py; sed -n 2462,2486p tests/test_retro.py
Exit: 0
Output:
        cycle = out["process"]["cycle"]["2"]
        assert (cycle["elapsed"], cycle["agent"]) == (76, 40)
        assert out["process"]["window"]["unmeasured"] == 1
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(
            '[retro]\nevidence = ["touch ran-evidence"]\nindicators = ["touch ran-indicator"]\n'
            'test_times = ["touch ran-times"]\n', "utf-8"
        )  # fmt: skip
        assert sdlc.retro.retro(root, sdlc.load_config(root)[0])["architecture"]["host"], "it would run"
        # `retro` runs the evidence only with a product doc; the other two run either way.
        assert (root / "ran-indicator").exists() and (root / "ran-times").exists()
        for name in ("ran-evidence", "ran-indicator", "ran-times"):
            (root / name).unlink(missing_ok=True)
        text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        # 177 R7: the report runs `retro.indicators`, and none of the host's other commands.
        assert not (root / "ran-evidence").exists() and not (root / "ran-times").exists()
        assert (root / "ran-indicator").exists(), "the report runs the indicators"
        (root / "ran-indicator").unlink()
        assert "| 2 | 1 | 1h 16m | 1h 16m | 40m | 1 |" in text
        assert "1 of them were measured" in text and "1 weren't" in text

### Call 80

Command:
    grep -n '"slowest"\|"slow":' scripts/retro.py | head -3; grep -n "def _retro\b\|def _retro(" -A6 tests/test_retro.py | head; sed -n 1310,1336p tests/test_retro.py
Exit: 0
Output:
            "Sdlc-Coverage: transcripts=2 stages=design,ship",
            f"Sdlc-Totals: elapsed=90 agent={agent} response=10 away=0 blocked=0 stops={stops} "
            f"required=5 {targets} permission=1 ship_runs=1 reenter=0 in=1 cache_read=100 out=10",
            f"Sdlc-Stage: design segments=1 elapsed=30 agent={agent} gate=1 extra=1 cache_read=50",
            f"Sdlc-Role: builder runs=1 agent={agent} cache_read=20 out=5",
            *extra,
        ]))  # fmt: skip


    def test_retro_reads_rework_within_each_change_apart_from_follow_up_rework(tmp_path) -> None:
        root = _repo(tmp_path)
        _close(root, "001-before-measuring", tier=2)
        _measured(root, "002-keep-one-draft", 10, 6, (
            "Sdlc-Rework: revise=0 check_fail_first=0 written=100 final=100 rewrite=100",
            "Sdlc-Happy: intent=yes design=yes build=yes test=unknown ship=yes close=yes first=5 of=5",
        ))  # fmt: skip
        _measured(root, "003-draft-titles", 20, 8, (
            "Sdlc-Rework: revise=2 check_fail_first=3 written=300 final=100 rewrite=300",
            "Sdlc-Happy: intent=yes design=no build=no test=yes ship=yes close=yes first=4 of=6",
            "Sdlc-Spike: segments=2 elapsed=40 agent=12 in=1 cache_create=1 cache_read=1 out=1 "

### Call 81

Command:
    grep -n "^def _rework" -A25 scripts/retro.py | head -40
Exit: 0
Output:
    3611-) -> tuple[list[dict], list[dict], list[str]]:
    3612-    """Retro's rework, from what people declared, and the questions blame raises beside it.
    3613-
    3614-    A link is declared on a change's own `reworks:` line, or by a bug it fixed whose
    3615-    `Introduced by:` names a change: `{change, reworks, days, via}`, the earlier change anywhere in
    3616-    history (`dropped` when it never landed), whatever the gap. A question is what blame finds and
    3617-    no link explains: lines an earlier change in the window wrote that a later one removed or
    3618-    replaced, blamed at the later change's start. Appending touches nothing, so it is never one.
    3619-    Questions are never counted: a planned follow-up replacing a first draft isn't a fix. Each id
    3620-    naming no change is a problem. `diffs` is `_diffs()`'s, read once for `_spend()` too."""
    3621-    if not changes:
    3622-        return [], [], []
    3623-    closed = {
    3624-        c["name"]: c["close_date"] for c in sdlc.closed_changes(home, None, trunk, read=False)
    3625-    }
    3626-    gone = {d["name"]: d["drop_date"] for d in sdlc.dropped_changes(home, None, trunk)}
    3627-    links: dict[tuple[str, str], dict] = {}
    3628-    problems: list[str] = []
    3629-
    3630-    def link(later: dict, ident: str, why: str) -> bool:

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_retro.py"); t=p.read_text()
    def rep(o,n):
        global t
        assert t.count(o)==1,o[:60]; t=t.replace(o,n)
    rep('''    """R1, R5: `retro`'s `process` and `--report` come from one function over one window, and the
        report runs none of the host's commands."""''','''    """R1, R5: `retro`'s `process` and `--report` come from one function over one window, and the
        report runs none of the host's commands but `retro.indicators` (177 R7)."""''')
    rep('''    """176 R8: the window ends with the *By way of building* table, after the value sentences,
        every figure with its `n` and `–` for a null, never 0; throughput gains its two columns."""''','''    """176 R8, 184 R2: the *By way of building* table is Speed's, the Window's sentence standing
        alone, every figure with its `n` and `–` for a null, never 0; throughput gains its two
        columns."""''')
    rep('''    """170 R7: a *Coverage* line per headline after the window's sentence, in italics and
        marked a hint under half its changes; the template is left as it is."""''','''    """170 R7, 184 R2: a *Coverage* line per headline in the scorecard's Trust band, in italics
        and marked a hint under half its changes."""''')
    rep('''    assert "output" not in out["tests"]["times"]["commands"][0]
        assert len(json.dumps(out["tests"])) < 8000
    ''','''    assert "output" not in out["tests"]["times"]["commands"][0]
        assert len(out["tests"]["times"]["slowest"]) == sdlc.retro.indicators.TOP
        assert len(json.dumps(out["tests"])) < 8000
    ''')
    rep('''    assert "rework" in out, "retro's own rework, a later change fixing one, is still there"
    ''','''    assert out["rework"] == [], "a change's own revising is never a later change's fix of it"
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 0 tests/test_retro.py -k "same_figures or ways_of_building or thin_headline or stays_small or apart_from_follow_up" 2>&1 | grep -E "^E |passed|failed"
Exit: 0
Output:
    6 passed, 301 deselected in 66.43s (0:01:06)

### Call 83

Command:
    sed -n 1338,1352p tests/test_archive.py; sed -n 2438,2446p tests/test_archive.py; sed -n 2736,2744p tests/test_archive.py; sed -n 134,150p tests/test_records_ledger.py
Exit: 0
Output:
        monkeypatch.setenv("HOME", str(home))
        monkeypatch.setattr(sdlc, "plugin_version", lambda: "9.0.1")
        root = _repo(tmp_path)


    def test_no_writer_appends_to_an_unvouched_record(tmp_path, capsys) -> None:
        """R7: `factory.py gate` refuses to append to a round's or a landing's record it didn't write:
        nothing runs (the marker is never left), the record is unchanged and the ledger holds no line
        for it."""
        root = _change(tmp_path)
        marker = tmp_path / "ran"
        _gate_config(root, f"touch {marker}")
        _build_report(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        record = folder / "build" / "round-1.gate.md"
        record.parent.mkdir(exist_ok=True)
        forged = FORGED.format(build=factory.build_hash(folder, 1))
        record.write_text(forged, encoding="utf-8", newline="\n")
        code, out = _gate(root, capsys)
        assert (

### Call 84

Command:
    grep -rn "_unvouched_refusal\|unvouched" tests/*.py | grep "def test" | head
Exit: 0
Output:
    tests/test_factory_agent.py:1410:def test_an_answer_added_to_an_unvouched_record_records_nothing(tmp_path, capsys, monkeypatch):
    tests/test_factory_agent.py:1718:def test_an_unvouched_directed_record_delivers_nothing(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_park.py:486:def test_park_clear_removes_an_unvouched_record(tmp_path, capsys, monkeypatch) -> None:
    tests/test_records_ledger.py:136:def test_no_writer_appends_to_an_unvouched_record(tmp_path, capsys) -> None:
    tests/test_hand_gate.py:899:def test_the_hand_gate_refuses_an_unvouched_record(repo, capsys, tmp_path) -> None:
    tests/test_land.py:2224:def test_an_unvouched_pass_is_not_passed(tmp_path, capsys) -> None:

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); t=p.read_text()
        for o,n in pairs:
            assert t.count(o)==1,(path,o[:60]); t=t.replace(o,n)
        p.write_text(t)
    edit("tests/test_archive.py",[
    ('''def test_last_id_lives_in_sdlc_and_survives_deleting_work(tmp_path, gh) -> None:
        root = _repo(tmp_path, github=False)
        tree = sdlc.checkout_of(_open(root, "first"))
        assert (_state_dir(tree) / "last-id").read_text(encoding="utf-8") == "001\\n"
        shutil.rmtree(tree / ".sdlc" / "work")
        assert sdlc.next_id(root) == "002"
    ''','''def test_last_id_lives_in_sdlc_and_survives_deleting_work(tmp_path, gh) -> None:
        """The counter is `.sdlc/last-id`, outside `.sdlc/work/`, so deleting the work folder leaves
        it as it was (310: the test read `next_id()` alone, which an open worktree answers too)."""
        root = _repo(tmp_path, github=False)
        tree = sdlc.checkout_of(_open(root, "first"))
        assert (_state_dir(tree) / "last-id").read_text(encoding="utf-8") == "001\\n"
        shutil.rmtree(tree / ".sdlc" / "work")
        assert (_state_dir(tree) / "last-id").read_text(encoding="utf-8") == "001\\n"
        assert sdlc.next_id(root) == "002"
    '''),
    ('''    landing the earliest `since`; overlapping reviewers count once. The line comes after every
        existing one, which stays as it was, and lands on the `Close` commit."""''','''    landing the earliest `since`; overlapping reviewers count once. The line comes after every
        existing one but `Sdlc-Runtime` (170 R3), each staying as it was, and lands on the `Close`
        commit."""'''),
    ('''    """170 R3: after every other line, from the transcripts and the plugin's version; on a drop
        too, `plugin=` alone with no transcripts."""''','''    """170 R3: after every other line, from the transcripts and the plugin's version. A drop's,
        `plugin=` alone: `test_a_drop_records_the_plugin_alone`."""'''),
    ])
    edit("tests/test_records_ledger.py",[
    ('''    """R7: `factory.py gate` refuses to append to a round's or a landing's record it didn't write:
        nothing runs (the marker is never left), the record is unchanged and the ledger holds no line
        for it."""''','''    """R7: `factory.py gate` refuses to append to a round's record it didn't write: nothing runs
        (the marker is never left), the record is unchanged and the ledger holds no line for it. A
        landing's: `test_land.py`'s `test_an_unvouched_pass_is_not_passed`."""'''),
    ])
    EOF
    sed -n 2224,2232p tests/test_land.py
Exit: 0
Output:
    def test_an_unvouched_pass_is_not_passed(tmp_path, capsys) -> None:
        """308 D3, round 3: a `PASS` in a `build/land-accept.md` the script didn't write marks no
        check `passed`, so the batch keeps its checks signal and isn't `clear`."""
        root = _repo(tmp_path)
        tree, folder = _at_build(root, "forged")
        assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
        _staged(folder, "test")
        path = factory.accept_path(folder)
        path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8")

### Call 86

Command:
    grep -n "forged\|FORGED\|didn't write" tests/test_land.py tests/test_train.py tests/test_factory_gate.py | head -20
Exit: 0
Output:
    tests/test_land.py:344:    tree = _ready(root, "forged", "forged's one")
    tests/test_land.py:2046:    record the script didn't write: exit 1, nothing written."""
    tests/test_land.py:2066:    forged = "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\n"
    tests/test_land.py:2067:    record.write_text(forged, encoding="utf-8", newline="\n")
    tests/test_land.py:2070:    assert record.read_text(encoding="utf-8") == forged, "never appended to"
    tests/test_land.py:2225:    """308 D3, round 3: a `PASS` in a `build/land-accept.md` the script didn't write marks no
    tests/test_land.py:2228:    tree, folder = _at_build(root, "forged")
    tests/test_land.py:2274:    before it writes it; a record it didn't write is refused, unchanged, its checks never run."""
    tests/test_land.py:2287:    forged = record.read_text(encoding="utf-8").replace("Attempt 1", "Attempt 1 ")
    tests/test_land.py:2288:    record.write_text(forged, encoding="utf-8", newline="\n")
    tests/test_land.py:2293:    assert not marker.exists() and record.read_text(encoding="utf-8") == forged
    tests/test_land.py:2297:def test_a_record_forged_while_accept_ran_is_never_appended_to(tmp_path, capsys) -> None:
    tests/test_land.py:2308:    forged = "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\n"
    tests/test_land.py:2309:    source = tmp_path / "forged.md"
    tests/test_land.py:2310:    source.write_text(forged, encoding="utf-8", newline="\n")
    tests/test_land.py:2317:    assert record.read_text(encoding="utf-8") == forged, "never appended to"
    tests/test_land.py:2337:    tree = _ready(root, "forged", "forged's one")

### Call 87

Command:
    sed -n 335,360p tests/test_land.py; sed -n 2330,2345p tests/test_land.py
Exit: 0
Output:
            _forge(folder / record, "GATE", head)
        cfg = factory.load_config(tree)[0]
        for settled in (False, True):
            out = factory.landing.land_verdict(tree, folder, cfg, 1, settled)
    @needs_uv
    @pytest.mark.parametrize("record", ["accept", "round gate"])
    def test_land_refuses_a_hand_written_record(tmp_path, capsys, record) -> None:
        """199 R3: a well-formed green `build/land-accept.md` with the right `Build:`, or a green
        `build/round-1.gate.md` on the round's build, written by hand: `land` refuses, naming it,
        before it commits anything."""
        root = _repo(tmp_path)
        tree = _ready(root, "forged", "forged's one")
        folder = _folder(tree)
        if record == "accept":
            (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
            rel = "build/land-accept.md"
            _forge(folder / rel, "ACCEPT", factory.accept_build(tree, folder))
            assert factory.landing._accept_state(tree, folder) == "PASS", "it reads as green"
        else:
            rel = "build/round-1.gate.md"

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_records_ledger.py"); t=p.read_text()
    o='''(the marker is never left), the record is unchanged and the ledger holds no line for it. A
        landing's: `test_land.py`'s `test_an_unvouched_pass_is_not_passed`."""'''
    n='''(the marker is never left), the record is unchanged and the ledger holds no line for it. A
        landing's hand-written record is a stop: `test_land_verdict_stops_on_a_hand_written_record`."""'''
    assert o in t; p.write_text(t.replace(o,n))
    EOF
    uv run --group dev pytest -q -n 4 tests/test_records_ledger.py tests/test_archive.py -k "unvouched or last_id or runtime_line or factory_change_from_its_run" 2>&1 | tail -1
Exit: 0
Output:
    4 passed in 6.63s

### Call 89

Command:
    grep -rn "test_check_strict_ignores_drift\|test_a_host_still_setting_target_stops" --include=*.md --include=*.py . | grep -v "^./tests/test_setup_lifecycle.py"; python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_setup_lifecycle.py"); t=p.read_text()
    o='''def test_a_host_still_setting_target_stops_is_told_it_is_unread(repo: Path, plugin: Path) -> None:
        """The flat target's retirement note was a shim, gone in 1.4.0: a host still setting it is
        told it is a key the plugin doesn't read, no longer that it broke anything."""
        config = repo / ".sdlc" / "config.toml"
        config.write_text(config.read_text(encoding="utf-8") + "\\n[metrics]\\ntarget_stops = 2\\n")
        assert "unknown key metrics.target_stops" in sdlc.load_config(repo)[1]
        out = sdlc.drift(repo)
        assert not [b for b in out["breaking"] if b["where"] == "metrics.target_stops"]
        (found,) = [r for r in out["report"] if r["where"] == "metrics.target_stops"]
        assert found["class"] == "unknown"


    '''
    assert o in t; t=t.replace(o,"")
    o='''def test_check_strict_ignores_drift(repo: Path, plugin: Path, monkeypatch) -> None:'''
    assert o in t; t=t.replace(o,'''def test_vet_strict_ignores_drift(repo: Path, plugin: Path, monkeypatch) -> None:''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 0 tests/test_setup_lifecycle.py -k "unknown_key or vet_strict" 2>&1 | tail -1
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md
    2 passed, 58 deselected in 0.70s

### Call 90

Command:
    git grep -n "test_check_strict_ignores_drift\|test_a_host_still_setting_target_stops"; echo rc=$?
Exit: 0
Output:
    rc=1

### Call 91

Command:
    cat AGENTS.md .sdlc/REVIEW.md docs/*.md plugins/factory/README.md | grep -oE '\btest_[a-z0-9_]+(\.py)?' | grep -v '\.py$' | sort -u | while read n; do grep -rqE "def $n\b" tests/ || echo "no def: $n"; done
Exit: 0
Output:
    no def: test_name
    no def: test_old_flag_reads
    no def: test_paths
    no def: test_runs
    no def: test_times

### Call 92

Command:
    git grep -n "test_old_flag_reads\|test_runs\b" -- AGENTS.md .sdlc/REVIEW.md docs plugins/factory/README.md | head
Exit: 0
Output:
    docs/REFERENCE.md:1280:test = "tests/test_config.py::test_old_flag_reads" # optional: the compatibility test that goes with it
    docs/REFERENCE.md:1877:that went to the background), `tool_errors=`, `test_runs=` (runs of `[commands] check`, `sdlc.py

### Call 93

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && git status --short
Exit: 0
Output:
    All checks passed!
    382 files already formatted
     M .sdlc/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/factory_helpers.py
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_readiness.py
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/310-gate-faster/

### Call 94

Command:
    s=$(date +%s); uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 310 > /tmp/310/round-after.log 2>&1; c=$?; e=$(date +%s); echo "exit $c wall $((e-s))" > /tmp/310/round-after.wall; f=/tmp/310/junit-after.xml; s=$(date +%s); uv run --group dev pytest -q -n auto --junitxml="$f" >/tmp/310/suite-after.log 2>&1; e=$(date +%s); echo "wall $((e-s))" > /tmp/310/suite-after.wall; cat /tmp/310/round-after.wall /tmp/310/suite-after.wall
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bt9pp3j2x. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-310-gate-faster/922bb6e3-ed0a-4fd5-b68e-d314ce34cd57/tasks/bt9pp3j2x.output. You

### Call 95

Command:
    git diff -- tests/ | sed -n 's/^-def \(test_[A-Za-z0-9_]*\).*/\1/p'; echo ---; git diff -- tests/ | sed -n 's/^+def \(test_[A-Za-z0-9_]*\).*/\1/p'
Exit: 0
Output:
    test_a_host_still_setting_target_stops_is_told_it_is_unread
    test_check_strict_ignores_drift
    ---
    test_vet_strict_ignores_drift
    test_a_reading_asks_git_each_question_once
    test_a_driven_train_reads_git_within_its_bound
    test_the_memo_changes_no_reading
    test_the_memo_lives_for_one_reading
    test_a_git_write_empties_the_memo
    test_the_memo_keeps_git_z_unstripped

### Call 96

Command:
    for i in $(seq 110); do test -s /tmp/310/round-after.wall && break; sleep 5; done; cat /tmp/310/round-after.wall; grep -E "passed|failed|waited|slot" /tmp/310/round-after.log | tail -4
Exit: 0
Output:
    [31m[bat error][0m: '/tmp/310/round-after.wall': No such file or directory (os error 2)
    310-gate-faster: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 149s)
    310-gate-faster: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 168s)
    310-gate-faster: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 256s)
    310-gate-faster: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 315s)

### Call 97

Command:
    for i in $(seq 115); do test -s /tmp/310/round-after.wall && break; sleep 5; done; cat /tmp/310/round-after.wall 2>/dev/null; grep -E "passed|failed|waited" /tmp/310/round-after.log | tail -2
Exit: 0
Output:
    310-gate-faster: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 315s)
    310-gate-faster: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 757s)

### Call 98

Command:
    for i in $(seq 115); do test -s /tmp/310/round-after.wall && break; sleep 5; done; cat /tmp/310/round-after.wall 2>/dev/null; grep -E "passed|failed|waited" /tmp/310/round-after.log | tail -2
Exit: 0
Output:
    310-gate-faster: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 757s)
    All checks passed!

### Call 99

Command:
    for i in $(seq 115); do test -s /tmp/310/round-after.wall && break; sleep 5; done; cat /tmp/310/round-after.wall 2>/dev/null; grep -E "passed|failed|waited" /tmp/310/round-after.log | tail -2
Exit: 0
Output:
    exit 0 wall 1766
    ✔ Validation passed
    ✔ Validation passed

### Call 100

Command:
    grep -nE "passed|failed|waited|place 1" /tmp/310/round-after.log | tail -6; grep -nE "passed in|failed" /tmp/310/round-before.log
Exit: 0
Output:
    6:310-gate-faster: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 315s)
    7:310-gate-faster: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 757s)
    8:All checks passed!
    85:5084 passed, 30 skipped in 488.44s (0:08:08)
    133:✔ Validation passed
    173:✔ Validation passed

### Call 101

Command:
    for i in $(seq 115); do test -s /tmp/310/suite-after.wall && break; sleep 5; done; cat /tmp/310/suite-after.wall; tail -1 /tmp/310/suite-after.log; for w in before after; do python3 -c "
    import xml.etree.ElementTree as E,sys
    r=E.parse('/tmp/310/junit-$w.xml').getroot(); cs=list(r.iter('testcase'))
    print('$w', round(sum(float(c.get('time',0)) for c in cs),1), len(cs))
    names=['test_an_ejection_is_recorded_and_amended_in','test_train_run_stops_at_a_kept_change_and_resumes','test_train_run_ejects_a_gate_fault_and_lands_the_rest','test_failing_acceptance_checks_as_stacked_eject_only_that_change','test_a_train_run_killed_at_its_gate_resumes','test_unchanged_checks_run_as_stacked_without_a_stop']
    print({c.get('name')[:30]:c.get('time') for c in cs if c.get('name') in names})
    "; done; uptime
Exit: 0
Output:
    [31m[bat error][0m: '/tmp/310/suite-after.wall': No such file or directory (os error 2)
    .................................................................before 6483.9 5106
    {'test_failing_acceptance_checks': '42.855', 'test_train_run_stops_at_a_kept': '54.559', 'test_unchanged_checks_run_as_s': '47.961', 'test_a_train_run_killed_at_its': '48.761', 'test_an_ejection_is_recorded_a': '70.993', 'test_train_run_eje
    Traceback (most recent call last):
      File "<string>", line 3, in <module>
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/xml/etree/ElementTree.py", line 1204, in parse
        tree.parse(source, parser)
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/xml/etree/ElementTree.py", line 558, in parse
        source = open(source, "rb")
                 ^^^^^^^^^^^^^^^^^^
    FileNotFoundError: [Errno 2] No such file or directory: '/tmp/310/junit-after.xml'
     9:38  up 15 days, 21:29, 2 users, load averages: 140.90 126.50 98.85

### Call 102

Command:
    for i in $(seq 115); do test -s /tmp/310/suite-after.wall && break; sleep 5; done; cat /tmp/310/suite-after.wall; tail -1 /tmp/310/suite-after.log
Exit: 0
Output:
    wall 1037
    5084 passed, 30 skipped in 1036.11s (0:17:16)

### Call 103

Command:
    python3 -c "
    import xml.etree.ElementTree as E
    names=['test_an_ejection_is_recorded_and_amended_in','test_train_run_stops_at_a_kept_change_and_resumes','test_train_run_ejects_a_gate_fault_and_lands_the_rest','test_failing_acceptance_checks_as_stacked_eject_only_that_change','test_a_train_run_killed_at_its_gate_resumes','test_unchanged_checks_run_as_stacked_without_a_stop']
    for w in ('before','after'):
        cs=list(E.parse(f'/tmp/310/junit-{w}.xml').getroot().iter('testcase'))
        tt=[c for c in cs if c.get('classname')=='tests.test_train']
        print(w, 'all', round(sum(float(c.get('time',0)) for c in cs),1), 'train', round(sum(float(c.get('time',0)) for c in tt),1), len(cs))
        print('  six', [round(float(c.get('time')),1) for c in cs if c.get('name') in names])
    "
Exit: 0
Output:
    before all 6483.9 train 2723.9 5106
      six [42.9, 54.6, 48.0, 48.8, 71.0, 54.5]
    after all 15258.4 train 4707.4 5114
      six [76.7, 96.7, 53.6, 37.4, 28.8, 35.4]

### Call 104

Command:
    awk 'NR<=245 && /^def test_/{n=$0} END{print n}' tests/test_config_resolution.py
Exit: 0
Output:
    def test_an_unknown_key_or_wrong_type_is_a_warning(tmp_path: Path, capsys):

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("/tmp/310/notes.md"); t=p.read_text()
    o="`test_config_resolution.py`'s `test_unknown_keys_warn` (the `unknown key commands.buld`\n  warning) pins in the config."
    assert o in t
    t=t.replace(o,"`test_config_resolution.py`'s `test_an_unknown_key_or_wrong_type_is_a_warning` (the\n  `unknown key commands.buld` warning) pins in the config.")
    p.write_text(t)
    EOF
    d=.sdlc/work/310-gate-faster; cp /tmp/310/plan.md $d/plan.md && cp /tmp/310/checks.md $d/checks.md && cp /tmp/310/notes.md $d/notes.md && ls $d
Exit: 0
Output:
    checks.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

### Call 106

Command:
    python3 - <<'EOF'
    import re
    t=open(".sdlc/work/310-gate-faster/checks.md").read()
    blocks=re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", t, re.S|re.M)
    for i,(name,body) in enumerate(blocks,1):
        open(f"/tmp/310/check-{i}.sh","w").write(body)
        print(i,name)
    EOF
Exit: 0
Output:
    1 Slow train tests
    2 Removed tests are accounted for
    3 Cited tests still exist
    4 Drifted files reviewed
    5 Nothing newly skipped
    6 Gate time recorded

### Call 107

Command:
    sh /tmp/310/check-2.sh && sh /tmp/310/check-3.sh && sh /tmp/310/check-4.sh && sh /tmp/310/check-5.sh && sh /tmp/310/check-6.sh && git status --short
Exit: 0
Output:
     M .sdlc/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/factory_helpers.py
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_readiness.py
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/310-gate-faster/

### Call 108

Command:
    cat AGENTS.md .sdlc/REVIEW.md docs/*.md plugins/factory/README.md | grep -oE '\btest_[a-z0-9_]+(\.py)?' | grep -v '\.py$' | grep -vxE 'test_(name|old_flag_reads|paths|times|runs)' | sort -u | wc -l
Exit: 0
Output:
          18

### Call 109

Command:
    uptime && uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_train.py::test_an_ejection_is_recorded_and_amended_in tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop 2>&1 | grep -E " call |passed|failed"
Exit: 0
Output:
     9:46  up 15 days, 21:38, 2 users, load averages: 61.93 122.76 113.91
    40.21s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    29.25s call     tests/test_train.py::test_an_ejection_is_recorded_and_amended_in
    28.79s call     tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    26.13s call     tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
    23.96s call     tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes
    23.16s call     tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    6 passed in 215.14s (0:03:35)

### Call 110

Command:
    uv run --group dev pytest -q -n 6 tests/test_train.py -k "memo or git_each or within_its_bound or every_step_a_reading or stopped_trains_rows"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 31.94s

### Call 111

Command:
    uv run --group dev pytest -q -m portable -k memo
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed, 5104 deselected in 5.53s

### Call 112

Command:
    uv run --quiet --group dev pytest -q --collect-only -m portable -k memo 2>/dev/null | grep "::"
Exit: 0
Output:
    tests/test_factory_gate.py::test_a_failed_reading_is_none
    tests/test_factory_gate.py::test_a_test_never_reads_this_machines_memory
    tests/test_factory_gate.py::test_the_variable_turns_the_reading_off
    tests/test_factory_park.py::test_no_memory_reading_never_waits[none]
    tests/test_factory_park.py::test_no_memory_reading_never_waits[raises]
    tests/test_hand_gate.py::test_the_memory_copies_are_the_factorys
    tests/test_hand_gate.py::test_the_hand_gates_reading_follows_the_suites_switch
    tests/test_train.py::test_the_memo_lives_for_one_reading
    tests/test_train.py::test_a_git_write_empties_the_memo
    tests/test_train.py::test_the_memo_keeps_git_z_unstripped

### Call 113

Command:
    uv run --group dev pytest -q -n 8 tests/test_metrics.py tests/test_archive.py tests/test_records_ledger.py tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_windows.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 48%]
    ........................................................................ [ 57%]
    ........................................................................ [ 67%]
    ........................................................................ [ 77%]
    ........................................................................ [ 86%]
    ........................................................................ [ 96%]
    ...........................                                              [100%]
    747 passed in 69.72s (0:01:09)

### Call 114

Command:
    uv run --group dev pytest -q -n 8 tests/test_retro.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ...................                                                      [100%]
    307 passed in 61.68s (0:01:01)

### Call 115

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    384 files already formatted

### Call 116

Command:
    sh /tmp/310/check-2.sh && sh /tmp/310/check-3.sh && sh /tmp/310/check-4.sh && sh /tmp/310/check-5.sh && sh /tmp/310/check-6.sh
Exit: 0
Output:
    (Bash completed with no output)

