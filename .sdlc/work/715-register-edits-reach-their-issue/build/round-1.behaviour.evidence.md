# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7f476211-6218-418e-93da-f8033b038bdd
Task: review

### Call 1

Command:
    cd .sdlc/work/715-register-edits-reach-their-issue && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -20
Exit: 0
Stages: 0 0
Output:
    Worktree: c37969d7a7058e92290987fc872f583e34f7e726
    Changed: 2965dc3218d8cfb8930f67062d9c2cf58e06a67d4c591911ea16d896d32e8d7b
    Build: 3ddb94e9438fcacf
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 376.9s, ended 2026-12-30T12:24:28Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, default): Rewrite an issue's title and body only when its body carries this seed's own `<!-- sdlc:seed:<id> -->` marker, besides the Approach's label, `adopt:` and entry checks? Going ahead with it.
      - OPTION: require the marker — another machine can still tell a filed issue once an edit has dropped its `Issue:` line; the body can only stop a write, never cause one
      - OPTION: the Approach's checks alone — fewer rules; on another machine, a later retitle overwrites the filed issue's title and body
      - WHY: the Approach's checks miss that case, and the `[another machine's]` test showed the filer's words being overwritten
      - REASON: spec
    - [ ] D2 (builder round 1, finding): The second fault reached further than the intent says. An entry whose holder closed and that later came back (a nit's theme issue emptied, or a seed's own issue closed by a retag into `[nit]`) was posted
    - [ ] D3 (builder round 1, finding): `_post_once()`, used for design notes and triage verdicts, has the same skip-for-good fault. Notes or a verdict set back to text an earlier run posted are skipped, so the replaced one stays newest on Git

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/715-register-edits-reach-their-issue && git status --short | head; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) | tail -15; cat .sdlc/work/715-*/build/round-1.md | head -60; grep -n "^def test" tests/test_register_github.py | wc -l
Exit: 0
Output:
    - **`_forget_holder()` not called** → `test_an_edit_back...[nit-theme, kind]` failed at step 2: `entries` read `None` for the entry.

    ## Notes

    Two unticked lines in `notes.md`: the same fault in `_post_once()` (design notes and verdicts), and the closed-holder data loss that `_forget_holder()` fixes. No `plan.md` was written.

    - DECISION: [default: spec] Rewrite an issue's title and body only when its body carries this seed's own `<!-- sdlc:seed:<id> -->` marker, besides the Approach's label, `adopt:` and entry checks? Going ahead with it.
      - OPTION: require the marker — another machine can still tell a filed issue once an edit has dropped its `Issue:` line; the body can only stop a write, never cause one
      - OPTION: the Approach's checks alone — fewer rules; on another machine, a later retitle overwrites the filed issue's title and body
      - WHY: the Approach's checks miss that case, and the `[another machine's]` test showed the filer's words being overwritten
    - FINDING: The second fault reached further than the intent says. An entry whose holder closed and that later came back (a nit's theme issue emptied, or a seed's own issue closed by a retag into `[nit]`) was posted on the closed issue and d
    - FINDING: `_post_once()`, used for design notes and triage verdicts, has the same skip-for-good fault. Notes or a verdict set back to text an earlier run posted are skipped, so the replaced one stays newest on GitHub. It's outside this cha

    No `SKIP REVIEW` lines: this diff changes behaviour, and it touches `scripts/register_github.py`, which this repo lists as sensitive.

    ## Evidence

    - `uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4`: before the code, 10 of the new tests failed, each on the faults described; after it, 95 passed.
    - `uv run --group dev pytest -q tests/test_register_move.py -n 4`: 35 passed after the test update.
          65

### Call 3

Command:
    uv run --group dev pytest -q tests/test_register_github.py tests/test_register_move.py -n ${SDLC_CPUS:-2} 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ........................................................................ [ 55%]
    ..........................................................               [100%]
    130 passed in 40.71s

