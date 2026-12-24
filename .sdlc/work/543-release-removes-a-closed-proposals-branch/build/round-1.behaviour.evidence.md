# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b40a2950-232d-4028-990d-46e8dfdecc59
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/.sdlc/work/543-release-removes-a-closed-proposals-branch && ls -R . && cat intent.md spec.md checks.md decisions.md 2>/dev/null; cat build/round-1.gate.md
Exit: 0
Output:
    the release's record, `RELEASE_RECORD` in the git common dir, with the commit it pushed
    (`pushed`). When that pull request is closed without merging, and the person then makes the release
    locally, `_release_pr()` in `scripts/closing.py` reads the record as `begins` and returns None. It
    does that when the base branch's `[git] land` is back at `local`, and `cmd_release()` then makes
    the release on the base branch as it always did.

    Nothing in that path deletes `sdlc-release` from the remote, and nothing tells the person it is
    still there. Once the record is gone, the next release through a pull request reads the branch's
    tip as a commit release didn't push. `_release_foreign()` then refuses with "holds commits release
    didn't push, which it never overwrites", and names a `git push --delete` for the person to run by
    hand. That is a stop for a branch the plugin itself pushed, and the person has to judge whether the
    commit on it is safe to throw away.

    Left undone by 534-release-through-a-pull-request, carried forward when it landed (its `notes.md`).

    ## Outcome

    - After a release whose pull request was closed unmerged is made another way, `sdlc-release` is
    ...
    </persisted-output>

### Call 2

Command:
    git status --short && git log --oneline -5 && git diff main...HEAD --stat && echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/release/SKILL.md
     M skills/release/pull-request.md
     M tests/test_modules.py
     M tests/test_release_pull_request.py
     M tests/test_skills.py
    ?? .sdlc/work/543-release-removes-a-closed-proposals-branch/
    de565e71 Close 538-train-print-reads-untracked-files
    1c829fc8 A train retries a refused change once a file in its uncommitted folder is fixed
    24055f1d Close 535-checkout-from-remote
    db9e8620 A change in review can be picked up on another machine from its remote branch
    e3861269 Close 534-release-through-a-pull-request
    SDLC_CPUS=1

### Call 3

Command:
    git diff -- scripts skills tests/test_modules.py tests/test_skills.py
Exit: 0
Output:
             rules = [r for r in _bash_rules(skill) if "push" in r]
             pushes = [c for c in _block_commands(_skill_text(skill)) if "git push" in c]
    @@ -876,6 +900,9 @@ def test_only_the_named_steps_push() -> None:
         assert _callers_of(sources, "_close_pr") == {"cmd_close"}
         assert _callers_of(sources, "_propose_release") == {"_release_pr"}
         assert _callers_of(sources, "_release_pr") == {"cmd_release"}
    +    drops = _callers_of(sources, "_drop_release_branch")
    +    assert drops == {"_finish_release", "_leave_proposal"}, drops
    +    assert _callers_of(sources, "_leave_proposal") == {"cmd_release"}

         # Close pushes in its own `push` step (172), which only its run of the steps calls, once
         # `_close_preview()` has read `git.push` through `_push_plan()`. Release pushes the tags of one
    @@ -884,7 +911,7 @@ def test_only_the_named_steps_push() -> None:
         assert callers == {"cmd_publish", "_step_push", "cmd_release", "_push_tags"}, callers
         assert _callers_of(sources, "_push_tags") == {"_finish_release"}
         assert _callers_of(sources, "_step_push") == {"_run_close_steps"}
    -    for name in ("_close_preview", "_release_plan", "_push_tags"):
    +    for name in ("_close_preview", "_release_plan", "_push_tags", "_leave_proposal"):
             text = _defining(sources, name)
             assert "_push_plan(" in _function(text, name), f"{name} pushes without git.push"

### Call 4

Command:
    git diff -- tests/test_release_pull_request.py docs AGENTS.md
