# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 43267b86-99d9-475b-bb9f-c66059931b60
Task: land-review

### Call 1

Command:
    ls .sdlc/work/544-failed-scratch-move-stays-home .sdlc/work/544-failed-scratch-move-stays-home/build .sdlc/work/544-failed-scratch-move-stays-home/reviews/*; git diff --stat 4af7c04ab114153e88cd39cae06669ed8a003c9c...HEAD; git status --short
Exit: 0
Output:
     .../544-failed-scratch-move-stays-home/runs/mended |   3 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/session-start.jsonl                       |   9 +
     .../runs/step.md                                   |   6 +
     .../544-failed-scratch-move-stays-home/runs/unrun  |   0
     plugins/factory/README.md                          |   8 +-
     plugins/factory/scripts/evidence.py                | 104 +++-
     tests/test_evidence_record.py                      | 112 ++++
     tests/test_modules.py                              |  10 +-
     44 files changed, 2852 insertions(+), 28 deletions(-)
     M .sdlc/work/544-failed-scratch-move-stays-home/runs/land-step.md
     M .sdlc/work/544-failed-scratch-move-stays-home/runs/land-times.jsonl
     M .sdlc/work/544-failed-scratch-move-stays-home/runs/machine-use.jsonl
     M .sdlc/work/544-failed-scratch-move-stays-home/runs/reviewer-behaviour.sessions
     M .sdlc/work/544-failed-scratch-move-stays-home/runs/session-start.jsonl
    ?? .sdlc/work/544-failed-scratch-move-stays-home/build/land-1.gate.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home/.sdlc/work/544-failed-scratch-move-stays-home; cat intent.md decisions.md decision.md findings.md build/land-1.gate.md reviews/round-2/behaviour.md; echo ----; cat reviews/round-1/behaviour.md; ls checks.md spec.md
Exit: 1
Output:
    ## Notes

    - **Checks:** the change folder has no `checks.md` or `decisions.md`, so there was no acceptance check to read. This is Tier 1, so the end-to-end path is the Approach and Outcome.
    - **Gate:** `build/round-1.gate.md` records a PASS for `./check.sh --round` (round scope). I didn't run the gate or the whole suite again.
    - **Named tests:** the two new tests, the existing failed-move-away test and the renamed marks test passed (4 passed).
    - **Outcome's test:** with `_scratch()` turned off, the new accept test fails at its first case, `<tmp>/tmp.a1/host`. The harness for that run and for the replay lives in my scratch directory and changes nothing in the worktree. The replay
    - **Refusals:** the new test pins both a success with no reset line under `<tmp>`, and a failed move into another worktree or the main checkout.
    - **Not covered:** only the system temp folder is written as `<tmp>` (`_placeholders()` uses `tempfile.gettempdir()`). From reading the code, a scratch directory elsewhere, such as under `/private/tmp` on macOS, would still be read as leavi
    - **Machine slots:** my first three shell calls exited 75 without running. Later calls ran.

    ## Evidence

    ```
    $ uv run --group dev pytest -q -n 1 tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves tests/test_evidence_re
    $ uv run --group dev python <tmp>/tmp.U7N2TWayK9/replay2.py "$PWD/tests"
    $ uv run --group dev python <tmp>/tmp.U7N2TWayK9/without.py "$PWD/tests"
    ```
    ls: checks.md: No such file or directory
    ls: spec.md: No such file or directory

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home; git diff 4af7c04ab114153e88cd39cae06669ed8a003c9c...HEAD -- plugins tests
Exit: 0
Output:
    +    "cited_commands", "_cited",
         "_heredoc_end", "command_parts",
         "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
         "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
    @@ -2777,11 +2778,12 @@ def test_preview_cut_keeps_forty_lines(script: Path) -> None:
         assert cut == forty + "\n… 2 more lines, shown above"


    -def test_the_evidence_clone_mark_is_the_factorys() -> None:
    -    """305: the bare mark the evidence check reads a session's own checkout by is the one
    -    `_placeholders()` writes."""
    +def test_the_evidence_marks_are_the_factorys() -> None:
    +    """305, 544: the marks the evidence check reads a session's own checkout and a scratch
    +    directory by are the ones `_placeholders()` writes."""
         factory = _load("factory_clone_mark", FACTORY_PY)
         assert factory.evidence.BARE_CLONE == factory.run_records.CLONE_MARK
    +    assert factory.evidence.BARE_TMP == factory.run_records.TMP_MARK


     def test_the_bands_figures_are_autopilots(tmp_path) -> None:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home/.sdlc/work/544-failed-scratch-move-stays-home; sed -n '/^## Approach/,$p' intent.md; cat decisions.md decision.md findings.md build/round-2.directed.md
Exit: 0
Output:
    > never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
    > heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
    > ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
    > words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
    > or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
    > `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
    > line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
    > their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
    > ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
    > `## Evidence` section: each command on a `$ ` line, then the tail of its output.

    ## F1. [important] [correctness] the person's direction R1 in `decisions.md` isn't built.

    plugins/factory/scripts/evidence.py:861: the person's direction R1 in `decisions.md` isn't built. A cited `$ ` command that writes a heredoc and carries on after its `EOF` line still ends at `EOF`. I fed `cited_commands()` the shape `cat >

    Evidence: plugins/factory/scripts/evidence.py:861
    Class: code review, round 1
    Disposition: fixed
    By: code
    DIRECTED: R1

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home; git log --all --format='%h %s' --diff-filter=AM -- '.sdlc/work/540-*/build/round-1.behaviour.evidence.md' '.sdlc/work/540-*/reviews/round-1/behaviour.md' | head; ls <path-to-clone>/.claude/worktrees; git log --all --format='%h %s' -3 -- '.sdlc/work/542-*/reviews/land-1/behaviour.md' '.sdlc/work/542-*/build/land-1.behaviour.evidence.md'; sed -n '/^def _judged(tmp_path/,/^def test/p;/^def _tree_runs/,/^def test/p' tests/test_evidence_record.py; sed -n '/^def evidence_problems/,/^def _judged/p' plugins/factory/scripts/evidence.py; grep -n '^def _call\|^def _load\|^import\|^from\|^factory\|^NAME' -A3 tests/test_evidence_record.py | head -60
Exit: 0
Output:
    def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    9:from __future__ import annotations
    10-
    11:import json
    12:import re
    13:from pathlib import Path
    14-
    15:import pytest
    16:from factory_helpers import NAME, _build_report, _change, _git, _run, factory, sdlc
    17:from test_prompts import Case, _reviewed
    18:from test_prompts import factory as prompted
    19-
    20-STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-bash-calls.jsonl"
    21-SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "scripts"
    --
    664:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    665-    return {"command": command, "exit": exit, "why": why, "output": output}
    666-
    667-

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home; git log --all --format='%h %s' --name-only -- '.sdlc/work/540-*' | grep -E '^[0-9a-f]{7}|behaviour' | head -30; git log --all --format='%h %s' --name-only -- '.sdlc/work/542-*' | grep -E '^[0-9a-f]{7}|behaviour' | head -30
Exit: 0
Output:
    f714598b5 A written spec whose fenced example holds prompt lines reads as written
    .sdlc/work/540-fenced-prompts-arent-a-scaffold/build/round-1.behaviour.evidence.md
    .sdlc/work/540-fenced-prompts-arent-a-scaffold/reviews/round-1/behaviour.md
    .sdlc/work/540-fenced-prompts-arent-a-scaffold/runs/reviewer-behaviour.sessions
    6efa9fa65 Close 542-github-remote-through-ssh-alias
    .sdlc/work/542-github-remote-through-ssh-alias/build/land-1.behaviour.evidence.md
    .sdlc/work/542-github-remote-through-ssh-alias/build/round-1.behaviour.evidence.md
    .sdlc/work/542-github-remote-through-ssh-alias/build/round-2.behaviour.evidence.md
    .sdlc/work/542-github-remote-through-ssh-alias/reviews/land-1/behaviour.md
    .sdlc/work/542-github-remote-through-ssh-alias/reviews/round-1/behaviour.md
    .sdlc/work/542-github-remote-through-ssh-alias/reviews/round-2/behaviour.md
    .sdlc/work/542-github-remote-through-ssh-alias/runs/reviewer-behaviour.sessions
    6aa3d9ad6 A GitHub remote reached through an SSH host alias is known as GitHub's
    .sdlc/work/542-github-remote-through-ssh-alias/build/land-1.behaviour.evidence.md
    .sdlc/work/542-github-remote-through-ssh-alias/build/round-1.behaviour.evidence.md
    .sdlc/work/542-github-remote-through-ssh-alias/build/round-2.behaviour.evidence.md
    .sdlc/work/542-github-remote-through-ssh-alias/reviews/land-1/behaviour.md
    .sdlc/work/542-github-remote-through-ssh-alias/reviews/round-1/behaviour.md
    .sdlc/work/542-github-remote-through-ssh-alias/reviews/round-2/behaviour.md
    .sdlc/work/542-github-remote-through-ssh-alias/runs/reviewer-behaviour.sessions

### Call 7

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.do3iowLGTa

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home; grep -n 'vouched\|_own_folder' plugins/factory/scripts/evidence.py; sed -n '/^def _change(/,+30p;/^def _git(/,+8p' tests/factory_helpers.py; sed -n '/^def evidence_record(/,+14p' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    def _run(capsys, fn, *args) -> tuple[int, dict]:
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)
    def evidence_record(folder: Path, target: Path) -> Path | None:
        """The evidence record of the reply at `target` in change `folder`: `build/<kind>-<n>.md`'s is
        `build/<kind>-<n>.evidence.md`, `reviews/<kind>-<n>/<role>.md`'s is
        `build/<kind>-<n>.<role>.evidence.md` for a role that runs the change, `<kind>` `round`,
        `land` or `patch` (456). None for any other file."""
        m = REPLY_RE.match(target.relative_to(folder).as_posix())
        if not m or (m.group(1) == "build") == bool(m.group(4)):
            return None
        if m.group(4) and m.group(4) not in RUNS_THE_CHANGE:
            return None
        role = f".{m.group(4)}" if m.group(4) else ""
        return folder / "build" / f"{m.group(2)}-{m.group(3)}{role}.evidence.md"


    # The line breaks a record and a reply are read at (481): `\n`, and `\r\n` and `\r`, which a

