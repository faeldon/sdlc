# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fb807d51-f125-46e3-9eea-9e8f9da53310
Task: review

### Call 1

Command:
    ls .sdlc/work/534-release-through-a-pull-request . .sdlc/work/534-release-through-a-pull-request/build .sdlc/work/534-release-through-a-pull-request/reviews 2>&1; git log --oneline main..HEAD; git diff --stat main...HEAD; echo "CPUS=$SDLC_CPUS"
Exit: 0
Output:
    templates
    tests
    uv.lock

    .sdlc/work/534-release-through-a-pull-request:
    build
    checks.md
    decisions.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

    .sdlc/work/534-release-through-a-pull-request/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; D=.sdlc/work/534-release-through-a-pull-request; cat $D/spec.md
Exit: 0
Output:
    Healthy is every test passing, with this change making no edit to `tests/test_release.py`,
    `tests/test_release_units.py`, `tests/test_push.py` or `tests/test_pull_request.py`.

    Then the whole gate, offline:

    ```bash
    ./check.sh
    ```

    Healthy is ruff clean, the formatter with nothing to change, pytest green and
    `claude plugin validate --strict` passing. Ship reruns the `checks.md` section of R22.

    For a person, never a requirement's check:

    - **On GitHub,** in a scratch repo with a protected base and `land = "pr"`: land a change, propose a
      release, merge it with *Rebase and merge*, and run `/sdlc:release` again. The tag on GitHub should
      name the commit the base shows, and `sdlc-release` should be gone. Do it once more with a squash,
      which should be refused with the tag command. The fake `gh` can't show how GitHub words a squash's
      subject or answers under real branch protection.
    - **The skills' cases,** a paid run. Release has none in `evals/` today, and this change adds none.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; D=.sdlc/work/534-release-through-a-pull-request; cat $D/checks.md $D/decisions.md $D/build/round-1.gate.md $D/build/round-1.files; git status --short; git log --oneline -5