Exit: 0
Output:
    +    made = _record(root)["commit"]
    +    assert _branch(remote) == made == _git(root, "rev-parse", REF) != left
    +
    +
    +def test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal(
    +    tmp_path, fake, remote, capsys
    +) -> None:
    +    """543 R11: a teammate's commit on the branch a closed release left is refused, listed alone,
    +    and never overwritten."""
    +    root, _, _ = _closed(tmp_path, capsys, fake)
    +    assert "branch_left" in _release(root, capsys)[1]
    +    theirs = pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
    +    _back_to_pr(root)
    +    _refused(root, capsys, "never overwrites", check_only=True)
    +    out = _refused(root, capsys, "A fixup", "never overwrites")
    +    assert "Release 0.5.0" not in " ".join(out["refusals"]), "release's own commit isn't theirs"
    +    assert _branch(remote) == theirs and _record(root) is None and _open(fake) == []


     # ---------------------------------------------------------------- units

### Call 5

Command:
    grep -n "^def \(test_a_closed\|_propose\|_closed\|_host\|_release\|_check\|_gh\)\|^def \w*(.*tmp_path\|^@pytest.fixture" -A1 tests/test_release_pull_request.py | head -80; cat .sdlc/work/543-*/notes.md .sdlc/work/543-*/build/round-1.md; cat .sdlc/work/543-*/runs/owed.md
Exit: 0
Output:
    $ ! git grep -n -e "only where the repo lands through a pull" -e "both gone with the release, and a" -- AGENTS.md README.md docs scripts skills tests
    ```

    The gate's one failure is fixed. `test_a_leftover_never_stops_a_local_release` took a `monkeypatch` fixture it never used, and `tests/test_suite_shape.py` refuses that. I removed the argument.

    Nothing else changed: no script, skill or doc, and what the test checks is the same, so the broken runs from the last report still stand. `plan.md` and `notes.md` are unchanged too.

    The failed test now passes, along with the rest of its file and all of `tests/test_release_pull_request.py` (124 tests), and lint is clean. I didn't rerun the whole suite, since the gate does that next. In the failed attempt, this was the o

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_release_pull_request.py
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    ```
    NEXT: review
    ROUND: 1
    OWED: supervisor
    BY: verdicts
    AT: 2026-12-23T15:08:55Z

### Call 6

Command:
    sed -n 1,148p tests/test_release_pull_request.py; grep -n "def fake\|def remote\|def _bare\|def _shut\|def _open\|FAKE_GH\|setenv\|def _yes" -A3 tests/test_pull_request.py tests/test_release_pull_request.py | head -90
Exit: 0
Output:
    tests/test_pull_request.py:1708:        m.setenv("FAKE_GH_FAIL_PR", "view")
    tests/test_pull_request.py-1709-        code, out = _dropped(root, tree, branch, capsys)
    tests/test_pull_request.py-1710-        assert code == 1 and "couldn't be read" in " ".join(out["refusals"])
    tests/test_pull_request.py-1711-    n = fake()["prs"][0]["number"]
    --
    tests/test_pull_request.py:2402:        m.setenv("GIT_AUTHOR_DATE", "2026-12-01T10:00:00+00:00")
    tests/test_pull_request.py-2403-        _, branch = _proposed(root, capsys, monkeypatch)
    tests/test_pull_request.py-2404-    now[0] = "second"
    tests/test_pull_request.py-2405-    was = _git(remote, "show", "-s", "--format=%aI%n%B", branch)
    --
    tests/test_pull_request.py:2610:        m.setenv("GIT_AUTHOR_DATE", "2027-01-03T09:00:00+00:00")
    tests/test_pull_request.py-2611-        _, branch = _proposed(root, capsys, monkeypatch)
    tests/test_pull_request.py-2612-    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    tests/test_pull_request.py-2613-    _merge(tmp_path, remote, fake, branch)
    --
    tests/test_pull_request.py:2783:def _open_deploy(root: Path) -> None:
    tests/test_pull_request.py-2784-    sdlc._write_deploy_record(root, "000-earlier", {"state": "stopped", "command": "x", "exit": 1})
    tests/test_pull_request.py-2785-
    tests/test_pull_request.py-2786-
    --

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k 'closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or record_missed or no_pull_request_keeps or next_proposal or failed_proposal or stray_file'
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed, 88 deselected in 44.98s

### Call 8

Command:
    ls tests/conftest.py && grep -n "def gh\b\|def gh(\|import.*gh\|^from\|^import" tests/conftest.py tests/test_pull_request.py | head -30