### Call 9

Command:
    S=<tmp>/tmp.do3iowLGTa; mkdir "$S/base" && git archive 4af7c04ab114153e88cd39cae06669ed8a003c9c plugins scripts tests templates defaults guide .claude-plugin pyproject.toml | tar -x -C "$S/base" && cat > "$S/replay.py" <<'EOF'
    import json, re, subprocess, sys, tempfile
    from pathlib import Path

    code, repo = Path(sys.argv[1]), sys.argv[2]
    sys.path.insert(0, str(code / "tests"))
    from factory_helpers import _git, factory

    factory.vouched = lambda *a: True


    def git(*args):
        p = subprocess.run(["git", "-C", repo, *args], capture_output=True)
        return p.stdout.decode("utf-8", "replace") if p.returncode == 0 else None


    closes = [l.split(" ", 1) for l in git("log", "--format=%H %s", "--grep=^Close [0-9]").splitlines()]
    want = sys.argv[3:]
    tmp = Path(tempfile.mkdtemp())
    main = tmp / "repo"
    main.mkdir()
    _git(main, "init", "-q", "-b", "main")
    _git(main, "commit", "-q", "--allow-empty", "-m", "init")
    total = 0
    for sha, subject in closes:
        slug = subject.split()[1]
        if want and slug.split("-")[0] not in want:
            continue
        base = f".sdlc/work/{slug}"
        files = (git("ls-tree", "-r", "--name-only", f"{sha}^", "--", base) or "").split()
        replies = []
        for f in files:
            rel = f[len(base) + 1 :]
            m = re.match(r"(?:build/(round|land|patch)-(\d+)\.md|reviews/(round|land|patch)-(\d+)/behaviour\.md)$", rel)
            if m:
                replies.append((rel, "builder" if m.group(1) else "behaviour"))
        if not replies:
            continue
        tree = main / ".claude" / "worktrees" / slug
        _git(main, "worktree", "add", "-q", str(tree), "-b", slug)
        folder = tree / base
        for rel, role in replies:
            path = folder / rel
            record = factory.evidence.evidence_record(folder, path)
            text = git("show", f"{sha}^:{base}/{record.relative_to(folder).as_posix()}")
            if text is None:
                continue
            for p, t in ((path, git("show", f"{sha}^:{base}/{rel}")), (record, text)):
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(t, encoding="utf-8", newline="\n")
            total += 1
            found = factory.evidence.evidence_problems(tree, folder, path, role)
            if found:
                print(slug, rel, len(found))
                if want:
                    for x in found:
                        print("    ", x[:200])
    print("replies judged:", total, file=sys.stderr)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 10