Exit: 0
Output:
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/publish/SKILL.md
     M skills/release/SKILL.md
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_skills.py
    ?? .sdlc/work/534-release-through-a-pull-request/
    ?? skills/release/pull-request.md
    ?? tests/test_release_lifecycle.py
    ?? tests/test_release_pull_request.py
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; cat tests/test_release_pull_request.py | head -250; grep -nE "^def |^class |fixture" tests/test_pull_request.py | head -80
Exit: 0
Output:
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
    1018:def test_a_refresh_keeps_the_author_date(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1030:def test_a_change_shipped_again_is_measured_and_told_again(
    1054:def test_a_refresh_that_stopped_before_its_push_is_finished(
    1076:def test_a_rebase_that_conflicts_changes_nothing(
    1103:def test_a_merged_change_is_finished(tmp_path, fake, remote, capsys, monkeypatch, moved) -> None:
    1131:def test_two_commits_and_a_moved_base(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1145:def test_a_merge_that_isn_t_what_was_proposed_is_refused(
    1176:def test_the_deploy_and_the_cleanup_run_once_after_the_merge(
    1196:def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
    1222:def test_a_deploy_the_person_ended_is_never_opened_again(

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; git diff main -- scripts/sdlc.py; cat skills/release/pull-request.md; git diff main -- skills/
Exit: 0
Output:
    +    trunk = cfg["git"]["base"]
    +    at = _config_at(home, f"refs/heads/{trunk}") if trunk else None
    +    return at["git"]["land"] if at else LAND_MODES[0]
    +
    +
     def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
         """With no CLAUDE.md, the policy is an AGENTS.md if there is one, unless the host set
         `docs.policy` (`chosen`). Every reader takes `cfg["docs"]`, so this is the one place it is
    @@ -5052,6 +5061,62 @@ def proposal_said(change: str, entry: dict | None, behind: int | None = None) ->
         return {"said": said, "url": url}


    +# The release landing through a pull request (534), one at a time, in the git common dir: `number`
    +# and `url`, the pull request; `base` and `commit`, the release commit and the base branch's it
    +# sits on; `pushed`, the sha last pushed to `RELEASE_BRANCH`; `told`, the plan whose text the pull
    +# request shows; `subject` and `plan`, each unit's part with what `prepare` printed; `approved`, the
    +# key of the plan a yes covered, and `late`, the changes it named that landed after the proposal;
    +# `asked`, the `version` and `unit` it was proposed with; `was`, what the commit still pushed holds
    ...
    </persisted-output>

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; git diff main -- scripts/closing.py
Exit: 0
Output:
    -`cmd_pr_check()` says what a repo needs first. This repo lists the file in `[review] sensitive`,
    -read from the base branch, so a change touching it is reviewed at full depth with the security
    -reviewer, while a change elsewhere in `sdlc.py` can stay light.
    +`cmd_pr_check()` says what a repo needs first. A release through one (534) is here for the same
    +reason, from `_release_pr()` down: `sdlc.cmd_release()` hands it a `_ReleasePr` and the plan, and it
    +proposes (`_propose_release()`), waits (`_wait_release()`) or tags what GitHub merged
    +(`_finish_release()`), or gives the release back to be made locally. This repo lists the file in
    +`[review] sensitive`, read from the base branch, so a change touching it is reviewed at full depth
    +with the security reviewer, while a change elsewhere in `sdlc.py` can stay light.

     The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives
     here when it is one of close's, the push's or the lock's named entries, or when only code here
    @@ -29,16 +32,17 @@ the tests as `sdlc.closing.<name>`. `sdlc` is unbound while this file loads, so
     at load (a default argument, a module-level statement) may read it.

     What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    -`cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is
    -the one forced push, called only by `_propose()`: a change's own branch, never the base's, with a
    ...
    </persisted-output>

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; sed -n 1,75p tests/test_pull_request.py; sed -n 185,212p tests/test_pull_request.py; sed -n 385,400p tests/test_pull_request.py; sed -n 869,906p tests/test_pull_request.py; grep -rn "def gh\b" -A40 tests/conftest.py tests/test_*.py | head -90; grep -n "def _close\b\|def _ship\b\|PKG =" -A20 tests/test_release.py | head -60
Exit: 0
Output:
    89-    """What close leaves: the change's commit, then `Close NNN-slug` removing its folder."""
    90-    _ship(root, name, impact, title)
    91-    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    92-    _git(root, "commit", "-q", "-m", f"Close {name}", "-m", "Its artifacts are in x.")
    93-
    94-
    95-def _unreleased(root: Path) -> dict:
    96-    return sdlc.unreleased(root, sdlc.load_config(root)[0])
    97-
    98-
    99-def _run(capsys, fn, *args) -> tuple[int, dict]:
    100-    code = fn(*args)
    101-    return code, json.loads(capsys.readouterr().out)
    102-
    103-
    104-def _state(root: Path) -> tuple[str, str, str]:
    105-    return _git(root, "status", "--porcelain"), _git(root, "tag"), _git(root, "rev-parse", "HEAD")
    106-
    107-
    108-# ---------------------------------------------------------------- the listing

### Call 8

Command:
    S=$(mktemp -d) && echo $S && cat > $S/setup.py <<'EOF'
    import ast, os, sys, subprocess, shutil
    from pathlib import Path
    S = Path(sys.argv[1]); W = Path(sys.argv[2])
    src = (W / "tests/conftest.py").read_text()
    fake = next(ast.literal_eval(n.value) for n in ast.parse(src).body
                if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "FAKE_GH")
    (S / "bin").mkdir(); (S / "bin/gh").write_text(fake); (S / "bin/gh").chmod(0o755)
    def git(cwd, *a): subprocess.run(["git", "-C", str(cwd), *a], check=True, capture_output=True)
    root = S / "repo"; (root / ".sdlc/work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n")
    (root / ".sdlc/config.toml").write_text('[archive]\ntarget = "github"\n[git]\nland = "pr"\n[release]\nversion_files = ["pkg.json"]\nchangelog = "CHANGELOG.md"\n')
    (root / ".sdlc/work/inbox.md").write_text("# Register\n")
    (root / "pkg.json").write_text('{\n  "name": "demo",\n  "version": "0.4.2"\n}\n')
    git(root, "init", "-q", "-b", "main"); git(root, "add", "-A"); git(root, "commit", "-q", "-m", "init")
    git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
    def ship(name, impact):
        nid, slug = name.split("-", 1)
        d = root / ".sdlc/work" / name; d.mkdir(parents=True)
        (d / "intent.md").write_text(f"---\nid: {nid}\nslug: {slug}\ntier: 1\nimpact: {impact}\nstage: shipped\ncreated: 2026-10-01\nupdated: 2026-10-02\nidea:\n---\n\n# {nid} — A thing\n\n## Problem\n\nReal.\n")
        (root / f"{slug}.txt").write_text("x\n")
        git(root, "add", "-A"); git(root, "commit", "-q", "-m", f"ship {name}")
        git(root, "rm", "-r", "-q", f".sdlc/work/{name}"); git(root, "commit", "-q", "-m", f"Close {name}")
    ship("001-thing", "minor")
    bare = S / "github.com/o/r.git"; bare.parent.mkdir(parents=True)
    git(S, "init", "-q", "--bare", "-b", "main", str(bare))
    git(root, "remote", "add", "origin", str(bare)); git(root, "push", "-q", "origin", "main", "--tags")
    EOF
    cat > $S/merge.py <<'EOF'
    import json, os, sys, subprocess
    from pathlib import Path
    S = Path(sys.argv[1]); how = sys.argv[2]
    def git(cwd, *a): return subprocess.run(["git", "-C", str(cwd), *a], check=True, capture_output=True, text=True).stdout.strip()
    c = S / "github"
    if not c.exists(): git(S, "clone", "-q", str(S / "github.com/o/r.git"), str(c))
    git(c, "fetch", "-q", "origin"); git(c, "checkout", "-q", "-B", "main", "origin/main")
    os.environ.update(GIT_COMMITTER_NAME="GitHub", GIT_COMMITTER_EMAIL="g@example.com")
    head = git(c, "rev-parse", "origin/sdlc-release")
    if how == "rebase": git(c, "cherry-pick", head)
    else: git(c, "merge", "--squash", "-q", head); git(c, "commit", "-q", "-m", "Release 0.5.0 (#1)")
    git(c, "push", "-q", "origin", "main")
    st = json.loads((S / "gh.json").read_text())
    p = [p for p in st["prs"] if p["state"] == "OPEN"][0]
    p.update(state="MERGED", headRefOid=head, mergeCommit={"oid": git(c, "rev-parse", "main")})
    (S / "gh.json").write_text(json.dumps(st))
    EOF
    python3 $S/setup.py $S "$PWD" && ls $S
Exit: 0
Output:
    <tmp>/tmp.ZODxmUEpUt
    bin
    github.com
    merge.py
    repo
    setup.py

### Call 9

Command:
    S=<tmp>/tmp.ZODxmUEpUt; printf '#!/bin/sh\nexport PATH=%s/bin:$PATH FAKE_GH_STATE=%s/gh.json FAKE_GH_REMOTE=%s/github.com/o/r.git\ncd %s/repo && uv run --quiet --script %s/scripts/sdlc.py "$@"\n' $S $S $S $S "$PWD" > $S/run.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh release --check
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
      "approves": "c408d74fff557baa",
      "preview": "Tag, once merged: v0.5.0\nFiles: pkg.json, CHANGELOG.md\n\n- 001 A thing (minor) #1"
    }

### Call 11

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh release --approved c408d74fff557baa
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

### Call 12

Command:
    git -C <tmp>/tmp.ZODxmUEpUt/repo status --porcelain; git -C <tmp>/tmp.ZODxmUEpUt/repo log --oneline -1; git -C <tmp>/tmp.ZODxmUEpUt/github.com/o/r.git for-each-ref
Exit: 0
Output:
    1145844 Close 001-thing
    11458446f1997f11cc7de50c178b355e65199d1f commit	refs/heads/main
    b57d0dad25165dcda753c8d245aeea171ea3fc20 commit	refs/heads/sdlc-release
    4fee30d27121b8887583a77bb33aed0e785d0f7d tag	refs/tags/v0.4.2

### Call 13

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh status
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

### Call 14

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh release
Exit: 0
Output:
      "done": [],
      "skipped": [],
      "undo": null,
      "push": {
        "on": true,
        "remote": "origin"
      },
      "land": "pr",
      "pr": {
        "number": 1000,
        "url": "https://github.com/o/r/pull/1000",
        "approvals": 0,
        "checks": "none",
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      },
      "state": "proposed",
      "then": "No tag was made yet. GitHub merges it once the repo's rules pass; then /sdlc:release tags its commit v0.5.0"
    }

### Call 15

Command:
    python3 <tmp>/tmp.ZODxmUEpUt/merge.py <tmp>/tmp.ZODxmUEpUt rebase
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh release --check
Exit: 0
Output:
      "land": "pr",
      "pr": {
        "number": 1000,
        "url": "https://github.com/o/r/pull/1000",
        "approvals": 0,
        "checks": "none",
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      },
      "state": "merged",
      "push": {
        "on": true,
        "remote": "origin"
      },
      "asks": false,
      "question": null,
      "preview": null,
      "approves": null
    }

### Call 17

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh release
Exit: 0
Output:
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      },
      "state": "merged",
      "push": {
        "on": true,
        "remote": "origin"
      },
      "retro_due": {
        "due": true,
        "why": [
          "2 releases since the start, with none yet (v0.4.2, v0.5.0)"
        ],
        "releases": [
          "v0.4.2",
          "v0.5.0"
        ]
      }
    }

### Call 18

Command:
    git -C <tmp>/tmp.ZODxmUEpUt/repo status --porcelain; git -C <tmp>/tmp.ZODxmUEpUt/repo log --decorate --oneline -2; git -C <tmp>/tmp.ZODxmUEpUt/github.com/o/r.git for-each-ref; ls <tmp>/tmp.ZODxmUEpUt/repo/.git
Exit: 0
Output:
    c4f74a7 (HEAD -> main, tag: v0.5.0, origin/main) Release 0.5.0
    1145844 Close 001-thing
    c4f74a79922c34af683c560ed7366c2c7b40f539 commit	refs/heads/main
    4fee30d27121b8887583a77bb33aed0e785d0f7d tag	refs/tags/v0.4.2
    53dfb9dff29df7bd4899adaee5ef9a142c1ef9f7 tag	refs/tags/v0.5.0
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

### Call 19

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh publish --check
Exit: 0
Output:
      "command": null,
      "refusals": [],
      "done": [],
      "skipped": [],
      "prepared": null,
      "unpushed": {
        "remote": "origin",
        "branch": "main",
        "ahead": [],
        "changes": 0,
        "closes": [],
        "oldest_days": null
      },
      "already": [
        "push main",
        "push tag",
        "publish command"
      ],
      "will_run": []
    }

### Call 20

Command:
    cd <tmp>/tmp.ZODxmUEpUt/repo && mkdir -p .sdlc/work/002-more && printf -- '---\nid: 002\nslug: more\ntier: 1\nimpact: patch\nstage: shipped\ncreated: 2026-10-01\nupdated: 2026-10-02\nidea:\n---\n\n# 002 — More\n\n## Problem\n\nReal.\n' > .sdlc/work/002-more/intent.md && echo y > more.txt && git add -A && git commit -qm "ship 002-more" && git rm -rqf .sdlc/work/002-more && git commit -qm "Close 002-more" && git push -q origin main
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request

### Call 21

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh release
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
        "number": 1001,
        "url": "https://github.com/o/r/pull/1001",
        "auto_merge": true,
        "why": null
      },
      "then": "No tag was made yet. GitHub merges it once the repo's rules pass; then /sdlc:release tags its commit v0.5.1"
    }

