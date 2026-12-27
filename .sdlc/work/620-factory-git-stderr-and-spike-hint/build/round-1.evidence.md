# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0e187f28-bb4d-45b4-85ff-cb25bd2b25d1
Task: build

### Call 1

Command:
    ls .sdlc/work/620-factory-git-stderr-and-spike-hint && cat .sdlc/work/620-factory-git-stderr-and-spike-hint/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Approach

    In `_git_call()`, replace `capture_output=True` with `stdout=subprocess.PIPE,
    stderr=subprocess.DEVNULL`, keeping `encoding="utf-8"` and `env=git_env()`, and say why in its
    docstring in a clause (617's fix, mirrored). Add a test that makes git fail with non-UTF-8 bytes on
    stderr (a missing path whose name holds `\xff`, given as bytes through `os.fsdecode`, or a fake
    `git` on `PATH` that writes such bytes to stderr and exits 128) and asserts the failing exit comes
    back.

    In the build skill's frontmatter, add `[--without-spike — a seed group built without the spike its
    notes ask for]` to `argument-hint`, and trim the description by at least as many bytes, without
    losing what it says the skill is and is not for. Check `wc -c` against 31,500 and the eight-file
    total.

    Nits taken in: 2026-12-27-4, 2026-12-26-47.
    ?? .sdlc/work/620-factory-git-stderr-and-spike-hint/
    9de967e1 Close 618-no-base-read-as-an-option
    e259392b No base branch or spike base reaches git as an option
    74c3d66b Close 617-release-paths-stay-literal

### Call 2

Command:
    grep -n "def _git_call" -A30 plugins/factory/scripts/factory.py; grep -n "def _git(" -A20 scripts/sdlc.py | head -30; head -20 plugins/factory/skills/build/SKILL.md; wc -c plugins/factory/skills/build/*.md; grep -n "FACTORY_BUDGETS" -A25 tests/test_skills.py | head -60
Exit: 0
Stages: 0 0
Output:
    1893-ORIENTING_BUDGET = 6_000
    1894-BUILD_SKILL_BUDGET = 62_500
    1895-
    1896-
    1897-def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:
    1898-    """552 R1, R2: every supervisor session reads `orienting.md`, printed whole after each context
    1899-    summary, and the build skill with the side files its run needs, so neither regrows unseen. At
    1900-    the fork point `orienting.md` was 12,509 bytes and the build skill's eight files 96,029; the
    1901-    cut left 2,521 and 58,167."""
    1902-    orienting = (FACTORY / "prompts" / "orienting.md").stat().st_size
    1903-    assert orienting <= ORIENTING_BUDGET, f"orienting.md is {orienting} bytes"
    1904-    skill = BY_ID["sdlc-factory:build"]
    1905-    size = sum(p.stat().st_size for p in [skill, *_side_files(skill)])
    1906-    assert size <= BUILD_SKILL_BUDGET, f"the build skill's files are {size} bytes"
    1907-
    1908-
    1909-# 552 R4, R6: the build skill's guards, each in the file that holds it, and the opening words of
    1910-# the condition in `SKILL.md` that reads each side file. A cut that needs one of these changed asks
    1911-# the person first.
    1912-BUILD_GUARDS = {

### Call 3

Command:
    ls tests | grep -i -E "git|factory" ; grep -n "_git_call\|^import\|^from\|^def _load\|^FACTORY\|^factory =\|617" tests/test_git_reads.py | head -30; grep -rn "617" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    8:import ast
    9:import importlib.util
    10:import os
    11:import subprocess
    12:import threading
    13:import types
    14:from pathlib import Path
    16:import in_process
    17:import pytest
    18:from factory_helpers import git_calls
    24:def _load(name: str, path: Path):
    31:factory = _load("factory_git_reads", SCRIPTS / "factory.py")
    202:RUNNERS = {("factory.py", "_git_call"), ("landing.py", "_git_run"), ("landing.py", "_git_env")}
    tests/test_release.py:1271:    """617: git's error holds the name's raw bytes, which `_git()` throws away: it answers None
    tests/test_release.py:1288:    """617: the release's committed files are read through `_git_paths()`: a name that isn't
    tests/test_release.py:1300:# ------------------------------------------------------------ a name git would read as a glob (617)
    tests/test_release.py:1320:    """617: `after_bump` changes a tracked file named `*`: the release commit takes that file, and
    tests/test_release.py:1331:    """617: `_put_back()` resets and checks out the file named `*` alone, never every file the
    tests/test_release_pull_request.py:444:    """617: `after_bump` changes a tracked file named `*`: the commit's forced `add` in its own
    tests/test_train.py:411:    """617: a child's report holding JSON's `\\udcXX` escape, a name that isn't UTF-8, is printed

### Call 4

Command:
    sed -n 1260,1290p tests/test_release.py; sed -n 18,80p tests/test_git_reads.py
Exit: 0
Output:
    def _change(root: Path, name: str, files: dict[str, str] | None = None) -> Path:
        """A worktree on branch `name` at `.claude/worktrees/<name>`, its folder committed there."""
        tree = root / ".claude" / "worktrees" / name
        _git(root, "worktree", "add", "-q", "-b", name, str(tree))
        folder = tree / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(f"# {name}\n", encoding="utf-8", newline="\n")
        for path, text in (files or {}).items():
            (tree / path).write_text(text, encoding="utf-8", newline="\n")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", name)
        return tree


    def _counted(calls: list[tuple[str, ...]], *args: str) -> list[tuple[str, ...]]:
        """The calls whose argv after `-C <root>` starts with `args`."""
        return [c for c in calls if tuple(c[2 : 2 + len(args)]) == args]


    # ---------------------------------------------------------------- per-process constants (R7, R9)

### Call 5

Command:
    grep -n "^ODD" tests/test_release.py; tail -30 tests/test_git_reads.py
Exit: 0
Output:
        @factory.memo_call
        def command() -> str | None:
            seen["inside"] = factory._GIT_MEMO
            return factory._git(root, "rev-parse", "main")

        def work() -> None:
            seen["config"] = factory.load_config(root)
            seen["tip"] = command()

        with factory.git_memo():
            memo = factory._GIT_MEMO
            memo[key] = (0, "the main thread's kept answer\n")
            before = dict(memo)
            worker = threading.Thread(target=work)
            worker.start()
            worker.join()
            assert factory._GIT_MEMO is memo and seen["inside"] is memo, "the memo was replaced"
            assert memo == before, f"the worker added to the memo: {set(memo) - set(before)}"
        assert seen["tip"] == _git(root, "rev-parse", "main"), "the main thread's answer"
        assert "config" in seen

### Call 6

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    def test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8(tmp_path) -> None:
        """620: git's error quotes a name's raw bytes, which `_git_call()` never reads: it returns
        the failing exit rather than raise on decoding them."""
        root = _repo(tmp_path)
        exit_, out = factory._git_call(root, ("ls-files", "--error-unmatch", "--", "caf\udce9.lock"), "text")
        assert exit_ != 0 and out == ""
        assert factory._git(root, "rev-parse", "--abbrev-ref", "HEAD") == "main"
    EOF
    uv run --group dev ruff format tests/test_git_reads.py -q; uv run --group dev pytest -q tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 13ms

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1086: UnicodeDecodeError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8
    1 failed in 0.92s
    [This command modified 1 file you've previously read: tests/test_git_reads.py. Call Read before editing.]

### Call 7

Command:
    uv run --group dev pytest -q tests/test_git_reads.py tests/test_windows.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 91%]
    ..................................                                       [100%]
    394 passed in 15.66s

### Call 8

Command:
    grep -n "argument-hint\|argument_hint\|description" tests/test_skills.py | head -30; grep -rn "in parallel rounds\|stays free for the next\|as /sdlc:intent <id> <id> does" tests plugins docs README.md | grep -v "SKILL.md:3"
Exit: 0
Output:
    1256:    assert "its agents' nits filed" in description
    1262:def test_the_land_description_names_what_a_landing_runs() -> None:
    1263:    """193 (idea 2026-11-19-68): the description names the slow gate at the tip and the approver's
    1266:    description = frontmatter.load(path)["description"]
    1267:    assert "the slow gate run there when a change calls for it" in description
    1268:    assert "the approver judges an acceptance check changed since the yes" in description
    1446:    """591 R17: `--groom` is named in the hint and the description, which still says when not to
    1450:    assert "--groom" in post["argument-hint"]
    1451:    assert "`--groom`" in post["description"] and "Not for" in post["description"]
    2144:        "description": hooks.get("description"),
    2156:    assert isinstance(hooks["description"], str) and hooks["description"]
    2165:    """485 R13: the factory's hooks file holds a description and one hook, at a session's start
    2173:        "description": hooks.get("description"),
    2185:    assert isinstance(hooks["description"], str) and hooks["description"]
    2254:        assert post["name"] == name and post.get("model") and len(post["description"]) > 80
    2297:    assert post["name"] == "reviewer" and len(post["description"]) > 80
    2298:    assert "Not for" in post["description"]
    2333:    assert post["name"] == name and len(post["description"]) > 80
    2334:    assert "Not for" in post["description"]
    2739:    assert "session of its own" not in land["description"]

### Call 9

Command:
    python3 - <<'EOF'
    p="plugins/factory/skills/build/SKILL.md"
    s=open(p,encoding="utf-8").read()
    old="after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check it in parallel rounds at a depth its diff's risk sets, an arbiter weighs what they ask for, the builder reworks what it keeps, and the approver writes a READY or ESCALATE decision — every agent in the background, so the supervisor stays free for the next change, and each ends"
    new="after one approval the builder implements it in its own session in the change's worktree, reviewers check it in rounds at a depth its diff's risk sets, an arbiter weighs what they ask for, the builder reworks what it keeps, and the approver writes READY or ESCALATE — every agent in the background, so the supervisor stays free for the next change; each ends"
    assert s.count(old)==1
    s=s.replace(old,new)
    oh="[--model fable — its builder on Fable, on your word]\""
    assert s.count(oh)==1
    s=s.replace(oh,"[--model fable — its builder on Fable, on your word] [--without-spike — a seed group built without the spike its notes ask for]\"")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/build/SKILL.md; cat plugins/factory/skills/build/*.md | wc -c; git diff --stat
Exit: 0
Output:
       31521 plugins/factory/skills/build/SKILL.md
       59434
     plugins/factory/scripts/factory.py    |  7 ++++---
     plugins/factory/skills/build/SKILL.md |  4 ++--
     tests/test_git_reads.py               | 11 +++++++++++
     3 files changed, 17 insertions(+), 5 deletions(-)

### Call 10

Command:
    python3 - <<'EOF'
    p="plugins/factory/skills/build/SKILL.md"
    s=open(p,encoding="utf-8").read()
    old="once its intent is written, with sdlc-factory installed, as many times as there are changes to build."
    assert s.count(old)==1
    s=s.replace(old,"once its intent is written, once per change.")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/build/SKILL.md; git diff plugins/factory/skills/build/SKILL.md | grep '^[-+]' | cut -c1-400
Exit: 0
Stages: 0 0 0
Output:
       31464 plugins/factory/skills/build/SKILL.md
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    -description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check i
    -argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change] [--model fable — its builder on Fable, on your word]"
    +description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder implements it in its own session in the change's worktree, reviewers check it in round
    +argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change] [--model fable — its builder on Fable, on your word] [--without-spike — a seed group built without the spik

### Call 11

Command:
    git grep -n "on your word\]\|as many times as there are changes" -- README.md docs plugins | grep -v skills/build/SKILL.md; git grep -n "without-spike" -- README.md docs plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1422:| `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the same place in the worktree by `open-seed`, which removes the filed ones; a no leaves them. A `(needs a
    plugins/factory/README.md:66:`go on`, or `/sdlc-factory:build <id> --without-spike`, builds without it. The question names the
    plugins/factory/README.md:207:  spike isn't refused for a folder; `--without-spike` builds without it.

### Call 12

Command:
    uv run --group dev pytest -q tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8 2>&1 | grep -E "Error|passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 20: invalid continuation byte
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1086: UnicodeDecodeError
    1 failed in 0.36s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8 && sh -c "grep '^argument-hint:' plugins/factory/skills/build/SKILL.md | grep -qF '[--without-spike — a seed group built without the spike its notes ask for]'" && echo check-ok && git diff tests/test_git_reads.py
Exit: 0
Output:
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1209: in communicate
        stdout, stderr = self._communicate(input, endtime, timeout)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:2157: in _communicate
        stderr = self._translate_newlines(stderr,
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <_Guarded: returncode: 1 args: ['git', '-C', '/private/var/folders/77/7hp7dy...>
    data = b"error: pathspec 'caf\xe9.lock' did not match any file(s) known to git\nDid you forget to 'git add'?\n"
    encoding = 'utf-8', errors = 'strict'

        def _translate_newlines(self, data, encoding, errors):
    >       data = data.decode(encoding, errors)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 20: invalid continuation byte

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1086: UnicodeDecodeError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8
    1 failed in 0.28s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_git_reads.py::test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8 && sh -c "grep '^argument-hint:' plugins/factory/skills/build/SKILL.md | grep -qF '[--without-spike — a seed group built without the spike its notes ask for]'" && echo check-ok && git diff plugins/factory/scripts/factory.py
Exit: 0
Output:
     def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple[int, str]:
         """Every git command the factory reads through: its exit and stdout, run in `root`, UTF-8,
    -    no shell; -1 and nothing when git is absent. While `git_memo()` is open, a `keep` command's
    +    no shell; -1 and nothing when git is absent. Its error is never read, so one naming a path
    +    that isn't UTF-8 can't raise (617, 620). While `git_memo()` is open, a `keep` command's
         answer is kept under `(root, kind, args)` (`kind` is `text` for `_git()`, `z` for `_git_z()`,
         so neither's reading reaches the other's, 246), a failure kept as one; a `write` empties
         the memo before it runs. With no memo open, git runs every time; and on any thread but the
    @@ -831,8 +832,8 @@ def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple
             _git_forget()
         try:
             done = subprocess.run(
    -            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8",
    -            env=git_env(),
    +            ["git", "-C", str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    +            encoding="utf-8", env=git_env(),
             )  # fmt: skip
             answer = (done.returncode, done.stdout)
         except FileNotFoundError:

### Call 15

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 620 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/620-factory-git-stderr-and-spike-hint/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    620-factory-git-stderr-and-spike-hint: the remote gate warns: the gate mirror's Actions budget runs out in about 1.2 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $54 would carry it there

### Call 16

Command:
    ls .sdlc/work/620-factory-git-stderr-and-spike-hint/build 2>/dev/null; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_git_reads.py
    ?? .sdlc/work/620-factory-git-stderr-and-spike-hint/