Exit: 0
Output:
    tests/conftest.py:6:import os
    tests/conftest.py:7:import subprocess
    tests/conftest.py:8:import sys
    tests/conftest.py:9:from pathlib import Path
    tests/conftest.py:10:from types import ModuleType
    tests/conftest.py:12:import pytest
    tests/conftest.py:300:import json, os, sys
    tests/conftest.py:582:def gh(tmp_path: Path, monkeypatch):
    tests/conftest.py:610:import json, os, re, sys
    tests/test_pull_request.py:5:from __future__ import annotations
    tests/test_pull_request.py:7:import ast
    tests/test_pull_request.py:8:import importlib.util
    tests/test_pull_request.py:9:import json
    tests/test_pull_request.py:10:import os
    tests/test_pull_request.py:11:import re
    tests/test_pull_request.py:12:import subprocess
    tests/test_pull_request.py:13:from datetime import date
    tests/test_pull_request.py:14:from pathlib import Path
    tests/test_pull_request.py:16:import intents
    tests/test_pull_request.py:17:import pytest

### Call 9

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/test_e2e.py" <<'EOF'
    import json, subprocess
    from pathlib import Path
    import test_release_pull_request as t

    SCRIPT = str(Path(t.__file__).resolve().parent.parent / "scripts" / "sdlc.py")

    def cli(root, *args):
        p = subprocess.run(["uv", "run", "--quiet", "--script", SCRIPT, "release", *args],
                           cwd=root, capture_output=True, text=True)
        out = json.loads(p.stdout)
        print("\n$ release", *args, "-> exit", p.returncode)
        print(json.dumps({k: out[k] for k in ("state", "question", "leftover", "done", "skipped",
                          "branch_left", "refusals", "push") if k in out}, indent=1))
        return out

    def heads(remote):
        print("remote refs:\n" + t._refs(remote))

    def flow(tmp_path, fake, remote, delete):
        root = t._repo(tmp_path)
        shown = cli(root, "--check")
        cli(root, "--approved", shown["approves"])
        t._shut(fake)
        t._set_config(root, t._config("local"))
        heads(remote)
        shown = cli(root, "--check")
        cli(root, *(["--approved", shown["leftover"]["approves"]] if delete else []))
        heads(remote)
        print("ref here:", t.REF in t._refs(root), "record:", t._record(root))
        t._back_to_pr(root)
        shown = cli(root, "--check")
        cli(root, "--approved", shown["approves"])
        heads(remote)

    def test_deleted(tmp_path, fake, remote):
        flow(tmp_path, fake, remote, True)

    def test_left(tmp_path, fake, remote):
        flow(tmp_path, fake, remote, False)
    EOF
    PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider -p conftest --rootdir "$S" -c /dev/null "$S/test_e2e.py"
Exit: 1
Output:
      <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/tests/test_release.py:760: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to
        @pytest.mark.portable

    tests/test_release.py:769
      <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/tests/test_release.py:769: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to
        @pytest.mark.portable

    tests/test_release.py:775
      <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/tests/test_release.py:775: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to
        @pytest.mark.portable

    tests/test_release.py:783
      <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/tests/test_release.py:783: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to
        @pytest.mark.portable

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    =========================== short test summary info ============================
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.lmiTpzCZbt/test_e2e.py::test_deleted
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.lmiTpzCZbt/test_e2e.py::test_left
    8 warnings, 2 errors in 3.44s

### Call 10

Command:
    S=<tmp>/tmp.lmiTpzCZbt && printf '\nfake, remote = t.fake, t.remote\n' >> "$S/test_e2e.py" && PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev/null "$S/test_e2e.py"
Exit: 0
Output:
     "done": [
      "version files",
      "commit",
      "push branch",
      "pull request"
     ],
     "skipped": [],
     "refusals": [],
     "push": {
      "on": true,
      "remote": "origin"
     }
    }
    remote refs:
    refs/heads/main 979029c7e5cace53385b07cb9f0aa207c1894966
    refs/heads/sdlc-release 4e752fd9b16ac3d0d90c3c3dc4919a8e81c4fb84
    refs/tags/v0.4.2 9698272415ec19895570a91fc203e6c2884d1645
    refs/tags/v0.5.0 3fd132058a766bb0f894e872a40046f77b3e41fb
    .
    2 passed in 17.33s

## Run 2

