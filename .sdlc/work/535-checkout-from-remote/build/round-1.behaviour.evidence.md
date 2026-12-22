# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c9de26fc-f50d-475e-9e0b-40049521230e
Task: review

### Call 1

Command:
    ls .sdlc/work/535-checkout-from-remote .sdlc/work/535-checkout-from-remote/build .sdlc/work/535-checkout-from-remote/reviews 2>&1; git status --short | head -20; git log --oneline main..HEAD | head; git diff --stat main...HEAD
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md

    .sdlc/work/535-checkout-from-remote/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
    ?? .sdlc/work/535-checkout-from-remote/
    ?? tests/test_checkout.py

### Call 2

Command:
    git diff -- scripts/ skills/ && cat tests/test_checkout.py
Exit: 0
Output:
    +and `adopt_proposal()` keeps it. Close holds `_main_lock()` from its
     merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
     `LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
     and the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions
    @@ -56,7 +58,7 @@ import subprocess
     import sys
     import tempfile
     import threading
    -from collections.abc import Iterator
    +from collections.abc import Callable, Iterator
     from contextlib import ExitStack, contextmanager, suppress
     from datetime import UTC, date, datetime, timedelta
     from datetime import time as dtime
    @@ -2223,7 +2225,8 @@ def _read_proposal(c: _Close) -> str | None:
         """Read the change's pull request into `c.answer`: why it can't be, or None. Once close has
         begun to finish the change the record's own reading stands. A first run that stopped between
         opening the pull request and recording it finds it by the branch, and takes it as its own only
    -    when its head is the commit close pushed."""
    ...
    </persisted-output>

### Call 3

Command:
    git diff -- scripts/ skills/ 
Exit: 0
Output:
    +and `adopt_proposal()` keeps it. Close holds `_main_lock()` from its
     merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
     `LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
     and the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions
    @@ -56,7 +58,7 @@ import subprocess
     import sys
     import tempfile
     import threading
    -from collections.abc import Iterator
    +from collections.abc import Callable, Iterator
     from contextlib import ExitStack, contextmanager, suppress
     from datetime import UTC, date, datetime, timedelta
     from datetime import time as dtime
    @@ -2223,7 +2225,8 @@ def _read_proposal(c: _Close) -> str | None:
         """Read the change's pull request into `c.answer`: why it can't be, or None. Once close has
         begun to finish the change the record's own reading stands. A first run that stopped between
         opening the pull request and recording it finds it by the branch, and takes it as its own only
    -    when its head is the commit close pushed."""
    ...
    </persisted-output>

### Call 4

Command:
    cat tests/test_checkout.py
Exit: 0
Output:
        return code, said.out, said.err


    def _pushed(root: Path, slug: str = "thing") -> tuple[Path, str]:
        """A shipped change whose branch was pushed by hand, never proposed."""
        tree, branch = pr._shipped(root, slug)
        _git(root, "push", "-q", "origin", branch)
        return tree, branch


    def _kept(root: Path) -> tuple:
        """What a refusal leaves as it was: every ref but the remote-tracking ones, the proposal record,
        the worktree list and the main checkout's files."""
        refs = [r for r in pr._refs(root).splitlines() if not r.startswith("refs/remotes/")]
        files = {
            p.relative_to(root).as_posix(): p.read_bytes()
            for p in root.rglob("*") if p.is_file() and ".git" not in p.relative_to(root).parts[:1]
        }  # fmt: skip
    ...
    </persisted-output>

### Call 5

Command:
    sed -n 1,140p tests/test_pull_request.py; grep -n "checkout" docs/REFERENCE.md docs/FEATURES.md AGENTS.md skills/status/SKILL.md | grep "sdlc.py checkout"
Exit: 0
Output:
        root = _repo(tmp_path, GITHUB + '[git]\nland = "squash"\n')
        tree, _ = _shipped(root)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "'squash'" in out["refusals"][0] and tree.exists()


    def test_the_change_that_turns_it_on_lands_here(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R3: `land` is the base branch's from before the merge, whatever the change or the main
        checkout's file says: the change that sets `pr` lands locally, and the next is proposed."""
        root = _repo(tmp_path, GITHUB)
    docs/REFERENCE.md:36:worktree_setup = "make setup {worktree}"    # after /sdlc:intent, /sdlc-factory:build or sdlc.py checkout makes a worktree, from the main checkout
    docs/REFERENCE.md:391:with the change. On a machine that didn't propose the change, `sdlc.py checkout <NNN>` makes both
    docs/REFERENCE.md:1145:`NNN-slug → sdlc.py checkout NNN`. It reads what was last fetched and never fetches, so a branch
    docs/REFERENCE.md:1627:### Going on with a change on another machine: `sdlc.py checkout`
    docs/REFERENCE.md:1629:`sdlc.py checkout <NNN>` picks a change up from its branch on the remote (`release.remote`), yours
    docs/REFERENCE.md:1681:  number offline write the same line, which merges without a conflict. `sdlc.py checkout` takes
    docs/FEATURES.md:60:- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from this machine: it checks that the branch holds the change, makes close's record of a pull
    skills/status/SKILL.md:75:no checkout here, as last fetched, and the `sdlc.py checkout NNN` that makes its worktree on this

### Call 6

Command:
    git diff -- tests/ AGENTS.md docs/REFERENCE.md; echo "cpus=$SDLC_CPUS"; mktemp -d
Exit: 0
Output:
    +    "adopt_proposal",
     }

     # 312 R1: the update check. The readers of the plugin's installs, which `retro.py` and
    diff --git a/tests/test_proposal_lifecycle.py b/tests/test_proposal_lifecycle.py
    index 21dcb668..718ef19a 100644
    --- a/tests/test_proposal_lifecycle.py
    +++ b/tests/test_proposal_lifecycle.py
    @@ -323,6 +323,9 @@ PASSES_ON = {
         "closing.cmd_close": "sends a change to `_close_pr()` or `_close_here()` by `_through_pr()`",
         "closing._save": "the one writer: reads the record to keep its other entries",
         "closing._forget_proposal": "takes the entry out, whatever its state, and keeps the others",
    +    # 535: `checkout`, on a machine that didn't propose the change.
    +    "closing.adopt_proposal": "writes the entry of a proposal made elsewhere, and puts one back",
    +    "sdlc._elsewhere_proposal": "keeps an entry already at the remote's tip, by its `pushed` alone",
     }
     ASKED = {"proposals", "proposal_state", "proposal_said", "_undroppable", "_through_pr"}

    cpus=1
    <tmp>/tmp.358SBdPntB

