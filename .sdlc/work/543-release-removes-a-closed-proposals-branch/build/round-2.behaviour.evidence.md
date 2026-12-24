# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 09196361-00af-4fd9-8ce7-13ebd7bfa216
Task: review

### Call 1

Command:
    W=.sdlc/work/543-release-removes-a-closed-proposals-branch; ls $W $W/reviews/* $W/build; cat $W/intent.md $W/spec.md $W/checks.md; cat $W/decisions.md; cat $W/build/round-2.gate.md; git log --oneline main..HEAD; echo $SDLC_CPUS
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    1

### Call 2

Command:
    W=.sdlc/work/543-release-removes-a-closed-proposals-branch; cat $W/reviews/round-1/behaviour.md $W/build/round-2.md $W/build/round-2.files; git diff main...HEAD -- scripts skills docs AGENTS.md; grep -n "def test\|^def _\|^REF" tests/test_release_pull_request.py | tail -70
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 303s, so the command didn't run

### Call 3

Command:
    W=.sdlc/work/543-release-removes-a-closed-proposals-branch; cat $W/reviews/round-1/behaviour.md $W/build/round-2.md $W/build/round-2.files; git diff main...HEAD -- scripts skills docs AGENTS.md; git status --short | head; grep -n "def test\|^def _\|^REF" tests/test_release_pull_request.py | tail -70
Exit: 0
Output:
    1207:def test_a_remote_that_refuses_deletions_keeps_the_branch(tmp_path, fake, remote, capsys) -> None:
    1221:def test_a_leftover_never_stops_a_local_release(tmp_path, fake, remote, capsys, why) -> None:
    1244:def test_check_of_a_closed_one_writes_nothing(tmp_path, fake, remote, capsys, theirs) -> None:
    1255:def test_a_push_the_record_missed_is_still_release_s_own(
    1275:def test_a_proposal_with_no_pull_request_keeps_its_branch(
    1296:def _back_to_pr(root: Path) -> None:
    1303:def test_the_next_proposal_goes_on_after_a_closed_one(
    1326:def test_the_ref_keeps_the_commit_that_is_on_the_branch(
    1352:def test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal(
    1373:def test_one_pull_request_carries_every_unit(tmp_path, fake, remote, capsys, unit, tags) -> None:
    1386:def test_no_unit_is_tagged_when_one_can_t_be(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1408:def _all(root: Path) -> tuple:
    1418:def test_check_writes_nothing_and_words_each_question(tmp_path, fake, remote, capsys) -> None:
    1476:def test_the_plugin_s_own_cases_are_said_here_too(
    1487:def _said(root: Path, capsys, monkeypatch) -> str:
    1497:def test_status_shows_the_release_in_flight(
    1540:def test_a_release_in_flight_is_not_said_due_too(
    1567:def test_unreleased_says_a_release_is_in_flight(tmp_path, fake, remote, capsys) -> None:
    1591:def _tagged_here(root: Path, units: bool) -> None:
    1604:def test_publish_pushes_a_tag_the_base_moved_past(

### Call 4

Command:
    sed -n 1,75p tests/test_release_pull_request.py; sed -n 1000,1180p tests/test_release_pull_request.py; sed -n 1296,1372p tests/test_release_pull_request.py; grep -n "_others_commits\|def _leave_proposal" -A45 scripts/closing.py
Exit: 0
Output:
    4246-
    4247-def _save_release(r: _ReleasePr, **more) -> str | None:
    4248-    """Set the release's record, `r.entry` with `more` laid on: why not, or None. Under
    4249-    `_main_lock()`, by temp file and replace, so no reader sees half of it."""
    4250-    common = sdlc.git_common_dir(r.main)
    4251-    r.entry = {**(r.entry or {}), **more}
    4252-    if common is None:
    4253-        return "no git common dir to keep the release in"
    4254-    try:
    4255-        with _main_lock(r.main):
    4256-            sdlc._replace_json(common, common / sdlc.RELEASE_RECORD, r.entry)
    4257-    except OSError as e:
    4258-        return f"the release couldn't be recorded: {e}"
    4259-    return None
    4260-
    4261-
    4262-def _forget_release(main: Path, report: dict, keep: str | None = None) -> None:
    4263-    """Remove the release's record and its ref: a failure is said, never refused, since the release
    4264-    is over. With `keep`, release's own commit on a branch left on the remote, the ref stays on it,
    4265-    so the next proposal knows it for release's own (`_release_foreign()`)."""

### Call 5

Command:
    sed -n 75,200p tests/test_release_pull_request.py; grep -n "^def _set_config\|^def _register\|^def _land" -A8 tests/test_release_pull_request.py; grep -n "def fake\b" -B3 -A30 tests/test_pull_request.py; mktemp -d
Exit: 0
Output:
    204-            prs = [{**p, **(more if p["number"] == number else {})} for p in self()["prs"]]
    205-            self.set(prs=prs)
    206-
    207-        def ran(self, *start: str) -> list[list[str]]:
    208-            return [c for c in self()["calls"] if c[: len(start)] == list(start)]
    209-
    210-    return Fake()
    211-
    212-
    213-def _tracker(home: Path):
    214-    return sdlc._tracker_module("github").make(home, {"archive": {"target": "github"}})
    215-
    216-
    217-CHANGE = {"branch": "001-thing", "base": "main", "title": "A thing", "body": "Why.\n", "sha": "a"}
    218-
    219-
    220-def _never_merges(state: dict) -> None:
    221-    """R5: no call this plugin makes merges a pull request or reviews one."""
    222-    bad = [c for c in state["calls"] if c[:2] in (["pr", "merge"], ["pr", "review"])]
    <tmp>/tmp.MYjJoPceFd

### Call 6

Command:
    S=<tmp>/tmp.MYjJoPceFd; cat > "$S/test_e2e.py" <<'EOF'
    import json, subprocess, sys
    from pathlib import Path
    import pytest
    import test_release_pull_request as t

    fake, remote = t.fake, t.remote
    from test_pull_request import gh  # noqa

    def cli(root, *args):
        p = subprocess.run([sys.executable, str(Path(t.sdlc.__file__)), "release", *args],
                           cwd=root, capture_output=True, encoding="utf-8")
        out = json.loads(p.stdout)
        print("$ release", *args, "-> exit", p.returncode)
        print({k: out[k] for k in ("state", "leftover", "done", "skipped", "branch_left",
                                   "refusals", "question") if out.get(k)})
        return p.returncode, out

    @pytest.mark.parametrize("how", ["yes", "noyes", "theirs"])
    def test_run(tmp_path, fake, remote, capsys, how):
        print("\n=== ", how)
        root = t._repo(tmp_path)
        _, shown = cli(root, "--check")
        cli(root, "--approved", shown["approves"])
        t._shut(fake)
        t._set_config(root, t._config("local"))
        if how == "theirs":
            t.pr._push_theirs(t.pr._teammate(tmp_path, remote), t.BRANCH, {"a.txt": "x"}, "Their fixup")
        _, shown = cli(root, "--check")
        key = shown["leftover"]["approves"]
        cli(root, *(["--approved", key] if how == "yes" else []))
        print("branch", t._branch(remote), "ref", [r for r in t._refs(root).splitlines() if t.REF in r])
        t._back_to_pr(root)
        _, shown = cli(root, "--check")
        if shown.get("approves"):
            cli(root, "--approved", shown["approves"])
        else:
            cli(root)
        print("branch", t._branch(remote))
    EOF
    grep -n "^def gh\b\|def gh(" <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/tests/*.py
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/tests/conftest.py:582:def gh(tmp_path: Path, monkeypatch):
    <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/tests/test_upstream.py:97:    def gh(self, *args: str, stdin: str | None = None) -> subprocess.CompletedProcess:

### Call 7

Command:
    S=<tmp>/tmp.MYjJoPceFd && grep -v "import gh  # noqa" "$S/test_e2e.py" > "$S/test_run.py" && PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev/null "$S/test_run.py"
Exit: 0
Output:
    {'state': 'proposed', 'done': ['version files', 'commit', 'push branch', 'pull request']}
    branch 95c086e5f3df545de28f5f31a903c7bf74bee166
    .
    ===  theirs
    $ release --check -> exit 0
    {'skipped': ['version files (--check)', 'commit (--check)', 'push branch (--check)', 'pull request (--check)'], 'question': 'Release 0.5.0: set it in pkg.json, commit "Release 0.5.0" with these notes on a branch of its own, push it to origi
    $ release --approved 340631188c056520 -> exit 0
    {'state': 'proposed', 'done': ['version files', 'commit', 'push branch', 'pull request']}
    $ release --check -> exit 0
    {'leftover': {'branch': 'sdlc-release', 'remote': 'origin', 'sha': 'cb62c7810a4fe64ba71142890e44f0a238d246e5', 'number': 1000, 'deletes': None, 'why': "it holds commits release didn't push: cb62c7810a4fe64ba71142890e44f0a238d246e5. Keep wha
    $ release -> exit 0
    {'leftover': {'branch': 'sdlc-release', 'remote': 'origin', 'sha': 'cb62c7810a4fe64ba71142890e44f0a238d246e5', 'number': 1000, 'deletes': None, 'why': "it holds commits release didn't push: cb62c78 t: Their fixup. Keep what you want of them
    branch cb62c7810a4fe64ba71142890e44f0a238d246e5 ref ['refs/sdlc/proposed/sdlc-release 2b497d8ce6d85d067378f8e4004d05d99b0da3f5']
    $ release --check -> exit 1
    {'skipped': ['version files (--check)', 'commit (--check)', 'push branch (--check)', 'pull request (--check)'], 'refusals': ["sdlc-release on origin holds commits release didn't push, which it never overwrites: cb62c78 t: Their fixup. Keep
    $ release -> exit 1
    {'refusals': ["sdlc-release on origin holds commits release didn't push, which it never overwrites: cb62c78 t: Their fixup. Keep what you want of them on a branch of its own, then take them off origin yourself with `git push --force-with-le
    branch cb62c7810a4fe64ba71142890e44f0a238d246e5
    .
    3 passed in 68.77s (0:01:08)

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k 'somebody_pushed or only_their_commits or ref_keeps_the_commit or commit_on_top_of_a_leftover or next_proposal'
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 112 deselected in 23.05s

### Call 9

Command:
    git diff HEAD -- AGENTS.md docs/REFERENCE.md && git diff HEAD -- scripts/closing.py | head -60
Exit: 0
Output:
    +reentrant within a thread and inherited by a handed-off close through `LOCK_HELD_ENV` until that
    +child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so and the parent lets its own
    +lock go; `fcntl` and `msvcrt` are imported only inside the functions that need them.
     The measure step reads a factory run's files on the change's branch through
     `sdlc.run_records` (`scripts/run_records.py`): the git reads are here (`_branch_files()`),
     the parsing is the module's.
    @@ -2365,15 +2367,17 @@ def _local_ahead(c: _Close) -> list[str]:
         ]


    -def _others_commits(c, branch: str, sha: str, pushed: str | None) -> tuple[str, str]:
    +def _others_commits(
    +    c, branch: str, sha: str, pushed: str | None, *ours: str | None
    +) -> tuple[str, str]:
         """(the commits somebody else put on the remote's `branch`, now at `sha`, listed; the command
    -    that puts it back to what was `pushed` here, or takes it off the remote). `--check` never
    -    fetches them, so it may name the tip alone."""
    +    that puts it back to what was `pushed` here, or takes it off the remote). What `ours` hold is
    +    not somebody else's either. `--check` never fetches them, so it may name the tip alone."""
         if not c.check_only and not _held_here(c.main, sha):