Session: f8093b8b-12fc-4926-b834-a0b15ad6bf46
Task: mend
Replaced: 738a7fa7b32ceb1e

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/.sdlc/work/543-release-removes-a-closed-proposals-branch && ls -R . && cat intent.md spec.md checks.md decisions.md 2>/dev/null; cat build/round-1.gate.md
Exit: 0
Output:
    # 543 — Release removes the sdlc-release branch a closed pull request left behind

    ## Problem

    A release through a pull request pushes its commit to `sdlc-release` on `release.remote` and keeps
    the release's record, `RELEASE_RECORD` in the git common dir, with the commit it pushed
    (`pushed`). When that pull request is closed without merging, and the person then makes the release
    locally, `_release_pr()` in `scripts/closing.py` reads the record as `begins` and returns None. It
    does that when the base branch's `[git] land` is back at `local`, and `cmd_release()` then makes
    the release on the base branch as it always did.

    Nothing in that path deletes `sdlc-release` from the remote, and nothing tells the person it is
    still there. Once the record is gone, the next release through a pull request reads the branch's
    tip as a commit release didn't push. `_release_foreign()` then refuses with "holds commits release
    didn't push, which it never overwrites", and names a `git push --delete` for the person to run by
    hand. That is a stop for a branch the plugin itself pushed, and the person has to judge whether the
    commit on it is safe to throw away.

    ...
    </persisted-output>

### Call 2

Command:
    find "${TMPDIR:-/tmp}" /private/tmp /tmp -maxdepth 3 -name test_e2e.py 2>/dev/null
Exit: 0
Output:
    <tmp>/tmp.lmiTpzCZbt/test_e2e.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k 'closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or record_missed or no_pull_request_keeps or next_proposal or failed_proposal or stray_file'
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed, 88 deselected in 48.81s

### Call 4

Command:
    S=<tmp>/tmp.lmiTpzCZbt && printf '\nfake, remote = t.fake, t.remote\n' >> "$S/test_e2e.py" && PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev/null "$S/test_e2e.py"
Exit: 0
Output:
     "done": [
      "version files",
      "commit",
      "push branch",
      "pull request"
     ],
     "skipped": [],
     "refusals": [],
     "push": {
      "on": true,
      "remote": "origin"
     }
    }
    remote refs:
    refs/heads/main ff3908ab10f52fafdcd64f851dcf4d318448359c
    refs/heads/sdlc-release befc7e71df9f101c478d1d7c4a8b0ad30cabca2e
    refs/tags/v0.4.2 a4cb30ca0454f14b9d9eec026a9b0600cb482d2d
    refs/tags/v0.5.0 98854dcf0624f3f3960ee0a0c310a0abf30f46f2
    .
    2 passed in 10.40s

### Call 5

Command:
    git diff main...HEAD -- AGENTS.md docs/REFERENCE.md; git diff main...HEAD -- scripts/closing.py | head -60; git status --porcelain
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/release/SKILL.md
     M skills/release/pull-request.md
     M tests/test_modules.py
     M tests/test_release_pull_request.py
     M tests/test_skills.py
    ?? .sdlc/work/543-release-removes-a-closed-proposals-branch/

### Call 6

Command:
    git diff HEAD -- AGENTS.md docs/REFERENCE.md scripts/closing.py
Exit: 0
Output:
    @@ -4195,7 +4266,9 @@ def _forget_release(main: Path, report: dict) -> None:
         except OSError as e:
             report["proposal_left"] = f"its record couldn't be removed: {e}"
         ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
    -    if sdlc._git(main, "rev-parse", "--verify", "-q", ref):
    +    if keep:
    +        sdlc._git(main, "update-ref", ref, keep)
    +    elif sdlc._git(main, "rev-parse", "--verify", "-q", ref):
             sdlc._git(main, "update-ref", "-d", ref)


    @@ -4230,6 +4303,8 @@ def _release_question(r: _ReleasePr) -> str:
         elif entry.get("number"):
             asked = f"{subject} again, in place of the {entry['subject']} {pr} proposes: "
             how = f"with a lease and update {pr}, into {base}"
    +    elif not entry and r.remote_branch:
    +        how = f"in place of `{r.remote_branch[:7]}`, which an earlier release left there, {how}"
         asked += f"set it in {' and '.join(files)}, " if len(units) == 1 else (
             f"set them in {' and '.join(files)}, ")  # fmt: skip
         asked += "".join(f"run {command}, " for command in ran)

