GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Weighed: check 1070.2s here, land_remote 65.5s overhead, so remote
Remote: land_remote
Build: f884a0bdb888a1bc
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 441.0
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
            assert code == 0 and "unrun" not in out, out
            [(argv, commands, weight)] = seen
            assert argv[-2:] == ["--resume", session], "the reviewer keeps what it read"
    >       assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
    E       assert "Your command...tree's index." == 'Your command...ng before it.'
    E
    E         Skipping 376 identical leading characters in diff, use -v to show
    E         -  before it.
    E         +  before it.
    E         ?            +
    E         +
    E         + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive c2e92e62c116a8a02d80833de4e805d3a2e03f66 | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$d.zip" c2e92e62c116a8a02d80833de4e805d3a2e03f66; Expand-Archive "$d.zip" -DestinationPath $d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.
    
    tests/test_land_base.py:1078: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_base.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped - assert "Your reply h...tree's index." == 'Your reply h...ng before it.'
    
      Skipping 283 identical leading characters in diff, use -v to show
      -  before it.
      +  before it.
      ?            +
      +
      + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive 4a43cdf6f7b648e99be6e2c9ebb078cdba5683cf | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$d.zip" 4a43cdf6f7b648e99be6e2c9ebb078cdba5683cf; Expand-Archive "$d.zip" -DestinationPath $d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.
    FAILED tests/test_land_base.py::test_a_landing_bare_changes_is_mended_never_arbitrated - assert "Your reply s...tree's index." == 'Your reply s...eds changing.'
    
      Skipping 353 identical leading characters in diff, use -v to show
      - s changing.
      + s changing.
      ?            +
      +
      + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive 279ec395c2ce977693f8c7f2107d55b9aebb943e | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$d.zip" 279ec395c2ce977693f8c7f2107d55b9aebb943e; Expand-Archive "$d.zip" -DestinationPath $d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.
    FAILED tests/test_land_base.py::test_a_landing_unrun_pass_is_mended_not_counted - assert "Your command...tree's index." == 'Your command...ng before it.'
    
      Skipping 376 identical leading characters in diff, use -v to show
      -  before it.
      +  before it.
      ?            +
      +
      + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive c2e92e62c116a8a02d80833de4e805d3a2e03f66 | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$d.zip" c2e92e62c116a8a02d80833de4e805d3a2e03f66; Expand-Archive "$d.zip" -DestinationPath $d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.
    3 failed, 2375 passed, 1 skipped in 341.77s (0:05:41)
    remote-gate-time 83.110 tests/test_adoption.py
    remote-gate-time 38.678 tests/test_archive.py
    remote-gate-time 1.663 tests/test_base_ci.py
    remote-gate-time 17.991 tests/test_bugs.py
    remote-gate-time 0.921 tests/test_comment_health.py
    remote-gate-time 2.489 tests/test_config_resolution.py
    remote-gate-time 0.042 tests/test_decision_alternatives.py
    remote-gate-time 1.059 tests/test_defaults.py
    remote-gate-time 10.926 tests/test_deploy.py
    remote-gate-time 3.213 tests/test_evals.py
    remote-gate-time 34.101 tests/test_factory_decisions.py
    remote-gate-time 2.036 tests/test_factory_docs.py
    remote-gate-time 26.666 tests/test_factory_loop.py
    remote-gate-time 16.647 tests/test_factory_ui.py
    remote-gate-time 1.344 tests/test_folder_ignores.py
    remote-gate-time 6.098 tests/test_groom.py
    remote-gate-time 10.532 tests/test_host_cases.py
    remote-gate-time 0.376 tests/test_inbox.py
    remote-gate-time 42.745 tests/test_land_base.py
    remote-gate-time 37.724 tests/test_land_checks.py
    remote-gate-time 34.021 tests/test_land_question.py
    remote-gate-time 4.289 tests/test_next_up.py
    remote-gate-time 1.807 tests/test_output_checks.py
    remote-gate-time 8.542 tests/test_patch_lifecycle.py
    remote-gate-time 6.230 tests/test_prompt_paths.py
    remote-gate-time 13.199 tests/test_proposal_lifecycle.py
    remote-gate-time 3.951 tests/test_register_edits.py
    remote-gate-time 6.195 tests/test_register_lands.py
    remote-gate-time 8.200 tests/test_release_lifecycle.py
    remote-gate-time 0.102 tests/test_run_records.py
    remote-gate-time 5.386 tests/test_setup_lifecycle.py
    remote-gate-time 125.772 tests/test_train_loop.py
    remote-gate-time 96.755 tests/test_train_patch.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land_base.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped - assert "Your reply h...tree's index." == 'Your reply h...ng before it.'
    FAILED tests/test_land_base.py::test_a_landing_bare_changes_is_mended_never_arbitrated - assert "Your reply s...tree's index." == 'Your reply s...eds changing.'
    FAILED tests/test_land_base.py::test_a_landing_unrun_pass_is_mended_not_counted - assert "Your command...tree's index." == 'Your command...ng before it.'
    Remote gate red (red at gate (3): pytest): run 52850042712
