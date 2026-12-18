I built all 20 requirements, test first. The full gate is green: 6915 passed, 76 skipped, ruff clean, and both plugins validate. Everything is uncommitted. I didn't touch the register, and no commit was made.

**What I built, slice by slice**
1. **Config (R1).** `[commands] land_deploy`, unset (null) by default, is now a known key. The close skill names it. Because the key is new, I ran `sdlc.py record`, which rewrote `.sdlc/setup.json`.
2. **Close runs the deploy (R2–R5, R7, R8).** It reads the command from the base branch's config as it was before the merge, so a change can't turn on its own deploy. It runs once from the main checkout, after the push (or the nudge) and before the cleanup.
   - Exit 0 is done. A last stdout line `SDLC-OWED: <command>` is owed, whatever the exit. Anything else, a timeout included, is failed, with its last line.
   - Close records each open deploy in `sdlc-deploy.json` in the git common dir. It writes the entry as `pending` in the same locked step as the `Close` commit, and runs the deploy only while the entry is still `pending`, so nothing ever runs twice.
   - A dropped change deploys nothing.
3. **Refused push, refusal, `deployed` (R6, R9, R10).**
   - A refused push leaves the deploy owed, with its command and why.
   - While another change's deploy is open, close refuses the next one. It checks before writing anything, `--check` included, and again under the lock just before the merge.
   - `sdlc.py deployed <NNN>` removes a change's entry. It is in neither read-only list.
4. **Status and board (R11).** Each open deploy shows under Needs you. Both carry a `deploys` list, and on the board each is its own card, never a change.
5. **The landing (R12, R13).** With the key set, every change gets a `deploy` signal, so a batch that deploys never approves itself, and the question and `shown` name the command. The train stops after a close whose deploy is owed or failed, with that change landed. The stop names a refused push and an owed deploy together when both happen, and the exit JSON lists each close's deploy.
6. **Autopilot (R14, R17).** Its preview question names the deploy, and a deploy stop ends the run with no train begun after it. It never answers a before-build line: the answer is refused, nothing is written, and the change is held.
7. **Before-build steps (R15, R16, R18).** The builder marks a step with `- PERSON: [before build] <step>`. `decisions` files it once as a blocking line, `Before the slow gate: <step>`, with the options `done` and `not needed`, so the build stops at `decide`. Once the person answers `done` or `not needed`, the landing stops listing the step.
8. **Docs (R19, R20).** REFERENCE.md, AGENTS.md, the factory README, the builder prompt, the build, land, close and autopilot skills, `landing.py`'s docstring and a feature-map entry. `checks.md` has ten sections and all pass through `accept`.

**Tests added.** All new deploy tests are in `tests/test_deploy.py` (24 cases). The rest went into the existing test files. Each test failed for the expected reason before its code went in. The R17 test I wrote after its code, so I took the check out to watch it fail and then put it back. Two existing tests changed with the code: the board's pinned repaint key now includes `deploys`, and autopilot's "every signal kind reached" test now stands in a deploy.

**`plan.md` and `notes.md`.** `plan.md` has an "As built" section listing the new helper names, including `DEPLOY_OWED_RE`, renamed because core already has an `OWED_RE`. `notes.md` has one open item: in this repo's own close, the handoff after the merge keeps the lock held while the child runs its push, cleanup and now its deploy. That was already true before this change.

- DECISION: [default: spec] Refuse for another change's open deploy only before a change's merge, not on a rerun of a close already past it? Going ahead with that unless told otherwise.
  - OPTION: only before the merge — a rerun finishes a change that is already on the base branch; the next new close is still refused
  - OPTION: on every close, reruns included — follows R9's "in any state" word for word; a close stopped after its merge is stranded half-closed until `deployed`
  - WHY: R9 names the merge as the point it guards, and refusing a merged change's rerun would leave it on the base branch with no `Close` commit
- DECISION: [default: spec] When a rerun of close reaches the deploy step with no `pending` entry, report the plan with `ran: false` and why, and run nothing? Going ahead with that unless told otherwise.
  - OPTION: report it with `ran: false` — says plainly the deploy didn't run this time
  - OPTION: leave the `--check` plan unchanged in the report — less to read, but it looks as if it is about to run
  - WHY: the spec says when it runs, not what a run that skips it reports

- PERSON: in a scratch host with `land_deploy = "./deploy.sh {id}"`, where the script prints `SDLC-OWED: <a command>` and exits 3, land two changes with `/sdlc-factory:land`. Check that the question names the deploy, the train stops after the first close, `status` and the board show the deploy, and the next close is refused until `sdlc.py deployed <NNN>`. Then land the second. The maintainer.
- PERSON: read the close skill's and the landing's questions as worded, to judge that the deploy clause reads plainly. The maintainer.

- UNTESTABLE: none

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 448
$ cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing && uv run --quiet --script scripts/sdlc.py accept 448
$ cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing && uv run --quiet --script scripts/sdlc.py record
$ cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing && git status --short && git log --oneline -1
```