### Call 22

Command:
    python3 <tmp>/tmp.ZODxmUEpUt/merge.py <tmp>/tmp.ZODxmUEpUt squash
Exit: 0
Output:
    (Bash completed with no output)

### Call 23

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh release
Exit: 1
Output:
      ],
      "done": [],
      "skipped": [],
      "undo": null,
      "land": "pr",
      "pr": {
        "number": 1001,
        "url": "https://github.com/o/r/pull/1001",
        "approvals": 0,
        "checks": "none",
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      },
      "state": "merged",
      "push": {
        "on": true,
        "remote": "origin"
      }
    }

### Call 24

Command:
    git -C <tmp>/tmp.ZODxmUEpUt/repo tag -a v0.5.1 -m v0.5.1 -m '- 002 More (patch) #2' 2fa5c24a25ca929350f84c3171416b0872554d5f
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    sh <tmp>/tmp.ZODxmUEpUt/run.sh release
Exit: 0
Output:
        "auto_merge": true,
        "why": null
      },
      "state": "merged",
      "push": {
        "on": true,
        "remote": "origin"
      },
      "retro_due": {
        "due": true,
        "why": [
          "3 releases since the start, with none yet (v0.4.2, v0.5.0, v0.5.1)"
        ],
        "releases": [
          "v0.4.2",
          "v0.5.0",
          "v0.5.1"
        ]
      }
    }

