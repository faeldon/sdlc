# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0fb4bb38-f872-404a-bcd7-e99e16a895e1
Task: review

### Call 1

Command:
    cd .sdlc/work/517-retire-factory-spec && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null
Exit: 0
Output:
    - **A skill nobody runs.** `/sdlc-factory:spec` (`plugins/factory/skills/spec/`) hasn't run here
      for three retrospective windows, and none of the five host repos read shows a run of it. Every
      Tier 2 change got its spec through `/sdlc-factory:build`'s spec-writer, behind the build's own
      question, and a spec written without a build is `/sdlc:spec`'s. The skill is still a WAIT skill
      to keep in step, a set of `allowed-tools` rules, a row in `docs/FEATURES.md` and
      `docs/PROCESS.md`, and a name the build skill, the factory README, the board and the metrics
      still mention.
    - **A spec the build can only add to.** Once a spec is approved, no agent edits it: the script's
      fixed edits add a requirement (`add a requirement:`, `amend`, `amend_spec()`), move one to
      Verification (`move`, `move_spec()`), or write a Tier 1's spec (`upgrade`). A person's answer that
      rewords or drops a numbered requirement, `follow R<k> over R<n>` included, lives in
      `decisions.md` alone, so the spec and the ledger can disagree, and the reviewers and the approver
      read a requirement the person has already changed. A host once had to rewrite a spec by hand for
      it.

    ## Outcome

    ...
    </persisted-output>

### Call 2

Command:
    sed -n 30,200p intent.md | head -60; echo =====SPEC; cat spec.md; echo ====CHECKS; cat checks.md; echo ===GATE; head -30 build/round-1.gate.md
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 234.1
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/517-retire-factory-spec && ls plugins/factory/skills; git status --short | head -30; uv run --quiet --script plugins/factory/scripts/factory.py start --help | head -8; grep -n "sdlc-factory:spec" AGENTS.md; grep -n "move.*amend.*rewrite\|moves, changes or drops" AGENTS.md; grep -n "direction that contradicts\|rewrite. makes one fixed\|restart or a new spec" plugins/factory/README.md
Exit: 0
Output:
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_factory_seed.py
     M tests/test_factory_sweep.py
     M tests/test_feature_map.py
     M tests/test_skills.py
     M tests/test_surface.py
    usage: factory.py start [-h] --for {build} [--model {fable}] id

    positional arguments:
      id

    options:
      -h, --help       show this help message and exit
      --for {build}
    369:No agent edits an approved spec: `move`, `amend` and `rewrite` are its only edits, each fixed, on
    393:`opened_by: autopilot` on an intent. It never upgrades a change, moves, changes or drops a
    892:direction the build followed, as your word and not a finding. A direction that contradicts a
    950:**A direction that contradicts a requirement changes it.** A direction that contradicts a
    955:and `factory.py rewrite` makes one fixed edit to `spec.md`: the requirement's lines become one,

### Call 4

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -oF "and the factory's \`build\`, \`eval\`, \`review\`, \`land\` and \`decide\`)"; tr -s '[:space:]' ' ' < AGENTS.md | grep -oF 'run through `sdlc.py` by its build skill before the spec-writer drafts'; tr -s '[:space:]' ' ' < AGENTS.md | grep -oF 'build and spec skills'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -oF '`factory.py rewrite` makes one fixed edit to `spec.md`'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -oF 'then a restart or a new spec by hand'; grep -rn "factory:spec\b" --include=*.md --include=*.py --include=*.json . 2>/dev/null | grep -v "^./.sdlc/work\|spec-writer" | head
Exit: 0
Output:
    and the factory's `build`, `eval`, `review`, `land` and `decide`)
    run through `sdlc.py` by its build skill before the spec-writer drafts
    `factory.py rewrite` makes one fixed edit to `spec.md`
    (eval):1: no matches found: --include=*.md

### Call 5

Command:
    SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n "$SDLC_CPUS" tests/test_factory_loop.py -k "rewrite or amend_after or untestable or changed_requirement or move_takes or decided_waits" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................                                         [100%]
    32 passed in 8.51s

### Call 6

Command:
    grep -rnE 'sdlc-factory:spec([^-a-z]|$)' AGENTS.md README.md docs plugins scripts skills agents .claude-plugin 2>/dev/null | head
Exit: 0
Output:
    scripts/metrics.py:322:# `sdlc-factory:spec` here, in `SKILL_STAGE`, `GATES` and `SPEC_SKILLS` is a retired skill (517):
    scripts/metrics.py:326:    "design": ("sdlc:spec", "sdlc-factory:spec"),
    scripts/metrics.py:337:    "sdlc-factory:spec": "design",
    scripts/metrics.py:361:    "sdlc-factory:spec": "last",
    scripts/metrics.py:1596:SPEC_SKILLS = ("sdlc:spec", "sdlc-factory:spec")

