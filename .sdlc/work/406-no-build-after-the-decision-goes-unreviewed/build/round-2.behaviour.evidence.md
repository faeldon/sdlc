# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: de6d2b9a-d95f-4fd7-a0cd-b4f506d2da47
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed; grep -n "decided_after_decision" -A25 plugins/factory/scripts/factory.py | head -80; grep -n "after the decision\|decide NNN\|handed back\|stays in" plugins/factory/README.md plugins/factory/skills/build/SKILL.md
Exit: 75
Output:
    406-no-build-after-the-decision-goes-unreviewed: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed; grep -n "def decided_after_decision" -A30 plugins/factory/scripts/factory.py; grep -n "after the decision\|decide NNN\|decide <NNN>\|stays in" plugins/factory/README.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    8512-def _task(
    8513-    root: Path,
    8514-    folder: Path,
    8515-    state: dict,
    8516-    task: str,
    8517-    role: str,
    8518-    decided: str | None,
    8519-    revise: str | None = None,
    8520-    recheck: bool = False,
    8521-) -> tuple[str, Path | None, bool] | str:
    8522-    """The prompt a task sends, the file its reply goes to (for the spec draft `runs/spec-draft.md`,
    plugins/factory/README.md:131:- **`/sdlc-factory:decide NNN`**, on one change at `stage: test`: its open decisions and assumed
    plugins/factory/README.md:677:  can't, it escalates to you, and the change with it. `/sdlc-factory:decide NNN` asks you each
    plugins/factory/README.md:683:  supervisor writes no answer then, and `/sdlc-factory:decide NNN` records and asks it after
    plugins/factory/README.md:685:  answer already written stays in the ledger unbuilt, since `agent --task decided` refuses once
    plugins/factory/skills/build/SKILL.md:74:`/sdlc-factory:decide NNN` walks the person through what is left, one at a time.
    plugins/factory/skills/build/SKILL.md:406:Tier 1) removes the seed folder and nothing else; the seed stays in the register:
    plugins/factory/skills/build/SKILL.md:721:     **An answer after the decision.** Once the reading holds a `decision` (at `precheck`,
    plugins/factory/skills/build/SKILL.md:725:     written stays in `decisions.md` unbuilt. Tell the person that `/sdlc-factory:decide <NNN>`
    plugins/factory/skills/build/SKILL.md:940:still open, that `/sdlc-factory:decide <NNN>` asks them one at a time (on a READY, the defaults the

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed; sed -n 676,692p plugins/factory/README.md; sed -n 719,732p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    A question you already answered is never asked again: a raise from the same role, of the same
    kind, with the answered line's words or its options and why, is filed as nothing (`decisions`
    lists it in `reraised`), and the builder that raised it is told the answer by the `direct` step.

    **Your direction for a running build.** Words you give the supervisor for a change at `stage:
         Never answer a decision yourself, and never tick one the person didn't answer.

         **An answer after the decision.** Once the reading holds a `decision` (at `precheck`,
         `handback` or `done`), write no answer into `decisions.md` and run no `decided` for a line the
         person answers then: a build made after the approver's decision would be handed back with no
         gate or reviewer on it, so `decided` refuses once `decision.md` is in, and an answer already
         written stays in `decisions.md` unbuilt. Tell the person that `/sdlc-factory:decide <NNN>`
         records and asks that line after handback, and that an ESCALATE goes back to build instead,
         with `/sdlc-factory:build <NNN>`.

         **An answer that upgrades the change.** When the person chooses, or types, that a Tier 1
         change should become Tier 2 (an agent offers it as `upgrade to Tier 2`), write their answer
         starting with exactly those words, `→ decided: upgrade to Tier 2: <their words, if any>`, and
         run no `decided` for it, nor for any other line answered in the same dialog: the next

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -oF "A builder report written after the approver's decision is a \`stop\` too" ; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -oF 'its way out is `/sdlc:ship <NNN>`'; grep -c '^   - \*\*`decide`\*\*:' plugins/factory/skills/build/SKILL.md; uv run --group dev pytest -q -k "decided_after_decision or after_the_decision" plugins tests 2>&1 | tail -5
Exit: 0
Output:
    A builder report written after the approver's decision is a `stop` too
    its way out is `/sdlc:ship <NNN>`
    1
    ....                                                                     [100%]
    4 passed, 6386 deselected in 3.40s

