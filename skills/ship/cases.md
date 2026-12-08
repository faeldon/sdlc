# Ship — the skills' cases

`preflight`'s `branches` names this file when its `cases` part has a `scope`, or an `unread`: the
diff reaches a skill whose behaviour a suite checks under a model. The suite is this plugin's own
`evals/`, in its own repo, or a host's `[cases]` (`source: host`), whose `scope` command named the
cases, or failed to read (`unread`, with why).

## Step 1

**Then the skills' own cases.** Show the cases in `scope` (or that a host's scope is `unread`, and
why) and that the run is paid and capped at the part's `cap_usd` (an unread scope has none:
say its cap is unknown), and only then run `sdlc.py
run-cases <NNN>`, the same way as `accept`: no rule here, so the person answers the prompt it
raises, and never a command line with `eval` in it, which the harness refuses from a worktree. A
host's run is the base branch's own runner, and `run-cases` reads only its last line, the note; what
follows about reruns and the sandbox is this plugin's suite. There, a case that fails reruns alone,
once, inside that run and under its cap, and fails only when its rerun fails too; a run whose trace
shows the sandbox couldn't start git is `environment`, never rerun or counted against the skill. It
prints each case's verdict (`passed`, `passed on rerun`, `failed`, `environment`) with each run's
score, failing graders and kept trace, the lists `failed`, `environment` and `passed_on_rerun`, and
`note`, the line Step 3 writes. A `skipped` run (no `claude`, an unavailable eval, the cost
ceiling, a host's scope unread or its run with no note) never stops ship: Step 3's note says why. A
failed case doesn't stop here either: Step 3 makes it a finding.

## Step 3

**The note says what the skills' cases did too:** run-cases' `note`, copied as `run-cases`
printed it (`Skill evals: ran, <passed> of <cases>`, then the cases that failed, hit the
environment or passed on rerun, and the run), or `Skill evals: skipped, <why>` when Step 1's run
was skipped or the person declined its prompt. Each case in `failed` is an **Important**
`[correctness]` finding, `open`: its `Evidence:` the case, its failing graders and its kept trace's
path, its `Class:` a skill doing what its text forbids. A case in `environment` or `passed on
rerun` is no finding: the note names it. A host's run that is `inconclusive`, with no case failed,
is one **Important** `[correctness]` finding of its own, `open`: its `Evidence:` the note and the
run's folder. One the person says failed for the model's sake, not the change's, is answered
`wrong` with why, never left out. As with the fresh review, the question names a skip, and
`sdlc.py ship` refuses a scoped diff whose note says neither.
