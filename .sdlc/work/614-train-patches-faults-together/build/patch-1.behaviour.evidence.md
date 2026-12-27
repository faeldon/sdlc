# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 05b79350-982e-484b-84ba-2b60e4c76f5a
Task: patch-review

### Call 1

Command:
    git diff ef64b9ea870e5988ea9b1e5afc9da5cc67799342 --stat && cat .sdlc/work/614-train-patches-faults-together/build/patch-1.md | head -60; ls .sdlc/work/614-train-patches-faults-together/ .sdlc/work/614-train-patches-faults-together/build
Exit: 0
Output:
    runs
    spec.md

    .sdlc/work/614-train-patches-faults-together/build:
    land-accept.md
    patch-1.ask.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    git diff ef64b9ea870e5988ea9b1e5afc9da5cc67799342 -- plugins/factory/scripts/train.py tests/test_train.py
Exit: 0
Output:
    +    root, trees = _two_faults(tmp_path, cc=cc)
    +    _paired_at(root, capsys)
    +    drive_train(factory, root, capsys, builder=_own_fix,
    +                until=lambda r: r["next"] == "patch-check")  # fmt: skip
    +    tree = trees[2]
    +    folder = _folder(tree)
    +    (tree / "app" / "[id]" / "page.tsx").write_text("the round's\n", encoding="utf-8")
    +    (tree / "app" / "*.tsx").write_text("added\n", encoding="utf-8")
    +    did, why = factory.train._set_aside(tree, folder, ["app/[id]/page.tsx"])
    +    assert did is not None and did["problems"] == [], (did, why)
    +    assert (tree / "app" / "[id]" / "page.tsx").read_text(encoding="utf-8") == "id\n"
    +    assert not (tree / "app" / "*.tsx").exists(), "the added path was removed"
    +    assert (tree / "app" / "d" / "page.tsx").read_text(encoding="utf-8") == "d\n"
    +    assert _git(tree, "status", "--porcelain", "--", "app") == "", "nothing in app/ moved"
    +    assert (tree / "bad-b.txt").is_file(), "its own fix was put back too"
    +
    +
     @needs_uv
     def test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop(
         tmp_path, capsys, monkeypatch

### Call 3

Command:
    cat .sdlc/work/614-train-patches-faults-together/build/patch-1.gate.md; cat .sdlc/work/614-train-patches-faults-together/checks.md; SDLC_CPUS=2 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_setting_aside_reads_each_path_literally 2>&1 | tail -5; grep -n "def _git_call" -A8 plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    R18: the factory README's paragraph and *Mechanism*, the land skill's `patch` step, `AGENTS.md`'s
    line, and the marshal's agent file and prompt describe the pair, its fallbacks and the two-change
    `FAULT`; only an edit of that prose could take it out.

    ```sh
    j() { tr -s '[:space:]' ' ' < "$1"; }
    j plugins/factory/README.md | grep -qF "the two are **paired rounds**: \`train --patch\` opens both" && j plugins/factory/README.md | grep -qF "takes the serial path; a stop, an ejection or \`train --stop\` ends the pair" && j plugins/facto
    ```
    .                                                                        [100%]
    1 passed in 5.27s
    816:def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple[int, str]:
    817-    """Every git command the factory reads through: its exit and stdout, run in `root`, UTF-8,
    818-    no shell; -1 and nothing when git is absent. Its error is never read, so one naming a path
    819-    that isn't UTF-8 can't raise (617, 620). While `git_memo()` is open, a `keep` command's
    820-    answer is kept under `(root, kind, args)` (`kind` is `text` for `_git()`, `z` for `_git_z()`,
    821-    so neither's reading reaches the other's, 246), a failure kept as one; a `write` empties
    822-    the memo before it runs. With no memo open, git runs every time; and on any thread but the
    823-    main one a read is neither served from the memo nor kept in it, though a write still empties
    824-    it (388 R7)."""

### Call 4

Command:
    sed -n 824,870p plugins/factory/scripts/factory.py; grep -n "GIT_READS\|_GIT_KEEP\|def _git_kind" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 1 0
Output:
    def _git_z(root: Path, *args: str) -> list[str] | None:
        """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
        them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
        is absent or the command fails."""
        code, out = _git_call(root, args, "z")
        return [f for f in out.split("\0") if f] if code == 0 else None


    def _utf8_streams() -> None:
        """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
        `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
        for stream in (sys.stdout, sys.stderr):
            with suppress(AttributeError, ValueError, OSError):
                stream.reconfigure(encoding="utf-8")


    def _sh(command: str) -> list[str]:
        """The argv that runs the host's gate, and `[ui]`'s server and screenshots, through `sh -c`
        on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on

### Call 5

Command:
    grep -n "def _git_class" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    738-        args = args[2:]
    739-    if not args:
    740-        return "write"
    741-    verb, rest = args[0], args[1:]
    742-    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
    743-        return "pass"  # `:<path>` and `:<n>:<path>` name the index's entry
    744-    if verb in _GIT_KEPT:
    745-        return "keep"
    746-    if verb in _GIT_PASSED:
    747-        return "pass"
    748-    if verb == "diff":
    749-        named = rest[: rest.index("--")] if "--" in rest else rest
    750-        revisions = [a for a in named if not a.startswith("-")]
    751-        two = len(revisions) == 2 and not any(".." in r for r in revisions)
    752-        return "keep" if two and "--cached" not in named else "pass"
    753-    if (verb, *rest) in (("branch", "--show-current"), ("worktree", "list", "--porcelain")):
    754-        return "keep"
    755-    if verb == "tag":
    756-        return "keep" if _tag_lists(rest) else "write"
    757-    if verb == "grep":

