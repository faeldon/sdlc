# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 89d0fd1e-d6c2-4ab0-9b2b-e1db1e1c30fc
Task: review

### Call 1

Command:
    cd .sdlc/work/493-escapes-by-approval && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150
Exit: 0
Output:
    ## Approach

    In `scripts/retro.py`:

    1. Add `_approval(rec)`, in the shape of `_way()` and `_hand()`. It returns the introducing
       change's `landed["by"]` when that is `person`, `auto` or `autopilot`; `shipped` for a readable
       `Close` with no `Sdlc-Landed`; and `unrecorded` otherwise. Add an `APPROVALS` tuple.
    2. In the escape rate, build `approval_of` beside `way_of` and `hand_of`, pass an `approval=` filter
       to `window_rate()`, and add `now["by_approval"]` over each class's window changes.
    3. In the rework block, add `by_approval` and `by_version`: each declared link counted under its
       reworked change's class or plugin version, over that class's or version's closed changes. The
       version rows reuse `_version_rates()`'s horizon and `shown`/`not_yet` rule, through a shared
       helper rather than a copy.
    4. Render both in the report's escapes and rework tables. Name the keys in `skills/retro/SKILL.md`
       Step 0's `bugs` and `process` bullets and in `docs/REFERENCE.md` *Retrospectives*.

    Tests, beside the existing ones: a scratch history with person, auto and autopilot landings and
    one hand ship across two plugin versions, a bug attributed to each, and a declared rework link.
    They pin each class's escapes and changes, the rework splits, a young version shown `not_yet`, and
    that `autopilot` is counted in neither `auto` nor `person`.

### Call 2

Command:
    cd .sdlc/work/493-escapes-by-approval && cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    (eval):cd:1: no such file or directory: .sdlc/work/493-escapes-by-approval
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/493-escapes-by-approval && head -20 .sdlc/work/493-escapes-by-approval/build/round-1.gate.md; git status --short | head; git diff --stat HEAD | tail; git log --oneline -3
Exit: 75
Output:
    493-escapes-by-approval: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/493-escapes-by-approval && head -20 .sdlc/work/493-escapes-by-approval/build/round-1.gate.md; git status --short | head; git diff --stat HEAD | tail; git log --oneline -3
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
     M docs/REFERENCE.md
     M scripts/retro.py
     M skills/retro/SKILL.md
     M tests/test_bugs.py
     M tests/test_retro.py
    ?? .sdlc/work/493-escapes-by-approval/
     docs/REFERENCE.md     |  12 ++-
     scripts/retro.py      | 212 +++++++++++++++++++++++++++++++++++++++-----------
     skills/retro/SKILL.md |   9 ++-
     tests/test_bugs.py    |   7 +-
     tests/test_retro.py   |  93 ++++++++++++++++++++++
     5 files changed, 283 insertions(+), 50 deletions(-)
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py retro --json > /tmp/r493.json; echo $?; python3 -I -c "
    import json;d=json.load(open('/tmp/r493.json'))
    r=d['bugs']['rate']['window'];print(json.dumps(r.get('by_approval'),indent=1)[:1500]);p=d['process']['rework'];print(json.dumps({k:p.get(k) for k in ('by_approval','by_version')},indent=1)[:2000])"
Exit: 1
Output:
    usage: sdlc.py [-h]
                   {status,new,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,sync,lookup,config
                   ...
    sdlc.py: error: unrecognized arguments: --json
    2
    Traceback (most recent call last):
      File "<string>", line 2, in <module>
      File "/opt/homebrew/anaconda3/lib/python3.9/json/__init__.py", line 293, in load
        return loads(fp.read(),
      File "/opt/homebrew/anaconda3/lib/python3.9/json/__init__.py", line 346, in loads
        return _default_decoder.decode(s)
      File "/opt/homebrew/anaconda3/lib/python3.9/json/decoder.py", line 337, in decode
        obj, end = self.raw_decode(s, idx=_w(s, 0).end())
      File "/opt/homebrew/anaconda3/lib/python3.9/json/decoder.py", line 355, in raw_decode
        raise JSONDecodeError("Expecting value", s, err.value) from None
    json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py retro > /tmp/r493.json; echo $?; python3 -I -c "
    import json;d=json.load(open('/tmp/r493.json'))
    r=d['bugs']['rate']['window'];print(json.dumps(r.get('by_approval'),indent=1)[:1500]);p=d['process']['rework'];print(json.dumps({k:p.get(k) for k in ('by_approval','by_version')},indent=1)[:2500])"
Exit: 0
Output:
    Command did not complete within its 420s timeout and was moved to the background (ID: bfmir44w9). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-493-escapes-by-approval/89d0fd1e

### Call 7

Command:
    uv run --group dev pytest tests/test_retro.py tests/test_bugs.py -q -n 2 -k "approval or rework or version" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................                                                  [100%]
    23 passed in 11.23s

