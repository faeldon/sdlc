# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4bc37107-2943-448c-a1fd-bd77d0642509
Task: review

### Call 1

Command:
    ls .sdlc/work/527-*/ .sdlc/work/527-*/build .sdlc/work/527-*/reviews/*; echo $SDLC_CPUS; git log --oneline -8; git status --short
Exit: 0
Output:
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/drop/SKILL.md
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_deploy_lifecycle.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_stage_lifecycle.py
     M tests/test_train.py
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? skills/close/pull-request.md
    ?? tests/test_proposal_lifecycle.py
    ?? tests/test_pull_request.py

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/.sdlc/work/527-land-through-a-pull-request && cat intent.md spec.md checks.md
Exit: 0
Output:
    close (`cmd_close()` and `_push()` in `scripts/closing.py`). A team that reviews through pull
    requests can't use that. Its base branch is protected, so the push is refused, and it wants a
    teammate's approval and its own CI on a PR before anything reaches the base branch. Today such a
    team has to land by hand outside the plugin: it pushes the branch, opens a PR, merges it on GitHub,
    and then has no `Close` commit on the base branch's first-parent line. `closed_changes()`, release,
    retro and metrics all read that line, so the change is lost to all of them.

    The register entry (2026-12-21-6, first filed as 2026-10-24-6) asked for "an opt-in way of landing,
    not a default". The design discussion of 2026-12-22 settled its shape, and the notes beside this
    intent hold the reasoning. The person asked for this first phase to ship alone, "carefully so we
    don't introduce a lot of rework", and to be built supervised, never by autopilot.

    ## Outcome

    - With `[git] land = "pr"` on the base branch, close's first run behind its WAIT does five things.
      It makes the `Close` commit on the change's own branch, pushes that branch, opens a PR whose body
      carries the intent and `Closes #N`, turns on GitHub's auto-merge with the rebase method only, and
      records that the change is proposed. Ship is unchanged and still never pushes.
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/.sdlc/work/527-land-through-a-pull-request && cat decisions.md build/round-2.gate.md build/round-2.md reviews/round-1/behaviour.md
Exit: 0
Output:
    - My scenario didn't run the board, a conflicting rebase, a change shipped again, or the factory refusals. The two named test files cover the first three, and the `-k pr_mode` run covers the refusals.
    - The whole suite's result is the gate record `build/round-1.gate.md` (PASS, round scope). I didn't rerun it.
    - My first scenario attempt used a malformed `Raised by:` line, and close rightly refused it.
    - One setup command exited 75 because the machine's slots were short. It ran on the second try.

    **checks.md** (read, not run):
    - **`the docs describe landing through a pull request`:** I expect it to pass. I read the REFERENCE section and the `closing.py` docstring, and searched the other docs for their pull-request text. Each said its part.
    - **`a local close's tests are unedited`:** I expect it to pass. `git status` shows none of the five files changed.

    ## Evidence

    ```
    $ mkdir /tmp/e2e527.final && cp /tmp/e2e527.91cljl/e2e.py /tmp/e2e527.91cljl/more2.py /tmp/e2e527.91cljl/more.py /tmp/e2e527.final/
    $ python3 /tmp/e2e527.final/e2e.py "$PWD" /tmp/e2e527.final
    $ python3 /tmp/e2e527.final/more2.py "$PWD" /tmp/e2e527.final
    $ cd /tmp/e2e527.final/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py retro > /tmp/e2e527.final/retro.json && grep -A6 '"pull_requests"' /tmp/e2e527.final/retro.json
    $ uv run --group dev pytest -q tests/test_pull_request.py tests/test_proposal_lifecycle.py
    $ uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -k pr_mode
    $ git status --short tests
    ```

### Call 4

Command:
    ls /tmp/e2e527* 2>/dev/null; cd <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request; grep -n "approved\|add_argument(\"--unrecorded\|add_argument(\"--check\|def cmd_close\|def _finish\|def _check_pr\|def _unmerged" scripts/closing.py scripts/sdlc.py | head -60; cat skills/close/pull-request.md; grep -n "^def \|^class " tests/test_pull_request.py | head -60
Exit: 0
Output:
    536:def _refused(root, capsys, monkeypatch, fake, *said: str) -> dict:
    549:def test_a_tracker_with_no_pull_requests_is_named(tmp_path, fake, capsys, monkeypatch) -> None:
    557:def test_numbers_from_elsewhere_are_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    570:def test_no_remote_is_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    577:def test_a_repo_without_rebase_merge_is_refused(
    589:def test_commits_only_the_local_base_has_are_refused(
    601:def test_another_change_s_open_deploy_is_refused(
    611:def test_the_refusals_a_local_close_has_still_hold(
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

### Call 5

Command:
    ls -ld /tmp/e2e527.final; cat /tmp/e2e527.final/e2e.py /tmp/e2e527.final/more2.py; sed -n 2880,3115p scripts/closing.py; sed -n 2285,2320p scripts/closing.py; ls /tmp/e2e527.final/bin
Exit: 0
Output:
    def _agreed(c: _Close, commands: dict) -> bool:
        """Whether a yes named exactly `commands`: the one just given, when the run carries its key,
        else the one the record keeps, where none at all is a yes to no command."""
        if c.asked:
            return c.asked == _commands_key(commands)
        return commands == ((c.entry or {}).get("approved") or {"deploy": None, "cleanup": None})


    def _approving(c: _Close, commands: dict) -> dict:
        """What a run that carries a yes adds to the record: `approved`, those `commands`, or nothing
        when the yes was given on others or the run carries none."""
        return {"approved": commands} if c.asked and _agreed(c, commands) else {}


    # ------------------------------------------------ what it refuses


    def _local_ahead(c: _Close) -> list[str]:
        """The refusal for commits the local base branch has and the remote lacks, listed with the
    gh

### Call 6

Command:
    mkdir /tmp/e2e527.r2 && cp /tmp/e2e527.final/e2e.py /tmp/e2e527.final/more2.py /tmp/e2e527.r2/
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    python3 /tmp/e2e527.r2/e2e.py "$PWD" /tmp/e2e527.r2
Exit: 0
Output:
      "change": "004-fourth",
      "main_checkout": "/private/tmp/e2e527.r2/repo",
      "archive": {
        "target": "github",
        "location": null
      },
      "refusals": [
        "/private/tmp/e2e527.r2/repo/.claude/worktrees/004-fourth has uncommitted or untracked files"
      ],
      "done": [],
      "skipped": [],
      "worktree": "/private/tmp/e2e527.r2/repo/.claude/worktrees/004-fourth",
      "branch": "004-fourth",
      "kind": "shipped",
      "land": "pr"
    }


    PRs: [(1002, '001-first', 'MERGED', {'mergeMethod': 'REBASE'}), (1003, '002-second', 'MERGED', {'mergeMethod': 'REBASE'}), (1005, '003-third', 'MERGED', {'mergeMethod': 'REBASE'}), (1007, '004-fourth', 'OPEN', {'mergeMethod': 'REBASE'})]
    merge/review calls: []

### Call 8

Command:
    python3 /tmp/e2e527.r2/more2.py "$PWD" /tmp/e2e527.r2
Exit: 0
Output:
          "shipped": {
            "changes": 1,
            "elapsed": 1182,
            "agent": 0,
            "in": 0,
            "cache_read": 0,
            "out": 0
          }
        },
        "by_group": {
          "tier 1, manual": {
            "changes": 1,
            "elapsed": 1182,
            "agent": 0,
            "in": 0,
            "cache_read": 0,
            "out": 0
          }
        }
      },

### Call 9

Command:
    grep -n "land_deploy\b.*=\|close_cleanup.*=" docs/REFERENCE.md | head; grep -n "def test_a_commit_that_never_merged\|def test_a_changed_command\|def test_the_question_names_what_leaves" -A45 tests/test_pull_request.py | head -150
Exit: 0
Output:
    1671-    assert out.get("deletes") == gone and set(named) <= set(out["preview"].splitlines()), out
    1672-    assert _yes(root, "001", capsys, monkeypatch)[0] == 0
    1673-    # Asked again while it waits, the question still names them.
    1674-    record = root / ".git" / "sdlc-proposals.json"
    1675-    entry = _record(root)[branch]
    1676-    record.write_text(json.dumps({branch: {**entry, "approved": {"deploy": "x"}}}))
    1677-    out = check()
    1678-    assert out["asks"] is True and set(named) <= set(out["preview"].splitlines()), out
    1679-    record.write_text(json.dumps({branch: entry}))
    1680-    _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\n"}, "Theirs")
    1681-    out = check()
    1682-    assert "isn't fetched" in out["deletes"].get("unknown", ""), out
    1683-    assert {k: out["deletes"][k] for k in gone} == gone
    1684-    _merge(tmp_path, remote, fake, branch)
    1685-    out = check()
    1686-    assert out["state"] == "merged" and "isn't fetched" in out["deletes"].get("unknown", ""), out
    1687-    assert {k: out["deletes"][k] for k in gone} == gone
    1688-    _git(root, "fetch", "-q", "origin")
    1689-    assert check()["deletes"] == gone
    1690-    assert (root / ".env").exists() and _close(root, "001", capsys, monkeypatch)[0] == 0

### Call 10

Command:
    sed -n 215,224p tests/test_pull_request.py; grep -n "clean\|auto_merge_refused\|refuse_auto\|allow_auto\|autoMergeAllowed" tests/conftest.py | head -20
Exit: 0
Output:
    CHANGE = {"branch": "001-thing", "base": "main", "title": "A thing", "body": "Why.\n", "sha": "a"}


    def _never_merges(state: dict) -> None:
        """R5: no call this plugin makes merges a pull request or reviews one."""
        bad = [c for c in state["calls"] if c[:2] in (["pr", "merge"], ["pr", "review"])]
        assert not bad, bad


    400:    if "autoMergeAllowed" in asked:
    407:                   "mergeCommitAllowed": False, "autoMergeAllowed": True}

### Call 11

Command:
    sed -n 270,285p tests/test_pull_request.py; grep -n "enablePullRequestAutoMerge\|refuse\|clean_status\|AUTO" tests/conftest.py | head; grep -n "def test_status_and_the_board_say" -A40 tests/test_pull_request.py | head -60
Exit: 0
Output:
    1815-        shown, card = _said(root, capsys, monkeypatch)
    1816-        assert words in shown and url in shown and (step is None or step in shown), shown
    1817-        assert card["column"] == "landing" and words in card["proposal"]["said"], card
    1818-        assert card["proposal"]["url"] == url and (step is None or step in card["next"])
    1819-        assert card["next"] == card["proposal"]["said"]
    1820-    assert len(fake.ran("pr")) == calls
    1821-
    1822-
    1823-def test_a_local_close_is_shown_as_before(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1824-    """R26: a shipped change with no proposal still says `/sdlc:close`, in either mode."""
    1825-    for config in (GITHUB, PR):
    1826-        home = tmp_path / str(len(config))
    1827-        home.mkdir()
    1828-        fake.set(issues=[])
    1829-        root = _repo(home, config)
    1830-        _shipped(root)
    1831-        shown, card = _said(root, capsys, monkeypatch)
    1832-        assert shown.split() == ["001", "thing", "→", "/sdlc:close", "001"]
    1833-        assert card["next"] == "/sdlc:close 001" and card["proposal"] is None
    1834-

### Call 12

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "never_lost or made_while_it_finishes or changed_command or waits_approves or leaves_the_disk or waits_on or refused_auto or measures_the_change_again or wrong_merge"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 66.51s (0:01:06)

### Call 13

Command:
    cat > /tmp/e2e527.r2/more3.py <<'EOF'
    import json, os, subprocess, sys
    from pathlib import Path
    W, S = Path(sys.argv[1]), Path(sys.argv[2])
    src = (S / "e2e.py").read_text()
    src = src[:src.index('cli("pr-check")')].replace('(S / "bin").mkdir(); ', '')
    src = src.replace('bare.parent.mkdir(parents=True)', 'bare.parent.mkdir(parents=True)')
    S3 = S / "three"; S3.mkdir()
    src = src.replace('W = Path(sys.argv[1]); S = Path(sys.argv[2])', 'W = Path(sys.argv[1]); S = Path(sys.argv[2]) / "three"')
    src = src.replace('(S / "bin/gh")', '(S / "bin").mkdir(); (S / "bin/gh")')
    src = src.replace('land = "pr"\\n', 'land = "pr"\\n[commands]\\nland_deploy = "echo {id} >> deployed"\\n')
    exec(src)
    (root / ".gitignore").open("a").write("deployed\n"); (root / ".env").write_text("secret\n")
    git(root, "add", "-A"); git(root, "commit", "-q", "-m", "env"); git(root, "push", "-q", "origin", "main")

    def show(p, *keys):
        o = json.loads(p.stdout)
        print(f"--- {p.args[5:]} exit {p.returncode}", json.dumps({k: o.get(k) for k in keys}, indent=1))
        return o

    t, b = shipped("alpha")
    git(t, "rm", "-q", "--cached", ".env"); (t / ".gitignore").open("a").write(".env\n")
    git(t, "commit", "-q", "-am", "stop tracking env")
    o = show(cli("close", "001", "--check", show=False), "question", "asks", "approves", "deletes", "refusals")
    show(cli("close", "001", "--approved", o["approves"], show=False), "done", "refusals", "state")

    print("\n## auto-merge off")
    s = gh(); saved = s["prs"][-1]["autoMergeRequest"]; s["prs"][-1]["autoMergeRequest"] = None
    s["auto_refused"] = "Pull request is in clean status"; (S / "gh.json").write_text(json.dumps(s))
    show(cli("close", "001", show=False), "state", "pr", "next", "refusals")
    print([l for l in cli("status", show=False).stdout.splitlines() if "001" in l])

    print("\n## shipped again, earlier head merged")
    (t / "fix.txt").write_text("fix\n"); git(t, "add", "-A"); git(t, "commit", "-q", "-m", "the fix")
    fix = git(t, "rev-parse", "HEAD")
    show(cli("close", "001", "--check", show=False), "state", "asks", "refusals")
    merge(b)
    show(cli("close", "001", "--check", show=False), "state", "asks", "refusals")
    show(cli("close", "001", show=False), "done", "refusals")
    print("fix still on branch:", git(root, "branch", "--contains", fix), "| deployed:", (root / "deployed").exists(), "| .env:", (root / ".env").exists())
    git(root, "branch", "kept", b)
    git(t, "reset", "-q", "--keep", git(root, "rev-parse", f"refs/sdlc/proposed/{b}^"))
    o = show(cli("close", "001", "--check", show=False), "state", "asks", "approves", "refusals", "deletes")
    show(cli("close", "001", show=False), "done", "refusals")
    print("deployed:", (root / "deployed").read_text(), "| kept has fix:", git(root, "rev-parse", "kept") == fix, "| .env on disk:", (root / ".env").exists())
    EOF
    python3 /tmp/e2e527.r2/more3.py "$PWD" /tmp/e2e527.r2
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/e2e527.r2/more3.py", line 11, in <module>
        exec(src)
      File "<string>", line 9, in <module>
      File "/opt/homebrew/anaconda3/lib/python3.9/pathlib.py", line 1323, in mkdir
        self._accessor.mkdir(self, mode)
    FileExistsError: [Errno 17] File exists: '/tmp/e2e527.r2/three/bin'

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/e2e527.r2/more3.py"); s = p.read_text()
    s = s.replace("""src = src.replace('(S / "bin/gh")', '(S / "bin").mkdir(); (S / "bin/gh")')""", """src = src.replace('(S / "bin/gh")', '(S / "bin").mkdir(); (S / "bin/gh")', 1)""")
    s = s.replace('S3 = S / "three"; S3.mkdir()', '(S / "three2").mkdir()').replace('/ "three"\'', '/ "three2"\'')
    p.write_text(s)
    EOF
    python3 /tmp/e2e527.r2/more3.py "$PWD" /tmp/e2e527.r2
Exit: 0
Output:
      "ignored": [
       ".env"
      ],
      "other": []
     }
    }
    --- ['close', '001'] exit 0 {
     "done": [
      "merge",
      "verify",
      "archive",
      "record landing",
      "remove worktree",
      "delete branch",
      "deploy"
     ],
     "refusals": []
    }
    deployed: 001
     | kept has fix: True | .env on disk: False

### Call 15

Command:
    grep -n -A2 "\-\-approved\|Close\` commit is made\|with a pull request recorded\|^### Landing through\|Its limits" docs/REFERENCE.md; grep -n "d-links\|d-issue" scripts/board.html; grep -n "proposed change\|LandedVia" docs/FEATURES.md; grep -n "pull-request.md" skills/close/SKILL.md; grep -n "pull_request" skills/drop/SKILL.md; grep -n "propose(change)\|proposal(ref)" docs/CONTRIBUTING.md; grep -n "_push_change\|PROPOSALS\|Landing through a pull" AGENTS.md | cut -c1-120; grep -n "forced push" scripts/closing.py; git status --short tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py
Exit: 0
Output:
    1092:    link: c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
    1095:    pull: c.proposal && /^https:\/\//.test(c.proposal.url || "") ? h("a", { class: "d-issue", href: c.proposal.url,
    1891:  $("d-links").replaceChildren(...[head.link, head.pull].filter(Boolean));
    1916:  $("d-links").replaceChildren("");
    1936:  $("d-links").replaceChildren("");
    59:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under the team's rules, a
    219:- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed; none on a local close. Specified: `
    46:`land: "pr"`, and `pull-request.md`, beside this file, says what each step does then. The plugin
    69:**With `land` `pr` in the JSON, read `pull-request.md` now**, whatever `config` says: the script
    43:that never merged, which `drop --check` then names as `pull_request`; and uncommitted work outside the change's folder is the human's to
    65:Show the human: the change, the stage it reached, its `pull_request` when it has one, the section,
    76:When `drop --check` gives `pull_request`, put `withdraw <pull_request> if it is still open, ` before
    431:- `propose(change)`: open a pull request from the pushed `change["branch"]` into `change["base"]`
    438:- `proposal(ref)`: one pull request read by number or branch: `{number, url, state, head, sha,
    187:**Landing through a pull request: `_close_pr()`,** where the base branch's `[git] land` is `"pr"`
    194:`PROPOSALS` in the git common dir, says how far close got; `status` and the board read it alone,
    201:REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.
    468:  already asks. `_push_change()`, the one forced push, is called only by close's `_propose()`, for
    33:the one forced push, called only by `_propose()`: a change's own branch, never the base's, with a
    2607:    plugin's only forced push, and only this far: with a lease naming the exact commit expected

### Call 16

Command:
    grep -n -B3 -A2 "waits on instead\|says what it waits\|pull request recorded" docs/REFERENCE.md; grep -n -B1 "the one forced push, called" scripts/closing.py; grep -n "Sdlc-LandedVia\|from the close that finds it" AGENTS.md | cut -c1-120
Exit: 0
Output:
    1116-/sdlc:close NNN` line, but `→ /sdlc-factory:land NNN` for one a stopped train put back (its
    1117-landing commit on its branch, no `Close` commit for it on the base), which lands again through the
    1118-train's gate, and a factory landing in flight on its change's line. A shipped change with a pull
    1119:request recorded says what it waits on instead, with its next step and its URL (*Landing through a
    1120-pull request*). While a patch round runs on a
    1121-put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
    32-`cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is
    33:the one forced push, called only by `_propose()`: a change's own branch, never the base's, with a
    177:same lock (through a pull request, from the close that finds it merged), then `stopped` once it
    195:never the tracker (`proposal_said()`). `Sdlc-LandedVia` says how many commits to count back from

### Call 17

Command:
    git status --short
Exit: 0
Output:
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/drop/SKILL.md
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_deploy_lifecycle.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_stage_lifecycle.py
     M tests/test_train.py
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? skills/close/pull-request.md
    ?? tests/test_proposal_lifecycle.py
    ?? tests/test_pull_request.py