### Call 7

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_metrics.py tests/test_autopilot.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_skills.py -k "rewrite or spec or board or retired or direction or feature or tell_and_amend" 2>&1 | tail -6
Exit: 0
Output:
    ........................................................................ [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    ......................................................................   [100%]
    650 passed, 68 skipped in 127.26s (0:02:07)

## Run 2

Session: fbba348c-63f1-4042-bcf2-915b993eea16
Task: mend
Replaced: c21f1e52be01593b

### Call 1

Command:
    ls .sdlc/work/517-retire-factory-spec .sdlc/work/517-retire-factory-spec/build; cat .sdlc/work/517-retire-factory-spec/intent.md; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) | tail -30
Exit: 0
Output:
     plugins/factory/skills/build/SKILL.md   |  20 +-
     plugins/factory/skills/build/answers.md |  34 +++-
     plugins/factory/skills/spec/SKILL.md    | 157 ----------------
     scripts/board.py                        |   4 +-
     scripts/metrics.py                      |   2 +
     scripts/run_records.py                  |   2 +-
     tests/prompts/direct.txt                |   2 +-
     tests/test_autopilot.py                 |  31 ++++
     tests/test_board.py                     |   8 +-
     tests/test_factory_agent.py             |   8 +-
     tests/test_factory_decisions.py         |   3 -
     tests/test_factory_depth.py             |  21 +--
     tests/test_factory_docs.py              |  43 ++++-
     tests/test_factory_loop.py              | 311 ++++++++++++++++++++++++++++++--
     tests/test_factory_seed.py              |  29 ++-
     tests/test_factory_sweep.py             |   7 +-
     tests/test_feature_map.py               |  12 +-
     tests/test_skills.py                    |  44 +----
     tests/test_surface.py                   |  14 +-
     30 files changed, 772 insertions(+), 382 deletions(-)

### Call 2

Command:
    cat .sdlc/work/517-retire-factory-spec/checks.md; sed -n 1,200p .sdlc/work/517-retire-factory-spec/build/round-1.gate.md | head -30; grep -n "^R[0-9]*\." .sdlc/work/517-retire-factory-spec/spec.md | head -30
