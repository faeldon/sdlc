# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d8b95ca6-7fec-4a3e-b311-966be3267ac9
Task: rework

### Call 1

Command:
    cat .sdlc/work/681-early-stages-start-from-the-remote-base/reviews/round-1/verified.md | head -40; grep -n "and \`new --base\` naming another branch" docs/REFERENCE.md
Exit: 0
Output:
    The code does this, so the change is real. The paragraph's list of cases that leave the base unmoved omits it.

    - KEPT: docs: C1: docs/REFERENCE.md:337: the list of cases that leave the base unmoved omits the plugin's own repo, where a pull that would change `RUNNING_CODE` paths is left to the hand command (`closing.py:2505`).

    ## Notes
    I read `docs/REFERENCE.md` and `scripts/closing.py` (`RUNNING_CODE` and the check at line 2505). I ran nothing.
    345:and `new --base` naming another branch. `base` and `resolve` report it as `pull` in their JSON

### Call 2

Command:
    sed -n 337,356p docs/REFERENCE.md; sed -n '/^```sh/,/^```$/p' .sdlc/work/681-early-stages-start-from-the-remote-base/checks.md | sed '1d;$d' > /tmp/681check.sh && sh -e /tmp/681check.sh; echo "check exit $?"; uv run --group dev pytest -q --static 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    `[release] remote`: it fetches the branch, bounded to 30 seconds and never asking for a password,
    and fast-forwards the local one when it is strictly behind, the main checkout has it out and holds
    no uncommitted change to a tracked file. The local base moves only forward, only to what the
    remote already holds, by `merge --ff-only`, never forced, rebased or stashed. Every other case
    leaves it where it is and says why, never a refusal: a base ahead of the remote's or diverged
    from it, a main checkout on another branch or with uncommitted work, a remote that can't be read,
    and `new --base` naming another branch, and, in the plugin's own repo, a pull that would change
    code the running process loads, which it leaves to the printed hand command. `base` and `resolve` report it as `pull` in their JSON
    (`state`: `current`, `pulled`, `ahead` or `left`, with `commits`, `why` and the hand `command`),
    and `new` prints one line for any but `current`. With no remote by that name nothing is fetched
    and nothing is said. A pull is not a landing: it runs no deploy and no host command, and makes no
    push. The commits it brings in are the remote's, so later steps read the pulled base's config
    (`[review] sensitive`, close's deploy and cleanup) as a teammate's landing left it. The factory
    gets the pull through these commands (`fresh`, `open-seed` and a train's bring-up report it), and
    makes no network call of its own.

    **`git.attribution`** is the host's answer to whether a session's commits and pull requests name
    the agent (the harness's `Co-Authored-By:` line and "Generated with" footer; the commits
    check exit 0
    8 passed, 745 deselected in 1.34s

### Call 3

Command:
    sed -n 343,350p docs/REFERENCE.md; sh -e /tmp/681check.sh; echo "check exit $?"; uv run --group dev pytest -q --static 2>&1 | tail -1; git status --short | head -3
Exit: 0
Stages: 0 0
Output:
    leaves it where it is and says why, never a refusal: a base ahead of the remote's or diverged
    from it, a main checkout on another branch or with uncommitted work, a remote that can't be read,
    `new --base` naming another branch, and, in the plugin's own repo, a pull that would change code
    the running process loads, which it leaves to the printed hand command. `base` and `resolve`
    report it as `pull` in their JSON (`state`: `current`, `pulled`, `ahead` or `left`, with `commits`, `why` and the hand `command`),
    and `new` prints one line for any but `current`. With no remote by that name nothing is fetched
    and nothing is said. A pull is not a landing: it runs no deploy and no host command, and makes no
    push. The commits it brings in are the remote's, so later steps read the pulled base's config
    check exit 0
    8 passed, 745 deselected in 1.32s
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md

### Call 4

Command:
    sed -n 343,352p docs/REFERENCE.md; sh -e /tmp/681check.sh; echo "check exit $?"; uv run --group dev pytest -q --static 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    leaves it where it is and says why, never a refusal: a base ahead of the remote's or diverged
    from it, a main checkout on another branch or with uncommitted work, a remote that can't be read,
    `new --base` naming another branch, and, in the plugin's own repo, a pull that would change code
    the running process loads, which it leaves to the printed hand command. `base` and `resolve`
    report it as `pull` in their JSON (`state`: `current`, `pulled`, `ahead` or `left`, with
    `commits`, `why` and the hand `command`), and `new` prints one line for any but `current`. With
    no remote by that name nothing is fetched and nothing is said. A pull is not a landing: it runs no deploy and no host command, and makes no
    push. The commits it brings in are the remote's, so later steps read the pulled base's config
    (`[review] sensitive`, close's deploy and cleanup) as a teammate's landing left it. The factory
    gets the pull through these commands (`fresh`, `open-seed` and a train's bring-up report it), and
    check exit 0
    8 passed, 745 deselected in 1.48s

### Call 5

Command:
    sed -n 337,355p docs/REFERENCE.md | awk 'length > 100 {print "LONG: " $0}'; sh -e /tmp/681check.sh; echo "check exit $?"; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 681 2>&1 | grep -v "^  ❯\|^$" | tail -2
Exit: 0
Stages: 0 0 0
Output:
    LONG: no deploy and no host command, and makes no push. The commits it brings in are the remote's, so later steps read the pulled base's config
    check exit 0
    ✔ Validation passed
    681-early-stages-start-from-the-remote-base: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 6

Command:
    sed -n 337,355p docs/REFERENCE.md | awk 'length > 100 {print "LONG: " $0}'; sh -e /tmp/681check.sh; echo "check exit $?"; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 681 2>&1 | grep -v "^  ❯\|^$" | tail -2; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 681 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    check exit 0
    ✔ Validation passed
    681-early-stages-start-from-the-remote-base: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there
    681-early-stages-start-from-the-remote-base: this code already passed an earlier check (2026-12-30T00:57:43Z), which the round's snapshot takes as its gate; nothing ran

