# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8b260003-906c-4075-becf-30fefa2e4902
Task: review

### Call 1

Command:
    cd .sdlc/work/533-fold-teammate-fixups; ls . build reviews reviews/*; cat intent.md; cat decisions.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (6)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/533-fold-teammate-fixups/spec.md; git log --oneline -5; git diff --stat main...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
    cat: .sdlc/work/533-fold-teammate-fixups/spec.md: No such file or directory
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    1

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups; ls -R .sdlc/work/533-fold-teammate-fixups; git status; git log --oneline main..HEAD; git diff --stat main
Exit: 0
Output:
     docs/PROCESS.md                          |  13 +-
     docs/REFERENCE.md                        |  94 +++---
     plugins/factory/README.md                |  46 +--
     plugins/factory/prompts/orienting.md     |   5 +-
     plugins/factory/scripts/factory.py       |   9 +-
     plugins/factory/skills/build/words.md    |  63 +++-
     plugins/factory/skills/instruct/SKILL.md | 181 ------------
     scripts/board.html                       |  16 +-
     scripts/closing.py                       | 351 ++++++++++++++++++----
     scripts/retro.py                         |   1 -
     scripts/run_records.py                   |  16 +-
     scripts/sdlc.py                          |   5 +-
     skills/close/pull-request.md             |  45 +--
     tests/test_board.py                      |  21 +-
     tests/test_modules.py                    |  31 +-
     tests/test_proposal_lifecycle.py         |  44 ++-
     tests/test_pull_request.py               | 492 ++++++++++++++++++++++++++++++-
     tests/test_skills.py                     | 149 +---------
     tests/test_supervisor.py                 |  29 --
     22 files changed, 1055 insertions(+), 595 deletions(-)

### Call 4

Command:
    cat .sdlc/work/533-fold-teammate-fixups/spec.md; cat .sdlc/work/533-fold-teammate-fixups/build/round-1.md
Exit: 0
Output:
    - **Way back after a stopped fold:** if someone takes the fixups off the remote after a fold was recorded but not pushed, the command in the refusal puts back the folded tip, not the older push. With the older push, the next close would ref
    - **Rebase refusals name the files:** R9 needed this, and it applies to every change that lands through a pull request.
    - **Signing:** a folded commit isn't signed, as the `Close` commit already isn't. `docs/REFERENCE.md` says so.

    `plan.md` now lists the small helpers and that extra test. There is no `notes.md`.

    - PERSON: on a scratch GitHub repo with `[git] land = "pr"`, propose a change, push a fixup from a second account and close; check that the question names it, the pull request shows two commits and GitHub shows the co-author, the maintainer
    - PERSON: run `sdlc.py run-cases` for the close skill, a paid run, since `pull-request.md` changed, the maintainer

    ## Evidence

    ```
    $ uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q
    $ uv run --group dev pytest tests/test_modules.py tests/test_skills.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_defaults.py -q
    $ uv run --group dev pytest tests/test_adoption.py tests/test_archive.py -q
    $ uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q -m portable
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ uv run --quiet --script scripts/sdlc.py accept 533
    $ ! git grep -n -e "aren't taken up" -e "is refused, listed and never" -e "or the change was shipped again" -- docs skills README.md AGENTS.md scripts
    ```

### Call 5

Command:
    git diff HEAD -- scripts skills docs AGENTS.md
Exit: 0
Output:
    +`_folded()`), so the pull request keeps its one shape; a rewritten branch, a merge or anything under
    +`work_rel()` is refused. While it waits, the `Close` commit is only on the remote branch and under
     `PROPOSED_REF`, never on the local branch, whose folder every reader needs. The record,
     `PROPOSALS` in the git common dir, says how far close got; `status` and the board read it alone,
     never the tracker (`proposal_said()`). `Sdlc-LandedVia` says how many commits to count back from
    diff --git a/docs/PROCESS.md b/docs/PROCESS.md
    index 3ccaf055..d1703acd 100644
    --- a/docs/PROCESS.md
    +++ b/docs/PROCESS.md
    @@ -239,11 +239,12 @@ stateDiagram-v2
     ### A change's pull request: `PROPOSAL_LIFECYCLE`

     Where the base branch's `[git] land` is `"pr"`, the change's entry in close's record, what GitHub
    -says of its pull request, and whether anything moved since close last pushed. It is `proposed`
    -while it waits on GitHub, and `stale` once another change landed first, the change was shipped
    -again, or a push stopped part way. `merged` and `closed` are GitHub's word, and a closed one
    -reopened is proposed again. Close finishes a merged change, and ends one in any other state only
    -once it is dropped.
    ...
    </persisted-output>

### Call 6

Command:
    grep -n "^def \|^async def \|^@pytest.fixture" -A0 tests/test_pull_request.py | head -90; sed -n 1,200p tests/test_pull_request.py; cat plan.md 2>/dev/null | head -5
Exit: 0
Output:
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "merged", out
        assert sha in _git(root, "rev-list", "main") and _line(root, "main")[0] == "Back to local"


    # ---------------------------------------------------------------- phase 2: the tracker


    @pytest.fixture
    def fake(gh, tmp_path):
        """The fake `gh`, whose state a test reads by calling it and changes by `set`."""

        class Fake:
            def __call__(self) -> dict:
                return {"prs": [], **gh()}

            def set(self, **more) -> None:
                state = {**self(), **more}
                (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")

### Call 7

Command:
    git diff HEAD -- scripts/closing.py
Exit: 0
Output:
     What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    -`cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is
    -the one forced push, called only by `_propose()`: a change's own branch, never the base's, with a
    -lease naming the exact commit expected there. While a change waits on its pull request, its `Close`
    -commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    -folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
    -rerun, and close never merges, approves or rebases on GitHub. Close holds `_main_lock()` from its
    -merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
    -`LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
    -and the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions
    -that need them.
    +`cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is the
    +one forced push, called only by `_propose()`: a change's own branch, never the base's, with a lease
    +naming the exact commit expected there. That may be a teammate's: plain commits on top of what close
    +pushed are folded into the change's own commit first (`_folded()`, 533), only behind a yes that
    +named each (`_agreed()`), and any other is refused (`_sort_fixups()`). While a change waits on its
    +pull request, its `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never
    ...
    </persisted-output>

### Call 8

Command:
    git diff HEAD -- tests/test_pull_request.py docs/REFERENCE.md skills/close/pull-request.md
Exit: 0
Output:
    -   its `Close` commit anew and updates the same pull request. Merged, it checks what landed, brings
    -   the local base branch up to it, archives the change, runs its deploy and cleanup, and removes the
    -   worktree and the branch. It makes no commit then, and pushes nothing. Closed unmerged, it names
    -   the two ways on: `/sdlc:drop`, which withdraws a pull request still open, or reopening it.
    +   its `Close` commit anew and updates the same pull request. With a teammate's commits on the
    +   change's branch, it asks to fold them in (*A teammate's commits*, below). Merged, it checks what
    +   landed, brings the local base branch up to it, archives the change, runs its deploy and cleanup,
    +   and removes the worktree and the branch. It makes no commit then, and pushes nothing. Closed
    +   unmerged, it names the two ways on: `/sdlc:drop`, which withdraws a pull request still open, or
    +   reopening it.

     One yes covers all of that for the change. Close asks again only when what it named has changed: the
    -change was shipped again, or the deploy or cleanup command is another. `close --check` prints
    -`approves` with its question, a key to the two commands it named, and the run that follows a yes
    -takes it as `--approved <key>`. A finishing run whose commands no yes named refuses before it changes
    -anything, however they reached this checkout. The first question's preview also names each file the
    -change itself takes off the main checkout's disk when it lands (`deletes`), since the run that does
    -it asks nothing.
    ...
    </persisted-output>

### Call 9

Command:
    sed -n 385,441p tests/test_pull_request.py; sed -n 642,660p tests/test_pull_request.py; grep -n "def gh\b" -B3 -A30 tests/conftest.py; grep -n "def _proposed" -A8 tests/test_pull_request.py
Exit: 0
Output:
    580-        else {"issues": [], "calls": []}
    581-    )
    582-
    583-
    584-# Claude Code, as a fake `claude` on PATH that replies as each test sets, so the factory's tests
    585-# (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.
    586-FAKE_CLAUDE = """\
    587-#!/usr/bin/env python3
    588-import json, os, re, sys
    589-
    590-# As a real session streams them (244): a Bash call for each command the reply cites with an
    961:def _proposed(root, capsys, monkeypatch, slug: str = "thing", **more) -> tuple[Path, str]:
    962-    """A change shipped and proposed."""
    963-    tree, branch = _shipped(root, slug, **more)
    964-    code, out = _yes(root, branch[:3], capsys, monkeypatch)
    965-    assert code == 0 and out["state"] == "proposed", out
    966-    return tree, branch
    967-
    968-
    969-def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 10

Command:
    S=$(mktemp -d) && echo $S && cat > $S/e2e.py <<'EOF'
    """End to end through the CLI: propose a change, a teammate pushes fixups, close --check, close."""
    import json, os, subprocess, sys
    from pathlib import Path
    W = Path(sys.argv[1]); S = Path(sys.argv[2])
    sys.path[:0] = [str(W / "tests"), str(W / "scripts")]
    import conftest, intents, test_pull_request as t

    (S / "bin").mkdir()
    (S / "bin" / "gh").write_text(conftest.FAKE_GH, encoding="utf-8"); (S / "bin" / "gh").chmod(0o755)
    os.environ.update(PATH=f"{S / 'bin'}{os.pathsep}{os.environ['PATH']}",
                      FAKE_GH_STATE=str(S / "gh.json"), FAKE_GH_REMOTE=str(t._bare(S)),
                      GIT_AUTHOR_NAME="Owner", GIT_AUTHOR_EMAIL="o@example.com",
                      GIT_COMMITTER_NAME="Owner", GIT_COMMITTER_EMAIL="o@example.com")
    root = t._repo(S)
    tree, branch = t._shipped(root)

    def cli(*args):
        p = subprocess.run(["uv", "run", "--quiet", "--script", str(W / "scripts/sdlc.py"), "close", "001", *args],
                           cwd=root, capture_output=True, text=True)
        print(f"--- close 001 {' '.join(args)} -> exit {p.returncode}")
        if p.stderr: print(p.stderr[-2000:])
        out = json.loads(p.stdout)
        for k in ("state", "asks", "question", "preview", "refusals", "done", "folded", "deletes", "next"):
            if k in out: print(f"  {k}: {out[k]}")
        return out

    out = cli("--check"); cli("--approved", out["approves"])
    theirs = t._teammate(S, t._bare(S))
    who = dict(GIT_AUTHOR_NAME="Rae", GIT_AUTHOR_EMAIL="rae@example.com")
    keep = {k: os.environ[k] for k in who}; os.environ.update(who)
    t._push_theirs(theirs, branch, {"fix.txt": "one\n"}, "Fix a typo")
    t._push_theirs(theirs, branch, {"thing.txt": "the change, fixed\n"}, "Fix the change")
    os.environ.update(keep)

    def state():
        return (t._git(root, "for-each-ref"), t._git(root, "count-objects", "-v"),
                (root / ".git/FETCH_HEAD").read_text() if (root / ".git/FETCH_HEAD").exists() else None,
                (root / ".git/sdlc-proposals.json").read_text(), t._git(tree, "status", "--porcelain"))
    before = state()
    out = cli("--check"); print("  fold:", out.get("fold")); print("--check wrote nothing:", state() == before)
    cli()
    cli("--approved", out["approves"])
    bare = t._bare(S)
    print(t._git(bare, "log", "--format=%h %an | %s", "--name-status", f"main..{branch}"))
    print(t._git(bare, "log", "-1", "--format=%B", f"{branch}~1"))
    print("local at remote change commit:", t._git(root, "rev-parse", branch) == t._git(bare, "rev-parse", f"{branch}~1"))
    print("tree clean:", t._git(tree, "status", "--porcelain") == "", "prs:", len(json.loads((S / "gh.json").read_text())["prs"]))
    cli("--check")
    t._merge(S, bare, lambda: json.loads((S / "gh.json").read_text()), branch) if False else None
    EOF
    uv run --group dev python $S/e2e.py "$PWD" $S
Exit: 0
Output:
      next: GitHub merges it once the repo's rules pass; then /sdlc:close 001
    6c09726 Owner | Close 001-thing

    D	.sdlc/work/001-thing/intent.md
    2245ef8 Owner | ship 001-thing

    A	.sdlc/work/001-thing/intent.md
    A	fix.txt
    A	thing.txt
    ship 001-thing

    Co-authored-by: Rae <rae@example.com>
    local at remote change commit: True
    tree clean: True prs: 1
    --- close 001 --check -> exit 0
      state: proposed
      asks: False
      refusals: []
      done: []
      next: GitHub merges it once the repo's rules pass; then /sdlc:close 001

### Call 11

Command:
    grep -n "_foreign_commits\|remote_branch\|_read_fixups\|def _close_dropped\|def _wait\|def _finish\|def _say_closed\|_unmerged" scripts/closing.py; sed -n "/^def _close_pr(c/,/^def _tracker_refusals/p" scripts/closing.py; sed -n "/^def _close_dropped/,+60p" scripts/closing.py
Exit: 0
Output:
    def _question(c: _Close, step: str) -> str:
        """The question close's WAIT asks for this run, word for word: everything the run does, and,
        while the change isn't merged, everything a later run does without asking again."""
        b, base, remote, n = c.branch, c.trunk or c.cfg["git"]["base"], c.remote, _number(c)
        pr = f"#{(c.entry or {}).get('number')}"
        tidy = "archive it to its GitHub issue, remove its worktree and delete its branch"
        named = _named(c.fold) if c.fold else ""
        shipped = " and with what was shipped since" if step == "fold again" else ""
        later = (
            f"then, on a later /sdlc:close {n}, bring that branch up to date with a leased push if "
            f"{base} has moved, or, once merged, fast-forward {base}, {tidy}"
        )
        asked = {
            "propose": (
                f'Propose {b}: push its branch with its "Close {b}" commit to {remote} and open a pull '
                f"request into {base}, which GitHub merges by rebase once its rules pass; {later}"
            ),
            "again": (
                f"Propose {b} again: push what was shipped since to its branch on {remote} with a "
                f"lease and update {pr}, which GitHub merges by rebase once its rules pass; {later}"

### Call 12

Command:
    uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 36%]
    .......................s................................................ [ 73%]
    .....................................................                    [100%]
    196 passed, 1 skipped in 345.24s (0:05:45)

### Call 13

Command:
    mkdir <tmp>/tmp.cAKE3KERjl/again
Exit: 75
Output:
    533-fold-teammate-fixups: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 14

Command:
    mkdir <tmp>/tmp.cAKE3KERjl/again
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    uv run --group dev python <tmp>/tmp.cAKE3KERjl/e2e.py "$PWD" <tmp>/tmp.cAKE3KERjl/again
Exit: 0
Output:
      next: GitHub merges it once the repo's rules pass; then /sdlc:close 001
    95a7ebd Owner | Close 001-thing

    D	.sdlc/work/001-thing/intent.md
    360106b Owner | ship 001-thing

    A	.sdlc/work/001-thing/intent.md
    A	fix.txt
    A	thing.txt
    ship 001-thing

    Co-authored-by: Rae <rae@example.com>
    local at remote change commit: True
    tree clean: True prs: 1
    --- close 001 --check -> exit 0
      state: proposed
      asks: False
      refusals: []
      done: []
      next: GitHub merges it once the repo's rules pass; then /sdlc:close 001

