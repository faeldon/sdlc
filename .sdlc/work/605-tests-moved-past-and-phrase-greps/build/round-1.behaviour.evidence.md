# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4cb1f33f-a54a-40b5-ba18-b794b093a7af
Task: review

### Call 1

Command:
    cd .sdlc/work/605-tests-moved-past-and-phrase-greps && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 495.8s, ended 2026-12-26T06:23:00Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: a716d086d0f04e2087a0323410b49110f5661492
    Changed: 445181304dddbd7ccec713f0a5aca5e212f151a5eb0278870766ec56df089c2f
    Remote: round_remote
    Build: 1a83e0890f69ea4e
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/605-tests-moved-past-and-phrase-greps && git diff $(git merge-base HEAD main) --stat | tail -20; grep -n "PHRASE\|MERGE_BASE" scripts/sdlc.py | head -30
Exit: 0
Output:
     plugins/factory/scripts/factory.py |   3 +-
     scripts/sdlc.py                    | 111 ++++++++++++++++++++++++++++++++++++-
     tests/in_process.py                |  19 ++++---
     tests/test_acceptance.py           |  51 +++++++++++++++++
     tests/test_deploy.py               |   2 +-
     tests/test_factory_depth.py        |   6 +-
     tests/test_factory_seed.py         |  23 ++++----
     tests/test_factory_spike.py        |   4 +-
     tests/test_factory_sweep.py        |  18 ++++--
     tests/test_land.py                 |   5 ++
     tests/test_metrics.py              |  26 +++++----
     tests/test_patch_round.py          |   5 +-
     tests/test_prompts.py              |  12 ++--
     15 files changed, 238 insertions(+), 55 deletions(-)
    2028:MERGE_BASE_RE = re.compile(r"(?<![\w-])merge-base(?![\w-])")
    2029:MERGE_BASE_WARNING = (
    2036:PHRASE_GREP_WARNING = (
    2139:    `warnings`, one for each check naming `merge-base` (`MERGE_BASE_RE`) or grepping a phrase in a
    2200:        shapes = ((MERGE_BASE_WARNING, MERGE_BASE_RE.search(blocks[0])),
    2201:                  (PHRASE_GREP_WARNING, _greps_a_phrase(blocks[0])))  # fmt: skip

### Call 3

Command:
    sed -n 2025,2135p scripts/sdlc.py; sed -n 2190,2215p scripts/sdlc.py; cat .sdlc/work/605-tests-moved-past-and-phrase-greps/build/round-1.md | head -60
Exit: 0
Output:
    **Tests run by name**: all 10 touched test files, 1137 passed. The first full check failed once, in `test_every_git_call_gets_git_env`: my `words[:1] == ["git"]` read as a git command line written but never run. I reworded it, reran that te

    **`plan.md`**: written for this Tier 1 change, since it reaches past a couple of files, and still matches what was built. **`notes.md`**: four unticked lines:
    - no test says whether a patch round's gate may run `round_remote`
    - the PowerShell claim in `test_metrics.py` is only exercised as Bash
    - `EXEMPT["_GIT_MEMO"]` covers `sdlc.py`'s own `_GIT_MEMO` only because the names match
    - the deploy's "its lock couldn't be taken" reason is never asserted

    - DECISION: [default] One warning line per check carrying both shapes, rather than two lines? Going ahead with one line unless told otherwise.
      - OPTION: one line, both reasons joined — the landing shows both without touching `landing.py`; the line is longer
      - OPTION: two lines — simpler to read; the landing drops the second (`setdefault`) unless `landing.py`, a sensitive path, changes
      - WHY: the intent asks for one warning per check, and the landing keeps one per check
    - FINDING: the new warning, like the `merge-base` one, is a risk signal at the landing, so a factory change with a phrase-grep check no longer lands without the person's yes. A wrong match costs that one question.
    - UNTESTABLE: none

    ## Evidence

    ```
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 605
    ```

### Call 4

Command:
    uv run --quiet --group dev python - <<'E'
    import importlib.util as u
    s=u.spec_from_file_location("sdlc","scripts/sdlc.py");m=u.module_from_spec(s);s.loader.exec_module(m)
    for c in ["grep -q 'a b' docs/x.md","tr -s '[:space:]' ' ' < docs/x.md | grep -qF 'a b'","grep -q word docs/x.md","grep -q 'a b' src/x.py","! grep -q 'a b' f.md","cat f.md | grep -F 'a b'"]:
        print(m._greps_a_phrase(c),c)
    E
    uv run --group dev pytest tests/test_acceptance.py tests/test_land.py -q -n 2 2>&1 | tail -3
Exit: 0
Output:
    True grep -q 'a b' docs/x.md
    False tr -s '[:space:]' ' ' < docs/x.md | grep -qF 'a b'
    False grep -q word docs/x.md
    False grep -q 'a b' src/x.py
    True ! grep -q 'a b' f.md
    True cat f.md | grep -F 'a b'
    ........................................................................ [ 89%]
    ............................................                             [100%]
    404 passed in 103.05s (0:01:43)