### Call 7

Command:
    S=<tmp>/tmp.358SBdPntB; P="$PWD/scripts/sdlc.py"; git init -q --bare -b main $S/remote.git && git init -q -b main $S/first && mkdir -p $S/first/.sdlc/work && printf '.claude/worktrees/\n' > $S/first/.gitignore && printf '[commands]\nworktree_setup = "echo set up {worktree} from {main}"\n' > $S/first/.sdlc/config.toml && printf '# Register\n' > $S/first/.sdlc/work/inbox.md && git -C $S/first add -A && git -C $S/first commit -qm init && git -C $S/first remote add origin $S/remote.git && git -C $S/first push -q origin main && cd $S/first && uv run --quiet --script "$P" new reopen-drafts --tier 1 --title "Reopen drafts" --worktree && git -C $S/first/.claude/worktrees/001-reopen-drafts add -A && git -C $S/first/.claude/worktrees/001-reopen-drafts commit -qm intent && git -C $S/first push -q origin 001-reopen-drafts && git clone -q $S/remote.git $S/second && git -C $S/first ls-remote origin
Exit: 0
Output:
      created  worktree <tmp>/tmp.358SBdPntB/first/.claude/worktrees/001-reopen-drafts  (branch 001-reopen-drafts, from main, main checkout /private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000g
      created  <tmp>/tmp.358SBdPntB/first/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)

    ■ 001-reopen-drafts — tier 1, stage: plan
        next: fill in <tmp>/tmp.358SBdPntB/first/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome → Approach)
    ed8e82af60fc4e41615c9426bab9484defcc9996	HEAD
    f3106c3c2478976ef3e4c314153f538eb60b584c	refs/heads/001-reopen-drafts
    ed8e82af60fc4e41615c9426bab9484defcc9996	refs/heads/main
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 8

Command:
    cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py status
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

### Call 9

Command:
    cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 1
Exit: 0
Output:
      created  worktree <tmp>/tmp.358SBdPntB/second/.claude/worktrees/001-reopen-drafts  (branch 001-reopen-drafts, at f3106c3c24 from origin)
      ran      worktree_setup: echo set up <tmp>/tmp.358SBdPntB/second/.claude/worktrees/001-reopen-drafts from <tmp>/tmp.358SBdPntB/second

    ■ 001-reopen-drafts
        in: <tmp>/tmp.358SBdPntB/second/.claude/worktrees/001-reopen-drafts
        next: /sdlc:status says what it needs
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 10

Command:
    cd <tmp>/tmp.358SBdPntB/second && git status --porcelain && git branch -vv && git -C .claude/worktrees/001-reopen-drafts status --short && ls .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts && git ls-remote origin
Exit: 75
Output:
    535-checkout-from-remote: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 11

Command:
    cd <tmp>/tmp.358SBdPntB/second && uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 001-reopen-drafts; echo "exit=$?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py checkout 9; echo "exit=$?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/535-checkout-from-remote/scripts/sdlc.py status
Exit: 0
Output:
        001  T1 plan       0d  reopen-drafts                intent~  · touched 5m ago
                                  001 — Reopen drafts
        ~ = scaffolded from the template, not written yet

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Setup: no record of the plugin version that set this repo up (now 2.1.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 12

Command:
    uv run --group dev pytest tests/test_checkout.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................................................................   [100%]
    70 passed in 129.74s (0:02:09)

### Call 13

Command:
    cd <tmp>/tmp.358SBdPntB/second && git status --porcelain && git branch -vv && git -C .claude/worktrees/001-reopen-drafts status --short && ls .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts && git ls-remote origin
Exit: 0
Output:
    + 001-reopen-drafts f3106c3 (<tmp>/tmp.358SBdPntB/second/.claude/worktrees/001-reopen-drafts) intent
    * main              ed8e82a [origin/main] init
    intent.md
    ed8e82af60fc4e41615c9426bab9484defcc9996	HEAD
    f3106c3c2478976ef3e4c314153f538eb60b584c	refs/heads/001-reopen-drafts
    ed8e82af60fc4e41615c9426bab9484defcc9996	refs/heads/main
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

