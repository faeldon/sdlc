# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: aac060b9-b9a5-47cf-9301-f559e31437e9
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote; ls .sdlc/work/535-checkout-from-remote .sdlc/work/535-checkout-from-remote/reviews/*; git log --oneline -8; echo $SDLC_CPUS
Exit: 0
Output:
    reviews
    runs
    spec.md

    .sdlc/work/535-checkout-from-remote/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    8bcd66d9 Close 524-status-gives-the-orientation
    60d41bfd /sdlc:status gives the orientation report, with more when the factory is enabled
    2e006de7 File 2026-12-22-18
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote/.sdlc/work/535-checkout-from-remote; cat spec.md checks.md decisions.md; cat build/round-2.gate.md | head -40; cat reviews/round-1/behaviour.md; ls build
Exit: 0
Output:
    ## Evidence

    ```
    $ S=<tmp>/tmp.358SBdPntB; P="$PWD/scripts/sdlc.py"; git init -q --bare -b main $S/remote.git && git init -q -b main $S/first && mkdir -p $S/first/.sdlc/work && printf '.claude/worktrees/\n' > $S/first/.gitignore && printf '[commands]\nworkt
    $ cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py status
    $ cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 1
    $ cd <tmp>/tmp.358SBdPntB/second && git status --porcelain && git branch -vv && git -C .claude/worktrees/001-reopen-drafts status --short && ls .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts && git ls-remote origin
    $ cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 001-reopen-drafts; echo "exit=$?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/535
    $ uv run --group dev pytest tests/test_checkout.py -q -n 1
    ```
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote; head -20 .sdlc/work/535-checkout-from-remote/build/round-2.gate.md; git status --short; git diff HEAD --stat; git diff $(git merge-base main HEAD) --stat; grep -n "_run_worktree_setup" -A50 scripts/sdlc.py | head -70; grep -n "def _write_state" -A30 scripts/sdlc.py; mktemp -d
Exit: 0
Output:
    9113-
    9114-
    9115-def ids_mode(home: Path, cfg: dict) -> str:
    9116-    """`github` or `local`: where the next change's number comes from. GitHub's issue when the
    9117-    tracker numbers changes (`archive.target = "github"`), else the counter. Never a fallback
    9118-    from one to the other when GitHub is down: two schemes in one repo hand out a number twice."""
    9119-    target = cfg["archive"]["target"]
    9120-    numbers = target in ARCHIVE_TARGETS and target != "none" and tracker(home, cfg).numbers
    9121-    return "github" if numbers else "local"
    9122-
    9123-
    9124-def _read_text(path: Path) -> str | None:
    9125-    try:
    9126-        return path.read_text(encoding="utf-8").strip()
    9127-    except OSError:
    9128-        return None
    9129-
    9130-
    9131-# ---------------------------------------------------------------- release
    <tmp>/tmp.ASj7qTaNuS

### Call 4

Command:
    S=<tmp>/tmp.ASj7qTaNuS; P="$PWD/scripts/sdlc.py"; git init -q --bare -b main $S/remote.git && git init -q -b main $S/first && mkdir -p $S/first/.sdlc/work && printf '.claude/worktrees/\n' > $S/first/.gitignore && printf '[commands]\nworktree_setup = "echo set up {worktree} from {main}"\n' > $S/first/.sdlc/config.toml && printf '# Register\n' > $S/first/.sdlc/work/inbox.md && git -C $S/first add -A && git -C $S/first commit -qm init && git -C $S/first remote add origin $S/remote.git && git -C $S/first push -q origin main && cd $S/first && uv run --quiet --script "$P" new reopen-drafts --tier 1 --title "Reopen drafts" --worktree && echo precious > $S/outside && ln -s $S/outside $S/first/.claude/worktrees/001-reopen-drafts/.sdlc/last-id.tmp && rm -f $S/first/.claude/worktrees/001-reopen-drafts/.sdlc/last-id && git -C $S/first/.claude/worktrees/001-reopen-drafts add -A && git -C $S/first/.claude/worktrees/001-reopen-drafts commit -qm intent && git -C $S/first push -q origin 001-reopen-drafts && git clone -q $S/remote.git $S/second && git -C $S/first ls-remote origin
Exit: 0
Output:
      created  worktree <tmp>/tmp.ASj7qTaNuS/first/.claude/worktrees/001-reopen-drafts  (branch 001-reopen-drafts, from main, main checkout /private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000g
      created  <tmp>/tmp.ASj7qTaNuS/first/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)

    ■ 001-reopen-drafts — tier 1, stage: plan
        next: fill in <tmp>/tmp.ASj7qTaNuS/first/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome → Approach)
    46a2db96c54d76af551ac45134f0a78ab046cf72	HEAD
    6316469fa2b5d398247850d5a22f17d416982121	refs/heads/001-reopen-drafts
    46a2db96c54d76af551ac45134f0a78ab046cf72	refs/heads/main
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 5

Command:
    cd <tmp>/tmp.ASj7qTaNuS/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py status
Exit: 0
Output:
    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ On the remote: 1
        001-reopen-drafts → sdlc.py checkout 001

    ■ Setup: no record of the plugin version that set this repo up (now 2.1.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 6

Command:
    cd <tmp>/tmp.ASj7qTaNuS/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 1
Exit: 0
Output:
      created  worktree <tmp>/tmp.ASj7qTaNuS/second/.claude/worktrees/001-reopen-drafts  (branch 001-reopen-drafts, at 6316469fa2 from origin)
      ran      worktree_setup: echo set up <tmp>/tmp.ASj7qTaNuS/second/.claude/worktrees/001-reopen-drafts from <tmp>/tmp.ASj7qTaNuS/second

    ■ 001-reopen-drafts
        in: <tmp>/tmp.ASj7qTaNuS/second/.claude/worktrees/001-reopen-drafts
        next: /sdlc:status says what it needs
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 7

Command:
    cd <tmp>/tmp.ASj7qTaNuS && cat outside; echo; cat second/.claude/worktrees/001-reopen-drafts/.sdlc/last-id; echo; ls -la second/.claude/worktrees/001-reopen-drafts/.sdlc; git -C second status --porcelain; git -C second branch -vv; git -C second ls-remote origin
Exit: 0
Output:
    precious

    001

    total 16
    drwxr-xr-x@ 5 jafaeldon  staff  160 Dec 23 03:17 .
    drwxr-xr-x@ 5 jafaeldon  staff  160 Dec 23 03:17 ..
    -rw-r--r--@ 1 jafaeldon  staff   65 Dec 23 03:17 config.toml
    -rw-r--r--@ 1 jafaeldon  staff    4 Dec 23 03:17 last-id
    drwxr-xr-x@ 4 jafaeldon  staff  128 Dec 23 03:17 work
    + 001-reopen-drafts 6316469 (<tmp>/tmp.ASj7qTaNuS/second/.claude/worktrees/001-reopen-drafts) intent
    * main              46a2db9 [origin/main] init
    46a2db96c54d76af551ac45134f0a78ab046cf72	HEAD
    6316469fa2b5d398247850d5a22f17d416982121	refs/heads/001-reopen-drafts
    46a2db96c54d76af551ac45134f0a78ab046cf72	refs/heads/main
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 8

Command:
    uv run --group dev pytest tests/test_checkout.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 98%]
    .                                                                        [100%]
    73 passed in 98.27s (0:01:38)

