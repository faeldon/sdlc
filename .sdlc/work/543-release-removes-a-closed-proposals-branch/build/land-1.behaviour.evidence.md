# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0265dfaa-1f14-4645-afbc-9d7ec2b4d58d
Task: land-review

### Call 1

Command:
    ls -R .sdlc/work/543-release-removes-a-closed-proposals-branch && git status --short | head && git diff --stat 8fddd359b1f1d7b991dd9cb63238f221744c7a04...HEAD && echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../runs/session-start.jsonl                       |   13 +
     .../runs/spec-draft.md                             |  274 ++++
     .../runs/spec-questions.md                         |   18 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  274 ++++
     AGENTS.md                                          |   12 +-
     docs/REFERENCE.md                                  |   18 +-
     scripts/closing.py                                 |  134 +-
     scripts/sdlc.py                                    |   54 +-
     skills/release/SKILL.md                            |   17 +-
     skills/release/pull-request.md                     |    3 +-
     tests/test_modules.py                              |    2 +-
     tests/test_release_pull_request.py                 |  414 ++++-
     tests/test_skills.py                               |   35 +-
     70 files changed, 5321 insertions(+), 60 deletions(-)
    SDLC_CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/.sdlc/work/543-release-removes-a-closed-proposals-branch && cat intent.md checks.md decisions.md build/land-1.gate.md reviews/round-2/behaviour.md
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 3

Command:
    cat .sdlc/work/543-release-removes-a-closed-proposals-branch/spec.md
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 303s, so the command didn't run

### Call 4

Command:
    git diff 8fddd359b1f1d7b991dd9cb63238f221744c7a04...HEAD -- scripts skills AGENTS.md docs tests/test_skills.py tests/test_modules.py
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 5

Command:
    git diff 8fddd359b1f1d7b991dd9cb63238f221744c7a04...HEAD -- scripts skills AGENTS.md docs tests/test_skills.py tests/test_modules.py
Exit: 0
Output:
    -  request: by close's `_propose()`, for the change's own branch alone, and by release's
    -  `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the second
    -  deletes. Each names in its lease the exact commit expected there, and the base branch is always
    -  refused. Ship never pushes.
    +  asks. `_push_change()`, the one forced push, is called only for what lands, or was proposed,
    +  through a pull request: by close's `_propose()`, for the change's own branch alone, and by
    +  release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the
    +  second deletes: once a release has merged, or, in the local release made after its pull request
    +  was closed unmerged (`_leave_proposal()`), when `git.push` names release and the question named
    +  the deletion. Each names in its lease the exact commit expected there, and the base branch is
    +  always refused. Ship never pushes.
     - **Narrow `allowed-tools`** (`tests/test_skills.py`): a skill's `allowed-tools` *grants* each tool
       without a prompt for the turn that runs it; it restricts nothing. So no skill lists plain `Bash`:
       each lists a `Bash(...)` rule per command it runs, written exactly as the skill runs it (quotes
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index 043e2b29..185ecc13 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    ...
    </persisted-output>

### Call 6

Command:
    grep -nE '^def |^class |^@pytest.fixture|^from|^import' tests/test_release_pull_request.py | head -90; mktemp -d
Exit: 0
Output:
    941:def test_a_refused_tag_push_never_fails_the_release(tmp_path, fake, remote, capsys) -> None:
    956:def test_a_branch_that_can_t_be_deleted_is_left(tmp_path, fake, remote, capsys, why) -> None:
    985:def test_a_finish_stopped_anywhere_is_finished_once(
    1009:def test_a_remake_that_never_went_still_finishes_what_merged(
    1032:def _shut(fake) -> int:
    1039:def test_a_closed_pull_request_is_proposed_afresh_on_a_yes(
    1058:def test_a_closed_pull_request_reopened_is_waited_on_again(tmp_path, fake, remote, capsys) -> None:
    1070:def _closed(tmp_path: Path, capsys, fake, config: str | None = None) -> tuple[Path, str, int]:
    1080:def _branch(remote: Path) -> str | None:
    1086:def _removed_by_its_command(root: Path, remote: Path, said: str) -> None:
    1094:def _made_here(root: Path) -> None:
    1100:def test_a_closed_one_with_the_key_at_local_is_released_here(
    1114:def test_a_closed_one_s_branch_is_deleted_on_the_yes_that_named_it(
    1137:def test_a_commit_somebody_pushed_is_never_deleted(
    1179:def test_only_their_commits_are_listed(tmp_path, fake, remote, capsys, monkeypatch, how) -> None:
    1211:def test_no_branch_is_deleted_without_its_yes(tmp_path, fake, remote, capsys, key) -> None:
    1222:def test_git_push_off_deletes_nothing(tmp_path, fake, remote, capsys) -> None:
    1239:def test_a_remote_that_refuses_deletions_keeps_the_branch(tmp_path, fake, remote, capsys) -> None:
    1253:def test_a_leftover_never_stops_a_local_release(tmp_path, fake, remote, capsys, why) -> None:
    <tmp>/tmp.60yl9aBpvY

### Call 7

Command:
    S=<tmp>/tmp.60yl9aBpvY; cat > "$S/test_run.py" <<'EOF'
    import json, os, subprocess
    from pathlib import Path
    import pytest
    import test_release_pull_request as t

    fake, remote = t.fake, t.remote
    SCRIPT = str(Path(os.environ["WT"]) / "scripts" / "sdlc.py")

    def cli(root, *args):
        env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "PYTHONPATH")}
        p = subprocess.run(["uv", "run", "--quiet", "--script", SCRIPT, "release", *args], cwd=root,
                           capture_output=True, text=True, env=env)
        print(f"  $ release {' '.join(args)} -> exit {p.returncode}")
        out = json.loads(p.stdout)
        for k in ("state", "leftover", "question", "done", "skipped", "branch_left", "refusals", "untracked"):
            if out.get(k):
                print(f"    {k}: {out[k]}")
        return p.returncode, out

    def refs(root, remote):
        print("    remote branch:", t._branch(remote), "| kept ref:",
              [l for l in t._refs(root).splitlines() if "proposed" in l], "| record:", bool(t._record(root)))

    @pytest.mark.parametrize("how", ["yes", "no", "theirs"])
    def test_closed(tmp_path, fake, remote, capsys, how):
        print(f"\n=== {how}")
        root = t._repo(tmp_path)
        _, s = cli(root, "--check"); cli(root, "--approved", s["approves"])
        left, n = t._record(root)["commit"], t._shut(fake)
        t._set_config(root, t._config("local"))
        if how == "theirs":
            clone = t.pr._teammate(tmp_path, remote)
            t.pr._push_theirs(clone, t.BRANCH, {"a.txt": "x"}, "Their fixup")
        before = (t._refs(root), t._refs(remote))
        _, s = cli(root, "--check")
        print("    check wrote nothing:", before == (t._refs(root), t._refs(remote)))
        key = s["leftover"]["approves"]
        cli(root, *(["--approved", key] if how == "yes" else []))
        print("    left commit:", left); refs(root, remote)
        t._back_to_pr(root)
        t._land(root, "002-next")
        _, s = cli(root, "--check")
        cli(root, *(["--approved", s["approves"]] if s.get("approves") else []))
        refs(root, remote)

    def test_nit(tmp_path, fake, remote, capsys):
        print("\n=== after_bump stages a new file, prepare fails")
        ok = tmp_path / "ok"
        more = t.VERSIONS + f"after_bump = 'echo x > gen.txt && git add gen.txt'\nprepare = 'test -f {ok}'\n"
        root = t._repo(tmp_path, t._config(more=more))
        _, s = cli(root, "--check"); cli(root, "--approved", s["approves"])
        print("    gen.txt there:", (root / "gen.txt").exists(), "| status:", repr(t._git(root, "status", "--porcelain")))
        ok.write_text("", encoding="utf-8")
        _, s = cli(root, "--check"); cli(root, "--approved", s["approves"])
        refs(root, remote)
    EOF
    export WT="$PWD"; PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev/null "$S/test_run.py"
Exit: 0
Output:
        remote branch: 55d5f1d5c7f5b193ffbcdd8cd3819734545b8ef4 | kept ref: ['refs/sdlc/proposed/sdlc-release 7a32dbcf7d834c1fb7046777aac3dc43f1ad7655'] | record: False
    .
    === after_bump stages a new file, prepare fails
      $ release --check -> exit 0
        question: Release 0.5.0: set it in pkg.json, run echo x > gen.txt && git add gen.txt, run test -f <tmp>/pytest-of-<user>/pytest-5267/test_nit0/ok, commit "Release 0.5.0" with these n
        skipped: ['version files (--check)', 'after bump (--check)', 'prepare (--check)', 'commit (--check)', 'push branch (--check)', 'pull request (--check)']
      $ release --approved efed4267b0fe6f10 -> exit 1
        done: ['version files', 'after bump']
        skipped: ['prepare']
        refusals: ['prepare failed: release.prepare exited 1: no output']
        gen.txt there: False | status: ''
      $ release --check -> exit 0
        question: Release 0.5.0: set it in pkg.json, run echo x > gen.txt && git add gen.txt, run test -f <tmp>/pytest-of-<user>/pytest-5267/test_nit0/ok, commit "Release 0.5.0" with these n
        skipped: ['version files (--check)', 'after bump (--check)', 'prepare (--check)', 'commit (--check)', 'push branch (--check)', 'pull request (--check)']
      $ release --approved efed4267b0fe6f10 -> exit 0
        state: proposed
        done: ['version files', 'after bump', 'prepare', 'commit', 'push branch', 'pull request']
        remote branch: fceaf2ef08e8e1b14bfa74b7d34c16bc9ebfe49b | kept ref: ['refs/sdlc/proposed/sdlc-release fceaf2ef08e8e1b14bfa74b7d34c16bc9ebfe49b'] | record: True
    .
    4 passed in 83.98s (0:01:23)

### Call 8

Command:
    S=<tmp>/tmp.60yl9aBpvY; WT="$PWD" PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev/null "$S/test_run.py"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 62.29s (0:01:02)