Command:
    uv run --group dev python <tmp>/tmp.do3iowLGTa/replay.py <tmp>/tmp.do3iowLGTa/base "$PWD" 540 542
Exit: 0
Output:
    replies judged: 7
    542-github-remote-through-ssh-alias reviews/land-1/behaviour.md 1
         reviews/land-1/behaviour.md: `S=/tmp/sdlc542-behaviour-land1-third; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n HostName github.com\nHost gitlab-work\n HostName gitlab.com\n' > "
    540-fenced-prompts-arent-a-scaffold reviews/round-1/behaviour.md 1
         reviews/round-1/behaviour.md: `cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a

### Call 11

Command:
    uv run --group dev python <tmp>/tmp.do3iowLGTa/replay.py "$PWD" "$PWD" 540 542
Exit: 0
Output:
    replies judged: 7

### Call 12

Command:
    uv run --group dev python <tmp>/tmp.do3iowLGTa/replay.py <tmp>/tmp.do3iowLGTa/base "$PWD" > <tmp>/tmp.do3iowLGTa/base.txt
Exit: 0
Output:
    replies judged: 1080

### Call 13

Command:
    uv run --group dev python <tmp>/tmp.do3iowLGTa/replay.py "$PWD" "$PWD" > <tmp>/tmp.do3iowLGTa/head.txt
Exit: 0
Output:
    replies judged: 1080

### Call 14

Command:
    uv run --group dev pytest -q -n 1 tests/test_evidence_record.py::test_a_citation_going_on_after_its_heredoc_names_its_call tests/test_evidence_record.py::test_output_pasted_under_a_heredoc_citation_breaks_nothing tests/test_evidence_record.py::test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_modules.py::test_the_evidence_marks_are_the_factorys
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 8.65s

### Call 15

Command:
    cd <tmp>/tmp.do3iowLGTa; wc -l base.txt head.txt; echo ONLY-BASE; comm -23 <(sort base.txt) <(sort head.txt); echo ONLY-HEAD; comm -13 <(sort base.txt) <(sort head.txt)
Exit: 0
Output:
          27 base.txt
          25 head.txt
          52 total
    ONLY-BASE
    540-fenced-prompts-arent-a-scaffold reviews/round-1/behaviour.md 1
    542-github-remote-through-ssh-alias reviews/land-1/behaviour.md 1
    ONLY-HEAD
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home

