# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6a0997b0-3cee-4901-b637-7a308bd4bbc0
Task: review

### Call 1

Command:
    cd .sdlc/work/416-train-tests-build-each-setup-once && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
            out = subprocess.run(
        _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

        input = None, capture_output = True, timeout = None, check = True
        popenargs = (['git', '-C', '<tmp>/pytest-of-<user>/pytest-1547/popen-gw6/test_growth_reads_each_release0/repo', 'add', '-A'],)
        kwargs = {'text': True, 'env': environ({'AI_AGENT': 'claude-code_2-1-347_agent', 'ANACONDA_HOME': '/opt/homebrew/anaconda3', 'C...eads_each_release_tag (call)', 'SDLC_NO_CPU_READING': '1', 'SDLC_NO_MEMORY_READING': '1'}), 'stdout': -1,

            def run(*popenargs,
                    input=None, capture_output=False, timeout=None, check=False, **kwargs):
                """Run command with arguments and return a CompletedProcess instance.

                The returned instance will have attributes args, returncode, stdout and
                stderr. By default, stdout and stderr are not captured, and those attributes
                will be None. Pass stdout=PIPE and/or stderr=PIPE in order to capture them,
                or pass capture_output=True to capture both.
    317d1296 Retire 2026-12-17-3
    52c23a8e Close 407-train-reading-asks-git-less
    1853b971 The train's plain reading asks git less
    c4e3e395 Retire 2026-12-15-14
    cf42efcb Retire 2026-12-17-1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/416-train-tests-build-each-setup-once && grep -nE '^## Attempt|^Verdict|^Scope|^Exit' .sdlc/work/416-train-tests-build-each-setup-once/build/round-1.gate.md; cat .sdlc/work/416-train-tests-build-each-setup-once/notes.md; git status --short | head; git diff --stat HEAD~0 | tail -3; git log --oneline main..HEAD | head
Exit: 0
Output:
    started by `posix_spawn` in the tests) has made the whole file about 2.3 times faster, and these
    merges save about the same share of the touched tests (half) as the read expected. The figure
    was a target, not a pass mark.

    **The whole suite, the gate's share** (`factory.py check 416`, `./check.sh` under the gate's
    slots; pytest's own wall, then `time`'s):

    | | passed / skipped | pytest wall | real | user + sys |
    |---|---|---|---|---|
    | before | 6,381 / 76 | 440.0 s | 442.6 s | 2,204 s |
    | after | 6,368 / 76 | 453.1 s | 456.2 s | 2,166 s |

    The gate's wall time didn't measurably change: −38 s of CPU, but +13 s of wall in one run each
    on a loaded machine, which is within the noise. Since 396 the suite's wall depends on contention
    more than on these tests' serial time, so the ~50 s gate saving the read expected didn't show in
    a single pair of runs. Several alternated runs on a quiet machine would be needed to settle it.
     M tests/test_train.py
    ?? .sdlc/work/416-train-tests-build-each-setup-once/
     tests/test_train.py | 639 +++++++++++++++++++++++-----------------------------
     1 file changed, 286 insertions(+), 353 deletions(-)

### Call 3

Command:
    SDLC_CPUS=${SDLC_CPUS:-2}; git grep -n -E "test_a_reading_asks_git_each_question_once|test_a_train_of_three_lands_as_three_closes|test_a_stopped_trains_rows_name_it|test_an_ejection_is_recorded_and_amended_in|test_a_fix_the_gate_needs_is_made_before_the_gate" -- . ':!.sdlc/work' | head; uv run --group dev pytest -q -n "$SDLC_CPUS" tests/test_train.py -k "green_train_of_three or stacks_each_change or red_tip_ejects or rerun_resumes or stored_fix_once or gate_ejected_resolution or review_ejection_drops or step_memos or staged_path_the_replayed or sed_backup or staged_modify_delete or landed_again_by_hand or kept_change_lands_through or still_unreadable_after_its_mend or no_build_runs_unless or cant_be_recorded" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................                                                   [100%]
    22 passed in 137.29s (0:02:17)

