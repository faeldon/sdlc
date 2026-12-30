# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 52990fdc-e42d-46c1-be02-36a3c31b3930
Task: review

### Call 1

Command:
    ls .sdlc/work/685-*/ .sdlc/work/685-*/build 2>/dev/null; grep -n "behind" docs/REFERENCE.md | head -20; sed -n 350,370p docs/REFERENCE.md
Exit: 0
Output:
    later steps read the pulled base's config (`[review] sensitive`, close's deploy and cleanup) as a
    teammate's landing left it. The factory gets the pull through these commands (`fresh`,
    `open-seed` and a train's bring-up report it), and makes no network call of its own.

    A local landing reads the remote first too. Where `[git] land` is `local`, `close` (before its
    merge) and `release` (before its commit) make the same pull, after their yes, and report it as
    `pull` (`state`: `current`, `ahead`, `behind` under `--check` alone, `pulled` in the run alone,
    `diverged`, `left`, `unreadable` or `absent`, with `tip`, `commits`, `why` and the hand `command`).
    Unlike the early stages, a landing refuses what the pull couldn't settle, with nothing landed: a
    base diverged from the remote's, one the pull left behind (with its hand command), and a remote it
    can't read while `git.push` names that landing. A change whose branch the pulled base has moved past
    is refused as any such change is, and `/sdlc:ship` again brings it up. A release that pulled stops
    there, releasing nothing, so its next plan holds the commits brought in. A base only ahead lands as
    before, and a remote without the base branch yet takes the push that makes it. `close --check` and
    `release --check` read the remote by `ls-remote` alone, fetching nothing: `behind` there is what the
    run would pull. A close rerun after its merge, a drop's close and a landing through a pull request
    read nothing.

    **`git.attribution`** is the host's answer to whether a session's commits and pull requests name
    the agent (the harness's `Co-Authored-By:` line and "Generated with" footer; the commits

### Call 2

Command:
    cat .sdlc/work/685-*/checks.md; tail -30 .sdlc/work/685-*/build/round-*.gate.md | tail -40
Exit: 0
Stages: 0 0
Output:
    ==> .sdlc/work/685-local-landing-reads-the-remote-first/build/round-2.gate.md <==
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c147072e94b29bdf242d178a89844491a3f0c9dc
    Changed: 97e38b344461b370de3b46f4ba7bd68d60d45067ed864fff9673495acd46b087
    Build: a930bed0949ad0c8
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 335.0s, ended 2026-12-30T02:51:48Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    for s in close release; do :; done; awk '/^## docs-name/{f=1} f&&/^```sh/{g=1;next} g&&/^```/{exit} g' .sdlc/work/685-*/checks.md > /tmp/chk685.sh; echo "scratch only, reading"; (set -e; . /dev/null; sh -e /tmp/chk685.sh; echo docs-ok) ; uv run --group dev pytest tests/test_base_pull.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    scratch only, reading
    docs-ok
    bringing up nodes...

    ........................................................................ [ 94%]
    ....                                                                     [100%]
    76 passed in 17.57s

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py close 685 --check 2>&1 | head -30; grep -n "behind" skills/close/SKILL.md skills/release/SKILL.md | head
Exit: 0
Stages: 0 0
Output:
        "target": "github",
        "location": null
      },
      "refusals": [
        "685-local-landing-reads-the-remote-first isn't shipped: <path-to-clone>/.claude/worktrees/685-local-landing-reads-the-remote-first/.sdlc/work/685-local-landing-reads-the-remote-first/intent.md with stage: shippe
        "<path-to-clone>/.claude/worktrees/685-local-landing-reads-the-remote-first has uncommitted or untracked files"
      ],
      "done": [],
      "skipped": [],
      "worktree": "<path-to-clone>/.claude/worktrees/685-local-landing-reads-the-remote-first",
      "branch": "685-local-landing-reads-the-remote-first",
      "kind": "build",
      "ran": "main's code"
    }
    skills/close/SKILL.md:21:of it behind one approval, the cleanup last and only when `commands.close_cleanup_runs` says close
    skills/close/SKILL.md:144:When `pull.state` is `behind` and close refuses nothing, put `bring <git.base> up to <remote>'s
    skills/close/SKILL.md:261:  `main`. The cleanup is run by `sdlc.py close` behind the yes that named it, or by the human.
    skills/release/SKILL.md:22:machine here, and `/sdlc:publish` pushes behind its own approval. Publish still runs the host's
    skills/release/SKILL.md:151:When `pull.state` is `behind`, `main` lacks commits `pull.remote` holds, and a release made now
    skills/release/SKILL.md:211:  `/sdlc:publish`, behind its own approval. Never `--force`.