Exit: 0
Output:
          ❯ skills: sdlc:uninstall
    20:R1. `plugins/factory/skills/spec/` is removed. Every test that was about that skill alone is removed or narrowed to the build skill: the factory's entry in `tests/test_skills.py`'s set of skills that write, its `READS_CONFIG` row, its ro
    21:R2. `factory.py start` loses the `spec` purpose, which only the retired skill used: `STARTS` holds `build` alone, `spec_question()` and the `purpose == "spec"` branches of `_start_out()` and `cmd_start()` are removed, and the notes block
    22:R3. No doc, skill, agent or manifest description still names the retired skill as something to run. `tests/test_feature_map.py`'s `RETIRED_NAMES` gains `sdlc-factory:spec(?![\w-])`, so `sdlc-factory:spec-writer` stays legal, and `test_no
    23:R4. `AGENTS.md` stops naming the factory's spec skill: its list of skills that write no longer holds the factory's `spec`, and *Writes before a WAIT* says `fresh` runs "by its build skill". The check is the `checks.md` section `## AGENTS
    24:R5. What history holds keeps reading. `scripts/metrics.py` keeps `sdlc-factory:spec` in `BY_HAND_OPENERS`, `SKILL_STAGE`, `GATES` and `SPEC_SKILLS`, with a comment saying the name is read from past transcripts and kept for good. The `tes
    25:R6. The board's next step for a factory spec draft names `/sdlc-factory:build <id>`, never the retired skill, both while the draft runs and while it waits on the person. The four expected strings in `tests/test_board.py` (the spec-runnin
    29:R7. Two new answer forms, read only on a ticked blocking line decided by the person and never superseded: `change R<n> to: <words>`, with words required, and `drop R<n>`, where anything after the id is the person's reason and stays in th
    30:R8. When nothing is pending, `verdicts` names a new step, `rewrite`, after `move` and `amend` and before `upgrade`. It comes with `rewriting`: `{"decision", "requirement", "kind", "words"}` for the first answer the spec doesn't yet show.
    31:R9. `factory.py rewrite <NNN>` on a `change` makes one fixed edit to `spec.md`. The requirement's block (its item, plus the lines straight after it up to a blank line, a heading, or a line that starts another requirement id) becomes one
    32:R10. On a `drop`, `factory.py rewrite <NNN>` turns the same block into `<prefix> ~~<the block's text, joined by single spaces>~~ (dropped by D<n>)`. The prefix stays outside the strikethrough, so the number is still read by `REQ_ITEM_RE`
    33:R11. A rerun writes nothing. An answer counts as made once its requirement's last mark names that decision or a later one, and a `drop` of a requirement already dropped counts as made. When D2 and then D4 both change R3, R3 ends with D4'
    34:R12. `rewrite` refuses and writes nothing in these cases: `verdicts` doesn't name `rewrite`, the change is Tier 1, or the only answer is autopilot's (the refusal names its id and says changing a requirement is the person's). An answer wh
    35:R13. The edit doesn't break any kind of item already in a spec:
    40:R14. `agent --task decided` refuses while `verdicts` names `rewrite`, as it already does for `move`, so the builder resumes only on the edited spec. The builder session resumed after `rewrite` leaves no `runs/edited.md`. Checks: `test_de
    41:R15. Autopilot never takes it. `autopilot_answer()` leaves to the person any blocking line whose first option starts `change R<n> to:` or `drop R<n>`, with a new `AUTOPILOT_REWRITES` reason ("changing or dropping a requirement is the per
    42:R16. When a direction contradicts a numbered requirement, the builder's offer changes in both places it is written: `agents/builder.md`, *The person's direction*, and the `direction` part of `prompts/common.md`. The first option becomes
    43:R17. The build skill carries the answer and the step:
    50:R18. `rewrite` is on both maps: an entry in `docs/FEATURES.md` and a call in `docs/PROCESS.md`'s `/sdlc-factory:build` node. `test_tell_and_amend_are_on_both_maps` checks `rewrite` with `tell` and `amend`.
    51:R19. The factory README's *A direction that adds scope becomes a requirement* stops saying a changed requirement "stays a blocking decision, then a restart or a new spec by hand", and says what `rewrite` does instead. `AGENTS.md` names t

### Call 3

Command:
    grep -n "def cmd_\|\"verdicts\"\|'verdicts'\|rewrite" plugins/factory/scripts/factory.py | grep -i "rewrite\|verdicts" | head -30
Exit: 0
Output:
    3355:def rewrite_marks(text: str) -> dict:
    3357:    an `(added by D<m>)` mark or None; `kind` and `decision`, the last rewrite's (`change` or
    3417:                      "dropped": rewrite_marks(body)["kind"] == "drop"})  # fmt: skip
    3446:def rewrite_spec(
    3470:    marks = rewrite_marks(block)
    3981:    nothing. Like `cmd_answer()`, it rewrites the ledger with no lock, safe only while no other
    4542:    It reads and rewrites `decisions.md` with no lock. That is safe only because the loop never
    4822:def cmd_verdicts(
    4850:    - `rewrite`: the person answered `rewriting`, a blocking decision, `change R<n> to: <words>`
    4851:      or `drop R<n>`, on a Tier 2 change whose spec doesn't show it yet: run `rewrite`, then
    4923:    "verdicts",
    6100:    D6): each `<change>/<path>:<line>`, never the text, and the command that rewrites them."""
    6105:        f"{said}\nrewrite them (factory.py defuse <id> rewrites the shapes), then land again\n"
    6135:    "rewrite the refused shapes in a change's records",
    7265:def cmd_rewrite(root: Path, ident: str) -> int:
    7267:    so (517 R9 to R12): refused unless `verdicts` names `rewrite`, and for a line autopilot
    7268:    decided or a Tier 1 change. One fixed edit of `spec.md` (`rewrite_spec()`), no model in it,
    7269:    the requirement's number kept; a rerun finds its mark, and `verdicts` names `rewrite` no more.
    7276:        return emit({**out, "refusals": ["rewrite takes a Tier 2 change: a Tier 1 has no "
    7278:    robot = [d["id"] for d in rewrite_answers(read_ledger(folder), "autopilot")]

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py start --help
Exit: 0
Output:
    usage: factory.py start [-h] --for {build} [--model {fable}] id

    positional arguments:
      id

    options:
      -h, --help       show this help message and exit
      --for {build}
      --model {fable}  show the run with its builder on Fable (454)

### Call 5

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_metrics.py tests/test_autopilot.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_skills.py -k "rewrite or spec or board or retired or direction or feature or tell_and_amend"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ....sss.........ss..................................s.sssssssss..s...... [ 20%]
    .................s......................................ss.........ss... [ 30%]
    ..s.........ss..............ss......sssssssss..s................sssss.ss [ 40%]
    ..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s......... [ 50%]
    ........................................................................ [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    ......................................................................   [100%]
    650 passed, 68 skipped in 104.98s (0:01:44)

### Call 6

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_loop.py tests/test_factory_sweep.py tests/test_factory_park.py -k "rewrite or decided_waits or builder_s_next"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........................                                              [100%]
    27 passed in 6.16s

### Call 7

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "and the factory's \`build\`, \`eval\`, \`review\`, \`land\` and \`decide\`)"; echo a=$?; tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'run through `sdlc.py` by its build skill before the spec-writer drafts'; echo b=$?; tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'build and spec skills'; echo c=$?; grep -qE 'sdlc-factory:spec([^-a-z]|$)' AGENTS.md; echo d=$?; for s in '**A direction that contradicts a requirement changes it.**' '`factory.py rewrite` makes one fixed edit to `spec.md`' 'then a restart or a new spec by hand'; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "$s"; echo r=$?; done; for s in '`move`, `amend` and `rewrite` are its only edits' 'It never upgrades a change, moves, changes or drops a requirement'; do tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "$s"; echo g=$?; done
Exit: 0
Output:
    a=0
    b=0
    c=1
    d=1
    r=0
    r=0
    r=1
    g=0
    g=0