### Call 26

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request; grep -nE '^##+ (Releases|Landing through)|sdlc-release|A release goes the same way|A release still pushes' docs/REFERENCE.md; awk '/^## Releases/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; awk '/^### Landing through a pull request/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; grep -nE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md
Exit: 0
Output:
    350:### Landing through a pull request: `[git] land`
    406:**A release goes the same way,** from the next `/sdlc:release` on: *Releases*, *Through a pull
    1783:## Releases
    1931:   and puts the checkout back. It pushes that commit as `sdlc-release` and opens a pull request,
    1941:   deletes `sdlc-release` from the remote, and runs none of the host's commands.
    1954:- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    1959:release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    1960:the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, and a
    1783 1965 ## Retrospectives
    350 436 ### Whether the factory is enabled: `config`'s `factory`
    234:| `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |

## Run 2

Session: d66ee970-2b7a-48d9-ac8c-6bdd85ffd04f
Task: mend
Replaced: 00be6818d61f06f1

### Call 1

Command:
    ls .sdlc/work/534-release-through-a-pull-request .sdlc/work/534-release-through-a-pull-request/build .sdlc/work/534-release-through-a-pull-request/reviews/round-1; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/534-release-through-a-pull-request/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/534-release-through-a-pull-request/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    cpus=1

### Call 2

Command:
    grep -nE '^##+ (Releases|Landing through)|sdlc-release|A release goes the same way|A release still pushes' docs/REFERENCE.md; awk '/^## Releases/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; awk '/^### Landing through a pull request/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; grep -nE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 3

Command:
    grep -nE '^##+ (Releases|Landing through)|sdlc-release|A release goes the same way|A release still pushes' docs/REFERENCE.md; awk '/^## Releases/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; awk '/^### Landing through a pull request/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; grep -nE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md
Exit: 0
Output:
    350:### Landing through a pull request: `[git] land`
    406:**A release goes the same way,** from the next `/sdlc:release` on: *Releases*, *Through a pull
    1783:## Releases
    1931:   and puts the checkout back. It pushes that commit as `sdlc-release` and opens a pull request,
    1941:   deletes `sdlc-release` from the remote, and runs none of the host's commands.
    1954:- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    1959:release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    1960:the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, and a
    1783 1965 ## Retrospectives
    350 436 ### Whether the factory is enabled: `config`'s `factory`
    234:| `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |

