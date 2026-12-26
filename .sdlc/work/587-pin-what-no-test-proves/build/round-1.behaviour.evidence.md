# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3a62013c-6c99-4589-b7ff-1671158961e9
Task: review

### Call 1

Command:
    cd .sdlc/work/587-pin-what-no-test-proves && ls -R . | head -50 && cat intent.md && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -20
Exit: 0
Output:
    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 0f419bbf47a2915ebc6b1dc7fdfebba6903c2afb
    Changed: 830421b553ec3c3dfefb41d9fdf5334bc1d13d90bf7b837b568708c8a835b6a1
    Remote: round_remote
    Build: 09efefd8abfecb59
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    # Decisions

    - [ ] D1 (builder round 1, default): Remove `_Run.once()`'s `sending` skip and keep its `done` skip? Going ahead with that unless told otherwise.
      - OPTION: remove `sending`, keep `done` — the lagging-listing test fails without `done`; nothing in the suite ever reaches `sending`, because it reads the view each caller already checked; the cost is a touch on a sensitive file
      - OPTION: keep both — no change to `register_github.py`, but a branch stays that no test can make matter
      - OPTION: remove both — not safe: a lagging listing then resends every write that landed before the stop
      - WHY: the intent says a skip that can't be made to fail goes; `done` can, `sending` can't
      - REASON: spec
    - [ ] D2 (builder round 1, finding): while GitHub's listing lags, a rerun resends the stopped write itself (an issue opened or a comment posted whose answer was lost), and this was so before this change too: nothing on record says `done` an

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/587-pin-what-no-test-proves && git diff $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) --stat | tail -15; cat .sdlc/work/587-*/build/round-1.md | head -40
Exit: 0
Output:
    **`notes.md`:** one open item. `_post_once()`, which posts triage's verdict comments, has its own `sending` skip that reads separately from `plan()`'s view. I didn't examine it.

    **Docs:** no list or count changed. No doc restates the skips or the fake `gh`'s settings.

    - DECISION: [default: spec] Remove `_Run.once()`'s `sending` skip and keep its `done` skip? Going ahead with that unless told otherwise.
      - OPTION: remove `sending`, keep `done` — the lagging-listing test fails without `done`; nothing in the suite ever reaches `sending`, because it reads the view each caller already checked; the cost is a touch on a sensitive file
      - OPTION: keep both — no change to `register_github.py`, but a branch stays that no test can make matter
      - OPTION: remove both — not safe: a lagging listing then resends every write that landed before the stop
      - WHY: the intent says a skip that can't be made to fail goes; `done` can, `sending` can't
    - FINDING: while GitHub's listing lags, a rerun resends the stopped write itself (an issue opened or a comment posted whose answer was lost), and this was so before this change too: nothing on record says `done` and the listing can't show i
    - UNTESTABLE: none

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_pull_request.py -k test_prose_with_no_pair_is_sent_as_it_is
    $ uv run --group dev pytest -q tests/test_register_github.py -k "lagging_listing or reruns_once"
    $ uv run --group dev pytest -q tests/test_register_github.py
    $ uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest"

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_pull_request.py -k test_prose_with_no_pair_is_sent_as_it_is 2>&1 | tail -3; uv run --group dev pytest -q tests/test_register_github.py -k "lagging_listing or reruns_once" 2>&1 | tail -3; uv run --group dev pytest -q tests/test_train.py -k test_a_remote_round_gate_taken_before_the_report_runs_land_rest 2>&1 | tail -3
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 454 deselected in 0.62s
    ....                                                                     [100%]
    4 passed, 34 deselected in 15.90s
    .                                                                        [100%]
    1 passed, 384 deselected in 1.96s

