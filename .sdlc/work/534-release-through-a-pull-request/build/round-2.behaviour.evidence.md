# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 10aa74a0-9c71-493c-b973-bdd7f7071f4f
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request/.sdlc/work/534-release-through-a-pull-request && ls -R . && cat intent.md spec.md decisions.md checks.md; cat reviews/round-1/behaviour.md build/round-2.gate.md
Exit: 0
Output:
    origin: self
    ---

    # 534 — Release lands through a pull request when the repo lands changes that way

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    527-land-through-a-pull-request taught `/sdlc:close` to land a change through a pull request when
    the base branch's `[git] land` is `"pr"` (`_through_pr()` in `scripts/closing.py`), so a team that
    protects its base branch can still land changes. Release can't follow. `cmd_release()` in
    `scripts/sdlc.py` commits the version bump (`Release X.Y.Z`) on the base branch in the main
    checkout and tags it there, and `_push_plan()` pushes the base branch and the tag together. On a
    protected base branch that push is refused, so a PR-mode repo can land every change and still
    can't cut a release, short of someone pushing past the protection by hand. And if the bump commit
    ever reached the remote another way, by a squash or a merge commit, the local tag would name a
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request && git status --short; echo "$SDLC_CPUS"; cat tests/test_release_pull_request.py | sed -n 1,200p; grep -nE '^def |^class |^from|^import|fixture' tests/test_pull_request.py | head -80
Exit: 0
Output:
    635:def test_an_unshipped_change_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    642:def _teammate(tmp_path: Path, bare: Path, name: str = "theirs") -> Path:
    649:def _push_theirs(clone: Path, branch: str, files: dict[str, str], subject: str) -> str:
    662:def test_a_held_id_the_base_gives_away_is_filed_under_the_next(
    695:def test_two_clashes_take_two_ids(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    707:def test_the_forced_push_reaches_a_change_s_own_branch_only(tmp_path) -> None:
    729:def test_a_commit_close_didn_t_push_is_never_overwritten(
    752:def test_a_commit_that_arrives_before_the_push_is_refused_by_the_lease(
    772:class Stopped(Exception):
    778:def test_a_rerun_resumes_from_any_stop(
    803:def _once(root: Path, remote: Path, branch: str, fake, ran: tuple[int, dict]) -> None:
    816:def test_a_rerun_after_the_pull_request_went_unrecorded(
    844:def test_a_failed_push_or_call_is_reported_and_loses_nothing(
    869:def _merge(tmp_path: Path, bare: Path, fake, branch: str, how: str = "rebase") -> str:
    906:def _proposed(root, capsys, monkeypatch, slug: str = "thing", **more) -> tuple[Path, str]:
    914:def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    931:def test_auto_merge_left_off_is_tried_once_then_said(
    950:def test_an_unreadable_pull_request_stops_the_run(
    963:def test_a_second_change_is_refreshed_after_the_first_merges(
    991:def test_only_another_ship_measures_the_change_again(

### Call 3

Command:
    ls /private/var/folders/*/*/T/tmp.YEGrHYOD4c /tmp/tmp.YEGrHYOD4c "$TMPDIR"/tmp.YEGrHYOD4c 2>&1
Exit: 1
Output:
    bin
    gh.json
    github
    github.com
    merge.py
    more.py
    repo
    run.sh
    setup.py

    <tmp>//tmp.YEGrHYOD4c:
    bin
    gh.json
    github
    github.com
    merge.py
    more.py
    repo
    run.sh
    setup.py

### Call 4

Command:
    cd "$TMPDIR"/tmp.YEGrHYOD4c && cat setup.py run.sh merge.py more.py
Exit: 0
Output:
    if how == "rebase":
        git("cherry-pick", head)
    else:
        git("merge", "--squash", "-q", head)
        git("commit", "-q", "-m", git("log", "-1", "--format=%s", head) + " (#2)")
    git("push", "-q", "origin", "main")
    state = json.loads((s / "gh.json").read_text(encoding="utf-8"))
    pr = next(p for p in state["prs"] if p["headRefName"] == "sdlc-release" and p["state"] == "OPEN")
    pr.update(state="MERGED", headRefOid=head, mergeCommit={"oid": git("rev-parse", "main")})
    (s / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    print(how, git("log", "-1", "--format=%H %s"))
    import shutil, subprocess, sys
    s, wt = sys.argv[2], sys.argv[1]
    src = open(f"{s}/setup.py", encoding="utf-8").read()
    src = src.replace('(s / "bin").mkdir()', 'if 0: pass').split('(s / "bin" / "gh")')[0] + \
        'repo, bare = s / "repo", s / "github.com" / "o" / "r.git"\nintent = const("tests/test_release.py", "INTENT")\n' + \
        src[src.index("def land("):]
    sys.argv = ["x", wt, s, "more"]
    exec(compile(src, "more", "exec"), {"__name__": "__main__"})
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request

### Call 5

Command:
    W=<path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; O="$TMPDIR"/tmp.YEGrHYOD4c; S=$(mktemp -d); cp "$O"/setup.py "$O"/merge.py "$S"/; sed "s#${O##*/}#${S##*/}#g" "$O"/run.sh > "$S"/run.sh; cat "$S"/run.sh; echo "$S"; echo "$W"
Exit: 0
Output:
    #!/bin/sh
    export PATH="<tmp>/tmp.O3Q4vVQO4o/bin:$PATH" FAKE_GH_STATE="<tmp>/tmp.O3Q4vVQO4o/gh.json" FAKE_GH_REMOTE="<tmp>
    cd "<tmp>/tmp.O3Q4vVQO4o/repo" && exec uv run --quiet --script "<path-to-clone>/.claude/worktrees/534-release-through-a-pull-request/scripts/sdlc.py" "$@"
    <tmp>/tmp.O3Q4vVQO4o
    <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request

### Call 6

Command:
    python3 "$TMPDIR"/tmp.O3Q4vVQO4o/setup.py "$PWD" "$TMPDIR"/tmp.O3Q4vVQO4o && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check
Exit: 0
Output:
      "done": [],
      "skipped": [
        "version files (--check)",
        "changelog (--check)",
        "commit (--check)",
        "push branch (--check)",
        "pull request (--check)"
      ],
      "undo": null,
      "push": {
        "on": true,
        "remote": "origin"
      },
      "land": "pr",
      "state": null,
      "asks": true,
      "question": "Release 0.5.0: set it in pkg.json and CHANGELOG.md, commit \"Release 0.5.0\" with these notes on a branch of its own, push it to origin as sdlc-release and open a pull request into main, which GitHub merges by rebase once its
      "approves": "e6f2af955d49f4b5",
      "preview": "Tag, once merged: v0.5.0\nFiles: pkg.json, CHANGELOG.md\n\n- 001 A thing (minor) #1"
    }

### Call 7

Command:
    echo "# mine" > "$TMPDIR"/tmp.O3Q4vVQO4o/repo/CHANGELOG.md; sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check | tail -14; cat "$TMPDIR"/tmp.O3Q4vVQO4o/repo/CHANGELOG.md; rm "$TMPDIR"/tmp.O3Q4vVQO4o/repo/CHANGELOG.md
Exit: 0
Output:
        "version files (--check)",
        "changelog (--check)",
        "commit (--check)",
        "push branch (--check)",
        "pull request (--check)"
      ],
      "undo": null,
      "push": {
        "on": true,
        "remote": "origin"
      },
      "land": "pr",
      "state": null
    }
    # mine

### Call 8

Command:
    echo "# mine" > "$TMPDIR"/tmp.O3Q4vVQO4o/repo/CHANGELOG.md; sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check | grep -A4 '"refusals"'; rm "$TMPDIR"/tmp.O3Q4vVQO4o/repo/CHANGELOG.md
Exit: 0
Output:
      "refusals": [
        "CHANGELOG.md isn't committed on main, and the release would take it off the disk: commit it there or move it away, and release again"
      ],
      "done": [],
      "skipped": [

### Call 9

Command:
    sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --approved e6f2af955d49f4b5 | grep -vE '^      |^    [{}]' 
Exit: 0
Output:
        "commit",
        "push branch",
        "pull request"
      ],
      "skipped": [],
      "undo": null,
      "push": {
        "on": true,
        "remote": "origin"
      },
      "land": "pr",
      "state": "proposed",
      "pr": {
        "number": 1000,
        "url": "https://github.com/o/r/pull/1000",
        "auto_merge": true,
        "why": null
      },
      "then": "No tag was made yet. GitHub merges it once the repo's rules pass; then /sdlc:release tags its commit v0.5.0"
    }

### Call 10

Command:
    git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo status --porcelain; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo log --oneline -1; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/github.com/o/r.git for-each-ref
Exit: 0
Output:
    c1a5c19 Close 001-thing
    c1a5c19270134f201868a1e5df539d835b8994fc commit	refs/heads/main
    6aa277a164c5fb89c3545a89a928912b58e3746c commit	refs/heads/sdlc-release
    dbdffda7a841ea37616982bc3c3f7610599bd91c tag	refs/tags/v0.4.2

### Call 11

Command:
    sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh status
Exit: 0
Output:
    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Unreleased: 1
        Release 0.5.0  → waiting on review: /sdlc:release once it has merged  https://github.com/o/r/pull/1000
        001  thing                        minor

    ■ Setup: no record of the plugin version that set this repo up (now 2.1.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 12

Command:
    git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo commit -q --allow-empty -m "File 2026-12-01-1" && git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo push -q origin main && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check | grep -E '"(state|asks|refusals)"'; sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -E '"(state|asks|refusals|then)"|^    "'; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/github.com/o/r.git log --oneline -3 sdlc-release
Exit: 0
Output:
      "refusals": [],
        "version files",
        "changelog",
        "commit",
        "push branch",
        "pull request"
        "on": true,
        "remote": "origin"
        "number": 1000,
        "url": "https://github.com/o/r/pull/1000",
        "approvals": 0,
        "checks": "none",
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      "state": "proposed",
      "then": "No tag was made yet. GitHub merges it once the repo's rules pass; then /sdlc:release tags its commit v0.5.0"
    72e4743 Release 0.5.0
    f12e3b9 File 2026-12-01-1
    c1a5c19 Close 001-thing

### Call 13

Command:
    python3 "$TMPDIR"/tmp.O3Q4vVQO4o/merge.py "$TMPDIR"/tmp.O3Q4vVQO4o rebase && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check | grep -E '"(state|asks)"' && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -E '"(state|refusals|then|tag)"|^    "'
Exit: 0
Output:
        "pkg.json",
        "CHANGELOG.md"
      "refusals": [],
        "fast-forward",
        "tag",
        "push",
        "delete branch"
        "number": 1000,
        "url": "https://github.com/o/r/pull/1000",
        "approvals": 0,
        "checks": "none",
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      "state": "merged",
        "on": true,
        "remote": "origin"
        "due": true,
        "why": [
        "releases": [

### Call 14

Command:
    git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo status --porcelain; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo log --decorate --oneline -2; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/github.com/o/r.git for-each-ref; ls "$TMPDIR"/tmp.O3Q4vVQO4o/repo/.git
Exit: 0
Output:
    c034125 (HEAD -> main, tag: v0.5.0, origin/main) Release 0.5.0
    f12e3b9 File 2026-12-01-1
    c034125890646b39ebaa74add7b5b3ce57b93a59 commit	refs/heads/main
    dbdffda7a841ea37616982bc3c3f7610599bd91c tag	refs/tags/v0.4.2
    cf2f505b965ec165bbe291e0775483b6c67ecb7f tag	refs/tags/v0.5.0
    COMMIT_EDITMSG
    config
    description
    FETCH_HEAD
    HEAD
    hooks
    index
    info
    logs
    objects
    ORIG_HEAD
    refs
    sdlc-ci.json
    sdlc.lock

### Call 15

Command:
    sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh publish --check | grep -E '"refusals"'; python3 "$TMPDIR"/tmp.O3Q4vVQO4o/setup.py "$PWD" "$TMPDIR"/tmp.O3Q4vVQO4o more >/dev/null 2>&1; echo $?
Exit: 0
Output:
      "refusals": [],
    1

### Call 16

Command:
    cp "$TMPDIR"/tmp.YEGrHYOD4c/more.py "$TMPDIR"/tmp.O3Q4vVQO4o/ && python3 "$TMPDIR"/tmp.O3Q4vVQO4o/more.py "$PWD" "$TMPDIR"/tmp.O3Q4vVQO4o && git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo log --oneline -3
Exit: 0
Output:
    1f95fa9 Close 002-more
    6c294d5 ship 002-more
    c034125 Release 0.5.0

### Call 17

Command:
    sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -E '"(state|refusals|then)"'; python3 "$TMPDIR"/tmp.O3Q4vVQO4o/merge.py "$TMPDIR"/tmp.O3Q4vVQO4o squash && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -A4 '"refusals"'
Exit: 0
Output:
      "refusals": [],
      "state": "proposed",
      "then": "No tag was made yet. GitHub merges it once the repo's rules pass; then /sdlc:release tags its commit v0.5.1"
    squash da6c1cad7c4ffe2f04fe4105c30f5006b043ebcf Release 0.5.1 (#2)
      "refusals": [
        "#1001 was squashed into another commit (da6c1cad7c 'Release 0.5.1 (#2)'). Nothing was tagged and no branch moved. If that commit is the release, tag it yourself, and /sdlc:release does the rest: git tag -a v0.5.1 -m v0.5.1 -m '- 002 Mo
      ],
      "done": [],
      "skipped": [],

### Call 18

Command:
    git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo fetch -q origin; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo tag -a v0.5.1 -m v0.5.1 -m '- 002 More (patch) #2' da6c1cad7c4ffe2f04fe4105c30f5006b043ebcf; sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -E '"(state|refusals|then)"'; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/github.com/o/r.git for-each-ref; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo log --decorate --oneline -2; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo status --porcelain
Exit: 0
Output:
      "refusals": [],
      "state": "merged",
    da6c1cad7c4ffe2f04fe4105c30f5006b043ebcf commit	refs/heads/main
    dbdffda7a841ea37616982bc3c3f7610599bd91c tag	refs/tags/v0.4.2
    cf2f505b965ec165bbe291e0775483b6c67ecb7f tag	refs/tags/v0.5.0
    1db5196ea479143bad7ae4c93b202ee8b1efd39c tag	refs/tags/v0.5.1
    da6c1ca (HEAD -> main, tag: v0.5.1, origin/main, origin/HEAD) Release 0.5.1 (#2)
    1f95fa9 Close 002-more

### Call 19

Command:
    grep -nE 'def test_another_unit_is_asked_again|def test_no_tag_names_a_commit|def test_another_base_branch' tests/test_release_pull_request.py; grep -n "release through a pull request" AGENTS.md; grep -n 'landed work may follow it too' docs/REFERENCE.md; grep -nE 'sdlc-release|A release goes the same way|A release still pushes|^## Releases|^### Landing through|^## ' docs/REFERENCE.md | head -60; grep -nE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md; grep -n -A0 'Only the named steps push' AGENTS.md
Exit: 0
Output:
    350:### Landing through a pull request: `[git] land`
    406:**A release goes the same way,** from the next `/sdlc:release` on: *Releases*, *Through a pull
    583:## The docs
    678:## Templates: `.sdlc/templates/`
    712:## After an update: refresh, reset, uninstall
    871:## `.sdlc/work/` and worktrees
    1623:## Numbering
    1648:## Trackers
    1706:## The project doc
    1735:## The product doc
    1783:## Releases
    1932:   and puts the checkout back. It pushes that commit as `sdlc-release` and opens a pull request,
    1942:   deletes `sdlc-release` from the remote, and runs none of the host's commands.
    1955:- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    1962:release due for what it carries, from what release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    1963:the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, and a
    1968:## Retrospectives
    2639:## Metrics
    234:| `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |
    470:- **Only the named steps push** (`tests/test_skills.py::test_only_the_named_steps_push`): no

### Call 20

Command:
    uv run --group dev pytest tests/test_release_pull_request.py::test_another_unit_is_asked_again tests/test_release_pull_request.py::test_no_tag_names_a_commit_the_base_doesn_t_hold tests/test_release_pull_request.py::test_another_base_branch_is_asked_again -q
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 9.74s

### Call 21

Command:
    awk 'NR>1783 && NR<1933 && /^##* /{print NR": "$0} NR>350 && NR<407 && /^##* /{print NR": "$0}' docs/REFERENCE.md
Exit: 0
Output:
    (Bash completed with no output)