### Call 4

Command:
    grep -nE '^def |^class |^@pytest|^[A-Z_]+ = |^from |^import ' tests/test_pull_request.py | head -60; grep -nE '^def |^from |^import ' tests/test_release_pull_request.py | head -40; git status --short | head; git log --oneline -4
Exit: 0
Output:
    305:def _unread(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    309:def _ahead(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    313:def _behind(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    317:def _taken(root: Path, tmp_path: Path, fake, monkeypatch) -> None:
    335:def test_a_release_that_can_t_be_proposed_is_refused_first(
    352:def test_the_leased_push_reaches_the_release_branch_and_no_other(tmp_path) -> None:
     M AGENTS.md
     M README.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/publish/SKILL.md
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so

### Call 5

Command:
    grep -rnE 'def gh\b|def gh\(|FAKE_GH|def _merge\(' tests/*.py; sed -n 35,66p tests/test_pull_request.py; sed -n 190,215p tests/test_pull_request.py; sed -n 387,394p tests/test_pull_request.py; sed -n 20,60p tests/test_release_pull_request.py
Exit: 0
Output:
    def _repo(tmp_path: Path, config: str | None = None, files=("pkg.json",), tags=("v0.4.2",)) -> Path:
        """A repo at 0.4.2, tagged, with one minor change landed since, its remote holding it all."""
        root = pr._repo(tmp_path, config or _config())
        for name in files:
            (root / name).parent.mkdir(exist_ok=True)
            (root / name).write_text(rel.PKG.replace("{v}", "0.4.2"), encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a version")
        for tag in tags:
            _git(root, "tag", "-a", tag, "-m", tag)
        if files == ("pkg.json",):
            rel._close(root, "001-thing", "minor", "A thing")
        _git(root, "push", "-q", "origin", "main", "--tags")
        return root


    def _units(tmp_path: Path) -> Path:
        """Two units, each with a change of its own landed since its tag."""

### Call 6

Command:
    S=$(mktemp -d); echo "$S"; sed -n 296,400p tests/conftest.py | grep -nE 'FAKE_GH_REMOTE|merge|head' | head; sed -n 869,915p tests/test_pull_request.py; grep -nE 'version_files|changelog' tests/test_release.py | head -8; grep -nE '^PKG|^def _close' -A14 tests/test_release.py | head -40
Exit: 0
Output:
    42-idea:
    43----
    44-
    45-# {id} — {title}
    --
    88:def _close(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
    89-    """What close leaves: the change's commit, then `Close NNN-slug` removing its folder."""
    90-    _ship(root, name, impact, title)
    91-    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    92-    _git(root, "commit", "-q", "-m", f"Close {name}", "-m", "Its artifacts are in x.")
    93-
    94-
    95-def _unreleased(root: Path) -> dict:
    96-    return sdlc.unreleased(root, sdlc.load_config(root)[0])
    97-
    98-
    99-def _run(capsys, fn, *args) -> tuple[int, dict]:
    100-    code = fn(*args)
    101-    return code, json.loads(capsys.readouterr().out)
    102-

### Call 7

Command:
    sed -n 556,600p tests/conftest.py; sed -n 60,88p tests/test_release.py
Exit: 0
Output:
        _git(root, "commit", "-q", "-m", "init")
        if tag:
            _git(root, "tag", "-a", f"v{version}", "-m", f"v{version}")
        return root


    def _ship(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
        """The change's own commit: its folder, shipped, and the code it carries."""
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        line = f"impact: {impact}\n" if impact is not None else ""
        text = INTENT.format(id=nid, slug=slug, impact=line, title=title or slug.replace("-", " "))
        (folder / "intent.md").write_text(text, encoding="utf-8")
        (root / f"{slug}.txt").write_text("the change\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"ship {name}")


    def _close(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:

### Call 8

Command:
    S=<tmp>/tmp.YEGrHYOD4c; cat > "$S/setup.py" <<'EOF'
    """Build a scratch repo, its bare remote and the fake gh from the worktree's test helpers."""
    import ast, json, subprocess, sys
    from pathlib import Path

    wt, s = Path(sys.argv[1]), Path(sys.argv[2])


    def const(path, name):
        for node in ast.parse((wt / path).read_text(encoding="utf-8")).body:
            if isinstance(node, ast.Assign) and node.targets[0].id == name:
                return ast.literal_eval(node.value)


    def git(root, *a):
        subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)


    (s / "bin").mkdir()
    (s / "bin" / "gh").write_text(const("tests/conftest.py", "FAKE_GH"), encoding="utf-8")
    (s / "bin" / "gh").chmod(0o755)
    repo, bare = s / "repo", s / "github.com" / "o" / "r.git"
    bare.parent.mkdir(parents=True)
    (repo / ".sdlc" / "work").mkdir(parents=True)
    (repo / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (repo / ".sdlc" / "config.toml").write_text(
        '[archive]\ntarget = "github"\n[git]\nland = "pr"\npush = ["release", "publish"]\n'
        '[release]\nversion_files = ["pkg.json"]\nchangelog = "CHANGELOG.md"\n',
        encoding="utf-8",
    )
    (repo / ".sdlc" / "work" / "inbox.md").write_text("# Register\n", encoding="utf-8")
    (repo / "pkg.json").write_text('{\n  "name": "demo",\n  "version": "0.4.2"\n}\n', encoding="utf-8")
    git(repo, "init", "-q", "-b", "main")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "init")
    git(repo, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
    intent = const("tests/test_release.py", "INTENT")


    def land(nid, slug, impact, title):
        name = f"{nid}-{slug}"
        folder = repo / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        text = intent.format(id=nid, slug=slug, impact=f"impact: {impact}\n", title=title)
        (folder / "intent.md").write_text(text, encoding="utf-8")
        (repo / f"{slug}.txt").write_text("the change\n", encoding="utf-8")
        git(repo, "add", "-A")
        git(repo, "commit", "-q", "-m", f"ship {name}")
        git(repo, "rm", "-r", "-q", f".sdlc/work/{name}")
        git(repo, "commit", "-q", "-m", f"Close {name}", "-m", "Its artifacts are in x.")


    if len(sys.argv) > 3:
        land("002", "more", "patch", "More")
        git(repo, "push", "-q", "origin", "main")
    else:
        land("001", "thing", "minor", "A thing")
        git(s, "init", "-q", "--bare", "-b", "main", str(bare))
        git(repo, "remote", "add", "origin", str(bare))
        git(repo, "push", "-q", "origin", "main", "--tags")
    EOF
    cat > "$S/more.py" <<'EOF'
    import shutil, subprocess, sys
    s, wt = sys.argv[2], sys.argv[1]
    src = open(f"{s}/setup.py", encoding="utf-8").read()
    src = src.replace('(s / "bin").mkdir()', 'if 0: pass').split('(s / "bin" / "gh")')[0] + \
        'repo, bare = s / "repo", s / "github.com" / "o" / "r.git"\nintent = const("tests/test_release.py", "INTENT")\n' + \
        src[src.index("def land("):]
    sys.argv = ["x", wt, s, "more"]
    exec(compile(src, "more", "exec"), {"__name__": "__main__"})
    EOF
    cat > "$S/run.sh" <<EOF
    #!/bin/sh
    export PATH="$S/bin:\$PATH" FAKE_GH_STATE="$S/gh.json" FAKE_GH_REMOTE="$S/github.com/o/r.git"
    cd "$S/repo" && exec uv run --quiet --script "$PWD/scripts/sdlc.py" "\$@"
    EOF
    cat > "$S/merge.py" <<'EOF'
    """Merge the open sdlc-release pull request into the bare remote's main, as GitHub would."""
    import json, os, subprocess, sys
    from pathlib import Path

    s, how = Path(sys.argv[1]), sys.argv[2]
    bare, clone = s / "github.com" / "o" / "r.git", s / "github"
    env = {**os.environ, "GIT_COMMITTER_NAME": "GitHub", "GIT_COMMITTER_EMAIL": "g@example.com"}


    def git(*a, root=clone):
        out = subprocess.run(["git", "-C", str(root), *a], check=True, env=env, capture_output=True, text=True)
        return out.stdout.strip()


    if not clone.exists():
        git("clone", "-q", str(bare), str(clone), root=s)
    git("fetch", "-q", "origin")
    git("checkout", "-q", "-B", "main", "origin/main")
    head = git("rev-parse", "origin/sdlc-release")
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
    EOF
    python3 "$S/setup.py" "$PWD" "$S" && echo built
Exit: 1
Output:
    Traceback (most recent call last):
      File "<tmp>/tmp.YEGrHYOD4c/setup.py", line 19, in <module>
        (s / "bin" / "gh").write_text(const("tests/conftest.py", "FAKE_GH"), encoding="utf-8")
      File "<tmp>/tmp.YEGrHYOD4c/setup.py", line 10, in const
        if isinstance(node, ast.Assign) and node.targets[0].id == name:
    AttributeError: 'Attribute' object has no attribute 'id'

### Call 9

Command:
    S=<tmp>/tmp.YEGrHYOD4c; rm -rf "$S/bin" "$S/github.com" "$S/repo"; python3 -c 'import sys;p=sys.argv[1];t=open(p).read().replace("node.targets[0].id == name","getattr(node.targets[0], \"id\", None) == name");open(p,"w").write(t)' "$S/setup.py"; python3 "$S/setup.py" "$PWD" "$S" && echo built && cat "$S/run.sh"
Exit: 0
Output:
    built
    #!/bin/sh
    export PATH="<tmp>/tmp.YEGrHYOD4c/bin:$PATH" FAKE_GH_STATE="<tmp>/tmp.YEGrHYOD4c/gh.json" FAKE_GH_REMOTE="<tmp>
    cd "<tmp>/tmp.YEGrHYOD4c/repo" && exec uv run --quiet --script "<path-to-clone>/.claude/worktrees/534-release-through-a-pull-request/scripts/sdlc.py" "$@"

### Call 10

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh release --check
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
      "approves": "c408d74fff557baa",
      "preview": "Tag, once merged: v0.5.0\nFiles: pkg.json, CHANGELOG.md\n\n- 001 A thing (minor) #1"
    }

### Call 11

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh release --approved c408d74fff557baa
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

### Call 12

Command:
    git -C <tmp>/tmp.YEGrHYOD4c/repo status --porcelain; git -C <tmp>/tmp.YEGrHYOD4c/repo log --oneline -1; git -C <tmp>/tmp.YEGrHYOD4c/github.com/o/r.git for-each-ref
Exit: 0
Output:
    bd8a7b2 Close 001-thing
    bd8a7b28a000facddb3105466fb5d4fe97863069 commit	refs/heads/main
    9de43d1878b6f542358fbba24f8a933851d7f2dd commit	refs/heads/sdlc-release
    fc8e154749b4ea6f8e3f565afdde5f3cfc8ae180 tag	refs/tags/v0.4.2

### Call 13

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh status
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

### Call 14

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh release
Exit: 0
Output:
      "done": [],
      "skipped": [],
      "undo": null,
      "push": {
        "on": true,
        "remote": "origin"
      },
      "land": "pr",
      "pr": {
        "number": 1000,
        "url": "https://github.com/o/r/pull/1000",
        "approvals": 0,
        "checks": "none",
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      },
      "state": "proposed",
      "then": "No tag was made yet. GitHub merges it once the repo's rules pass; then /sdlc:release tags its commit v0.5.0"
    }

### Call 15

Command:
    python3 <tmp>/tmp.YEGrHYOD4c/merge.py <tmp>/tmp.YEGrHYOD4c rebase
Exit: 0
Output:
    rebase de5d622cf50aaba87f51a3136c37cec948bf9db2 Release 0.5.0

### Call 16

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh release --check
Exit: 0
Output:
      "land": "pr",
      "pr": {
        "number": 1000,
        "url": "https://github.com/o/r/pull/1000",
        "approvals": 0,
        "checks": "none",
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      },
      "state": "merged",
      "push": {
        "on": true,
        "remote": "origin"
      },
      "asks": false,
      "question": null,
      "preview": null,
      "approves": null
    }

### Call 17

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh release
Exit: 0
Output:
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      },
      "state": "merged",
      "push": {
        "on": true,
        "remote": "origin"
      },
      "retro_due": {
        "due": true,
        "why": [
          "2 releases since the start, with none yet (v0.4.2, v0.5.0)"
        ],
        "releases": [
          "v0.4.2",
          "v0.5.0"
        ]
      }
    }

### Call 18

Command:
    git -C <tmp>/tmp.YEGrHYOD4c/repo status --porcelain; git -C <tmp>/tmp.YEGrHYOD4c/repo log --decorate --oneline -2; git -C <tmp>/tmp.YEGrHYOD4c/github.com/o/r.git for-each-ref; ls <tmp>/tmp.YEGrHYOD4c/repo/.git
Exit: 0
Output:
    de5d622 (HEAD -> main, tag: v0.5.0, origin/main) Release 0.5.0
    bd8a7b2 Close 001-thing
    de5d622cf50aaba87f51a3136c37cec948bf9db2 commit	refs/heads/main
    fc8e154749b4ea6f8e3f565afdde5f3cfc8ae180 tag	refs/tags/v0.4.2
    03c17171d912b4d5bc8c93ab547ef5c83fc97ed2 tag	refs/tags/v0.5.0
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

### Call 19

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh publish --check
Exit: 0
Output:
      "command": null,
      "refusals": [],
      "done": [],
      "skipped": [],
      "prepared": null,
      "unpushed": {
        "remote": "origin",
        "branch": "main",
        "ahead": [],
        "changes": 0,
        "closes": [],
        "oldest_days": null
      },
      "already": [
        "push main",
        "push tag",
        "publish command"
      ],
      "will_run": []
    }

### Call 20

Command:
    python3 <tmp>/tmp.YEGrHYOD4c/more.py <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request <tmp>/tmp.YEGrHYOD4c && git -C <tmp>/tmp.YEGrHYOD4c/repo log --oneline -3
Exit: 0
Output:
    e4d9e39 Close 002-more
    9ac2e99 ship 002-more
    de5d622 Release 0.5.0

### Call 21

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh release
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
        "number": 1001,
        "url": "https://github.com/o/r/pull/1001",
        "auto_merge": true,
        "why": null
      },
      "then": "No tag was made yet. GitHub merges it once the repo's rules pass; then /sdlc:release tags its commit v0.5.1"
    }

### Call 22

Command:
    python3 <tmp>/tmp.YEGrHYOD4c/merge.py <tmp>/tmp.YEGrHYOD4c squash
Exit: 0
Output:
    squash bdd02325c982af7385b60e1671418d398997e0fc Release 0.5.1 (#2)

### Call 23

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh release
Exit: 1
Output:
      ],
      "done": [],
      "skipped": [],
      "undo": null,
      "land": "pr",
      "pr": {
        "number": 1001,
        "url": "https://github.com/o/r/pull/1001",
        "approvals": 0,
        "checks": "none",
        "mergeable": "mergeable",
        "auto_merge": true,
        "why": null
      },
      "state": "merged",
      "push": {
        "on": true,
        "remote": "origin"
      }
    }

### Call 24

Command:
    git -C <tmp>/tmp.YEGrHYOD4c/repo tag -a v0.5.1 -m v0.5.1 -m '- 002 More (patch) #2' bdd02325c982af7385b60e1671418d398997e0fc
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    sh <tmp>/tmp.YEGrHYOD4c/run.sh release
Exit: 0
Output:
        "auto_merge": true,
        "why": null
      },
      "state": "merged",
      "push": {
        "on": true,
        "remote": "origin"
      },
      "retro_due": {
        "due": true,
        "why": [
          "3 releases since the start, with none yet (v0.4.2, v0.5.0, v0.5.1)"
        ],
        "releases": [
          "v0.4.2",
          "v0.5.0",
          "v0.5.1"
        ]
      }
    }

### Call 26

Command:
    git -C <tmp>/tmp.YEGrHYOD4c/github.com/o/r.git for-each-ref; git -C <tmp>/tmp.YEGrHYOD4c/repo log --decorate --oneline -2; git -C <tmp>/tmp.YEGrHYOD4c/repo status --porcelain
Exit: 0
Output:
    bdd02325c982af7385b60e1671418d398997e0fc commit	refs/heads/main
    fc8e154749b4ea6f8e3f565afdde5f3cfc8ae180 tag	refs/tags/v0.4.2
    03c17171d912b4d5bc8c93ab547ef5c83fc97ed2 tag	refs/tags/v0.5.0
    152ce4a3cf21e6cf230009fae56ba8d388118d97 tag	refs/tags/v0.5.1
    bdd0232 (HEAD -> main, tag: v0.5.1, origin/main) Release 0.5.1 (#2)
    e4d9e39 Close 002-more

### Call 27

Command:
    grep -nE 'still|pushes the base' docs/REFERENCE.md | grep -niE 'push|releas'
Exit: 0
Output:
    12:819:| `deprecated` | a factory key the base branch's `.sdlc/factory.toml` sets, still read until a later release | drafts removing its line, in `report` |
    36:1894:is named, and the others still release. In a changelog two units share, each unit's section is
    38:1915:`sdlc.py unreleased` lists each shim as `overdue` (the current version still carries it), `due`
    39:1919:*Unreleased*; it never counts them as problems, so `vet --strict` still refuses only on the change
    40:1927:no run of it pushes the base branch:

