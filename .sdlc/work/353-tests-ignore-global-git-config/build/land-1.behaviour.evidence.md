# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c7dbd6ee-0509-437a-98f5-b5402d91c631
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config/.sdlc/work/353-tests-ignore-global-git-config && ls -R . && cat intent.md spec.md decisions.md checks.md 2>/dev/null; cat build/round-*.gate.md | head -60
Exit: 0
Output:
        Plugin directory checks for <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        About these checks:

          ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plu

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
        Validating plugin manifest: <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config/plugins/factory/.claude-plugin/plugin.json

        Provides:

### Call 2

Command:
    git diff f5f949c7e77c6944905fcb68ffb924bb5f1e53e7...HEAD --stat && git diff f5f949c7e77c6944905fcb68ffb924bb5f1e53e7...HEAD -- . ':!.sdlc/work'
Exit: 0
Output:
    +    home = tmp_path / "home"
    +    (home / ".config" / "git").mkdir(parents=True)
    +    (home / ".gitconfig").write_text(hostile, encoding="utf-8", newline="\n")
    +    (home / ".config" / "git" / "config").write_text(hostile, encoding="utf-8", newline="\n")
    +    system = tmp_path / "system-gitconfig"
    +    system.write_text(hostile, encoding="utf-8", newline="\n")
    +    monkeypatch.setenv("HOME", str(home))
    +    monkeypatch.setenv("XDG_CONFIG_HOME", str(home / ".config"))
    +    monkeypatch.setenv("GIT_CONFIG_SYSTEM", str(system))
    +
    +    done = _commit_in_scratch(tmp_path / "isolated")
    +    assert done.returncode == 0, done.stderr
    +
    +    monkeypatch.delenv("GIT_CONFIG_GLOBAL", raising=False)
    +    signed = _commit_in_scratch(tmp_path / "global")
    +    assert signed.returncode != 0, "the stand-in global config never asked to sign"
    +    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "no-such-config"))
    +    monkeypatch.delenv("GIT_CONFIG_NOSYSTEM", raising=False)
    +    signed = _commit_in_scratch(tmp_path / "system")
    +    assert signed.returncode != 0, "the stand-in system config never asked to sign"

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config && git status --short; cd .sdlc/work/353-tests-ignore-global-git-config && cat build/land-1.gate.md | head -20; cat reviews/round-1/behaviour.md decision.md findings.md entries.md build/round-1.md
Exit: 0
Output:
    **The intent's open question:** no test depended on a global git setting. Every test now runs with an empty global config, and the whole suite passed. No test reads your real config, so none needed to opt out.

    **`plan.md`:** none. This is Tier 1 and touches only three test files.

    **`notes.md`:** nothing added.

    **Windows:** the new test is `portable` because the fixture also covers the Windows CI job. I couldn't run it on Windows here. It assumes Git for Windows reads `HOME` for its global config, which is its documented behaviour.

    - DECISION: [default] Put the new test in `tests/test_suite_shape.py` rather than a new file. Going ahead with that unless told otherwise.
      - OPTION: `tests/test_suite_shape.py` — it already holds tests about the suite itself; one more test makes the file a bit longer
      - OPTION: a new `tests/test_git_isolation.py` — easier to find by name; adds one more small file
      - WHY: that file's docstring says it holds checks on the suite itself, which this test is

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
    $ uv run --group dev ruff check tests/conftest.py tests/test_suite_shape.py tests/test_adoption.py && uv run --group dev ruff format --check tests/conftest.py tests/test_suite_shape.py tests/test_adoption.py
    $ uv run --group dev pytest -q tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config && grep -nE 'scope="(session|module|package|class)"|env=\{|GIT_CONFIG|monkeypatch\.undo|clearenv|environ\.clear|setup_module|setup_class|env -i' -r tests plugins/factory/tests *.sh pyproject.toml 2>/dev/null
Exit: 2
Output:
    tests/conftest.py:14:@pytest.fixture(scope="session")
    tests/conftest.py:28:    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_git_config))
    tests/conftest.py:29:    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    tests/test_host_cases.py:623:    monkeypatch.undo()
    tests/test_evidence_record.py:471:    monkeypatch.undo()
    tests/test_train.py:299:    monkeypatch.undo()
    tests/test_train.py:1895:    monkeypatch.undo()
    tests/test_holding.py:393:    monkeypatch.undo()
    tests/test_holding.py:1078:    monkeypatch.undo()
    tests/test_suite_shape.py:75:    `GIT_CONFIG_GLOBAL` at an empty file and sets `GIT_CONFIG_NOSYSTEM` for every test, and each
    tests/test_suite_shape.py:87:    monkeypatch.setenv("GIT_CONFIG_SYSTEM", str(system))
    tests/test_suite_shape.py:92:    monkeypatch.delenv("GIT_CONFIG_GLOBAL", raising=False)
    tests/test_suite_shape.py:95:    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "no-such-config"))
    tests/test_suite_shape.py:96:    monkeypatch.delenv("GIT_CONFIG_NOSYSTEM", raising=False)
    tests/in_process.py:131:        os.environ.clear()
    tests/in_process.py:140:        os.environ.clear()
    tests/test_land.py:4630:    monkeypatch.undo()

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config/tests && for f in test_host_cases.py:623 test_evidence_record.py:471 test_train.py:299 test_train.py:1895 test_holding.py:393 test_holding.py:1078 test_land.py:4630; do n=${f#*:}; file=${f%:*}; echo "=== $f"; awk -v n=$n '/^def /{start=NR; buf=""; inside=1} inside{buf=buf NR": "$0"\n"} NR>=n && inside && NR>n && /^(def |@|[A-Za-z_])/ && !(NR==start){print buf; exit}' $file; done; sed -n 110,150p in_process.py
Exit: 0
Output:
            os.environ.clear()
            os.environ.update(env)
            sys.stdin, sys.stdout, sys.stderr = io.StringIO(""), out, err
            factory.LOOP_MARKERS.clear()
            yield out, err
        finally:
            _DEPTH[0] -= 1
            sys.argv = saved[0]
            os.chdir(saved[1])
            os.environ.clear()
            os.environ.update(saved[2])
            sys.stdin, sys.stdout, sys.stderr = saved[3:]
            factory.LOOP_MARKERS.clear()
            factory.LOOP_MARKERS.update(markers)
            depth.clear()
            depth.update(held_before)


    def _exit(main) -> int:
        """`main()`'s exit as a process's: its return, or a `SystemExit`'s code (argparse's `error`

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config && grep -n 'monkeypatch.undo' tests/*.py; S=$(mktemp -d /tmp/b353l.XXXXXX) && mkdir -p "$S/home" && printf '[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n' > "$S/home/.gitconfig" && cp "$S/home/.gitconfig" "$S/system" && echo "$S"; uv cache dir; uv python dir
Exit: 0
Output:
    tests/test_host_cases.py:623:    monkeypatch.undo()
    tests/test_land.py:4630:    monkeypatch.undo()
    tests/test_evidence_record.py:471:    monkeypatch.undo()
    tests/test_train.py:299:    monkeypatch.undo()
    tests/test_train.py:1895:    monkeypatch.undo()
    tests/test_holding.py:393:    monkeypatch.undo()
    tests/test_holding.py:1078:    monkeypatch.undo()
    /tmp/b353l.8evhGl
    <home>/.cache/uv
    <home>/.local/share/uv/python

### Call 7

Command:
    HOME=/tmp/b353l.8evhGl/home XDG_CONFIG_HOME=/tmp/b353l.8evhGl/home/.config GIT_CONFIG_SYSTEM=/tmp/b353l.8evhGl/system UV_CACHE_DIR=<home>/.cache/uv UV_PYTHON_INSTALL_DIR=<home>/.local/share/uv/python uv run --group dev pytest -q tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock tests/test_train.py::test_resolve_continue_reads_rebase_head_once tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_host_cases.py::test_a_timed_out_scope_on_windows_kills_the_tree tests/test_holding.py::test_hold_wait_returns_at_its_bound_still_waiting
Exit: 1
Output:
      "refusals": [],
      "ran": "merged code"
    }
    {
      "done": [],
      "refusals": [],
      "ran": "merged code"
    }
      created  worktree <tmp>/pytest-of-<user>/pytest-277/test_the_handoff_passes_the_ho0/repo/.claude/worktrees/001-reopen  (branch 001-reopen, from main, main checkout /private/var/folders
      created  <tmp>/pytest-of-<user>/pytest-277/test_the_handoff_passes_the_ho0/repo/.claude/worktrees/001-reopen/.sdlc/work/001-reopen/intent.md  (plugin template)

    ■ 001-reopen — tier 1, stage: plan
        next: fill in <tmp>/pytest-of-<user>/pytest-277/test_the_handoff_passes_the_ho0/repo/.claude/worktrees/001-reopen/.sdlc/work/001-reopen/intent.md (Problem → Outcome → Approach)
    ■ shipped 001-reopen  (stage: shipped, 2026-12-13): commit .sdlc/work/001-reopen/ with the change
      staged .sdlc/last-id
      staged .sdlc/work/001-reopen/intent.md
      staged 001-reopen.txt
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock
    1 failed, 4 passed in 60.38s (0:01:00)

### Call 8

Command:
    for f in tests/test_evidence_record.py:471 tests/test_holding.py:393; do file=${f%:*}; n=${f#*:}; awk -v n=$n 'NR<=n && /^def /{name=$0; s=NR} NR==n{print FILENAME": "s": "name}' $file; done; sed -n 450,480p tests/test_evidence_record.py; sed -n 370,400p tests/test_holding.py
Exit: 0
Output:
        intent.write_text(text.replace("stage: design", "stage: build"), encoding="utf-8")
        out = _waits(capsys, tree)
        assert out["waits_on"] and out["hold"] is None, out
        assert out["question"] == factory.build_question(out, None, [])
        assert out["preview"] == factory.build_preview(out, None, None, [])

        intent.write_text(text.replace("stage: design", "stage: plan"), encoding="utf-8")
        upgrade = {"round": 2, "decision": "D1", "answer": "upgrade to Tier 2"}
        monkeypatch.setattr(factory, "read_upgrade", lambda folder: (upgrade, None))
        out = _waits(capsys, tree)
        assert out["upgraded"] and out["waits_on"] and out["hold"] is None, out
        assert out["question"] == factory.build_question(out, None, [])
        monkeypatch.undo()

        intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8")
        restart = {"archive": "decision-1.md", "round": 3}
        monkeypatch.setattr(factory, "restart_state", lambda folder: (restart, None))
        out = _waits(capsys, tree)
        assert out["restart"] and out["waits_on"] and out["hold"] is None, out
        assert out["question"] == factory.build_question(out, None, [])

### Call 9

Command:
    HOME=/tmp/b353l.8evhGl/home XDG_CONFIG_HOME=/tmp/b353l.8evhGl/home/.config GIT_CONFIG_SYSTEM=/tmp/b353l.8evhGl/system UV_CACHE_DIR=<home>/.cache/uv UV_PYTHON_INSTALL_DIR=<home>/.local/share/uv/python uv run --group dev pytest -q tests/test_suite_shape.py tests/test_adoption.py tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_holding.py::test_nothing_waiting_leaves_the_question_as_it_was
Exit: 0
Output:
    ............................                                             [100%]
    28 passed in 99.04s (0:01:39)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.81s

## Run 2

Session: 84307313-1273-43b2-8ce3-d4e4617f2aaf
Task: land-mend
Replaced: 34709dc52504613b

### Call 1

Command:
    git diff f5f949c7e77c6944905fcb68ffb924bb5f1e53e7...HEAD --stat
Exit: 0
Output:
     .../353-tests-ignore-global-git-config/entries.md  |  11 +
     .../353-tests-ignore-global-git-config/findings.md |  30 ++
     .../353-tests-ignore-global-git-config/intent.md   |  80 ++++
     .../reviews/round-1/behaviour.md                   |  28 ++
     .../reviews/round-1/code.md                        |  17 +
     .../reviews/round-1/docs.md                        |  22 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   6 +
     .../runs/land-step.md                              |   6 +
     .../runs/mend-causes                               |   1 +
     .../353-tests-ignore-global-git-config/runs/mended |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     tests/conftest.py                                  |  17 +-
     tests/test_adoption.py                             |  11 +-
     tests/test_suite_shape.py                          |  43 ++
     26 files changed, 1089 insertions(+), 9 deletions(-)

### Call 2

Command:
    ls .sdlc/work/353-tests-ignore-global-git-config .sdlc/work/353-tests-ignore-global-git-config/build .sdlc/work/353-tests-ignore-global-git-config/reviews .sdlc/work/353-tests-ignore-global-git-config/reviews/land-1
Exit: 0
Output:
    findings.md
    intent.md
    reviews
    runs

    .sdlc/work/353-tests-ignore-global-git-config/build:
    land-1.behaviour.evidence.md
    land-1.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/353-tests-ignore-global-git-config/reviews:
    land-1
    round-1

    .sdlc/work/353-tests-ignore-global-git-config/reviews/land-1:
    behaviour.md

### Call 3

Command:
    git diff f5f949c7e77c6944905fcb68ffb924bb5f1e53e7...HEAD -- tests
Exit: 0
Output:
    +    home = tmp_path / "home"
    +    (home / ".config" / "git").mkdir(parents=True)
    +    (home / ".gitconfig").write_text(hostile, encoding="utf-8", newline="\n")
    +    (home / ".config" / "git" / "config").write_text(hostile, encoding="utf-8", newline="\n")
    +    system = tmp_path / "system-gitconfig"
    +    system.write_text(hostile, encoding="utf-8", newline="\n")
    +    monkeypatch.setenv("HOME", str(home))
    +    monkeypatch.setenv("XDG_CONFIG_HOME", str(home / ".config"))
    +    monkeypatch.setenv("GIT_CONFIG_SYSTEM", str(system))
    +
    +    done = _commit_in_scratch(tmp_path / "isolated")
    +    assert done.returncode == 0, done.stderr
    +
    +    monkeypatch.delenv("GIT_CONFIG_GLOBAL", raising=False)
    +    signed = _commit_in_scratch(tmp_path / "global")
    +    assert signed.returncode != 0, "the stand-in global config never asked to sign"
    +    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "no-such-config"))
    +    monkeypatch.delenv("GIT_CONFIG_NOSYSTEM", raising=False)
    +    signed = _commit_in_scratch(tmp_path / "system")
    +    assert signed.returncode != 0, "the stand-in system config never asked to sign"

### Call 4

Command:
    ls .sdlc/work/353-tests-ignore-global-git-config/checks.md; git status --short
Exit: 0
Output:
    ls: .sdlc/work/353-tests-ignore-global-git-config/checks.md: No such file or directory
     M .sdlc/work/353-tests-ignore-global-git-config/runs/costs.jsonl
     M .sdlc/work/353-tests-ignore-global-git-config/runs/land-step.md
     M .sdlc/work/353-tests-ignore-global-git-config/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/353-tests-ignore-global-git-config/build/land-1.behaviour.evidence.md
    ?? .sdlc/work/353-tests-ignore-global-git-config/build/land-1.gate.md
    ?? .sdlc/work/353-tests-ignore-global-git-config/reviews/land-1/
    ?? .sdlc/work/353-tests-ignore-global-git-config/runs/land-times.jsonl

### Call 5

Command:
    grep -n 'monkeypatch.undo' tests/*.py
Exit: 0
Output:
    tests/test_host_cases.py:623:    monkeypatch.undo()
    tests/test_land.py:4630:    monkeypatch.undo()
    tests/test_evidence_record.py:471:    monkeypatch.undo()
    tests/test_holding.py:393:    monkeypatch.undo()
    tests/test_holding.py:1078:    monkeypatch.undo()
    tests/test_train.py:299:    monkeypatch.undo()
    tests/test_train.py:1895:    monkeypatch.undo()

### Call 6

Command:
    S=$(mktemp -d /tmp/b353r.XXXXXX) && mkdir -p "$S/home/<name>/git" && printf '[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n' > "$S/home/.gitconfig" && cp "$S/home/.gitconfig" "$S/home/<name>/git/config" && cp "$S/home/.gitconfig" "$S/system" && echo "$S"
Exit: 0
Output:
    /tmp/b353r.O8mNVx

### Call 7

Command:
    UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r.O8mNVx/home XDG_CONFIG_HOME=/tmp/b353r.O8mNVx/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r.O8mNVx/system uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock tests/test_train.py::test_resolve_continue_reads_rebase_head_once tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_host_cases.py::test_a_timed_out_scope_on_windows_kills_the_tree tests/test_holding.py::test_hold_wait_returns_at_its_bound_still_waiting
Exit: 1
Output:
      "refusals": [],
      "ran": "merged code"
    }
    {
      "done": [],
      "refusals": [],
      "ran": "merged code"
    }
      created  worktree <tmp>/pytest-of-<user>/pytest-280/test_the_handoff_passes_the_ho0/repo/.claude/worktrees/001-reopen  (branch 001-reopen, from main, main checkout /private/var/folders
      created  <tmp>/pytest-of-<user>/pytest-280/test_the_handoff_passes_the_ho0/repo/.claude/worktrees/001-reopen/.sdlc/work/001-reopen/intent.md  (plugin template)

    ■ 001-reopen — tier 1, stage: plan
        next: fill in <tmp>/pytest-of-<user>/pytest-280/test_the_handoff_passes_the_ho0/repo/.claude/worktrees/001-reopen/.sdlc/work/001-reopen/intent.md (Problem → Outcome → Approach)
    ■ shipped 001-reopen  (stage: shipped, 2026-12-13): commit .sdlc/work/001-reopen/ with the change
      staged .sdlc/last-id
      staged .sdlc/work/001-reopen/intent.md
      staged 001-reopen.txt
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock
    1 failed, 4 passed in 11.95s

### Call 8

Command:
    UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r.O8mNVx/home XDG_CONFIG_HOME=/tmp/b353r.O8mNVx/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r.O8mNVx/system uv run --group dev pytest -q -p no:cacheprovider tests/test_suite_shape.py tests/test_adoption.py tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_holding.py::test_nothing_waiting_leaves_the_question_as_it_was
Exit: 0
Output:
    ............................                                             [100%]
    28 passed in 109.86s (0:01:49)

### Call 9

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.99s

