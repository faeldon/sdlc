# Build — answers that change the run

Read when the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade
to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or `drop R<n>`; when
they answer once the reading holds a `decision`; or when `verdicts` names `move`, `amend`,
`rewrite`, `upgrade` or `spec`. Each adds to the step of `SKILL.md`'s loop it names.

## Answers to `decide`

**A typed answer that needs clarifying.** When the person types an answer that leans on what
the builder can't see (as *A clarified text* in `words.md` says), offer
a clarified text in a second `AskUserQuestion` dialog of the same shape: **record the
clarified text**, its `preview` the ticked line with ` → decided: <the clarified text>` and
`  - CLARIFIED FROM: <their words>` last in the line's indented run, after any `OPTION`,
`WHY`, `REASON` or `RISK` line; **record my own words**, its `preview` the ticked line alone.
A typed correction is shown again first, and a dismissed or empty answer records nothing. On
the clarified option, `Edit` the line that way. Never clarify an answer the script matches by
its words (`done`, `not needed`, `upgrade to Tier 2`, `move R<n> to Verification`, `drop R<n>`,
an option chosen); for `add a requirement:` keep those exact leading words, and clarify only the
requirement after them, and likewise for `change R<n> to:`.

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
`verdicts` names `upgrade`, and the builder resumed after the spec is told every decided line.
Only the person's answer upgrades a change, never an agent's question or your reading of it.

**An answer that moves a requirement.** When the person chooses, or types, that a Tier 2
requirement the factory can't check goes to Verification (a builder offers it as `move R<n>
to Verification`), write their answer starting with exactly those words, `→ decided: move
R<n> to Verification: <their words, if any>`, and run no `decided` yet: the next `verdicts`
names `move`. Only the person's answer moves a requirement, never an agent's question or your
reading of it, and you never edit `spec.md` yourself.

**An answer that adds a requirement.** When the person chooses, or types, that a Tier 2 spec
gains a requirement (a builder offers it as `add a requirement: <the requirement>`, for a
direction no numbered requirement covers), write their answer starting with exactly those
words, `→ decided: add a requirement: <the requirement, in their words or the option's>`, and
run no `decided` yet: the next `verdicts` names `amend`. Only the person's answer adds a
requirement, never an agent's question or your reading of it.

**An answer that changes or drops a requirement.** When the person chooses, or types, that a
Tier 2 requirement takes new words or no longer binds (a builder offers it as `change R<n> to:
<the requirement>` or `drop R<n>`, for a direction that contradicts it), write their answer
starting with exactly those words, `→ decided: change R<n> to: <the requirement, in their words
or the option's>` or `→ decided: drop R<n>: <their reason, if any>`, and run no `decided` yet: the
next `verdicts` names `rewrite`. Offer a clarified text as above only for the requirement's words:
clarify only the words after `change R<n> to:`, and never a `drop R<n>`. Only the person's answer
changes or drops a requirement, never an agent's question or your reading of it, and you never
edit `spec.md` yourself.

## The steps they lead to

- **`move`**: the person's answer to `moving`'s `decision` moves its `requirement` to the
  spec's Verification. The script makes one fixed edit to `spec.md`: the requirement's text
  becomes `Moved to Verification by D<k>`, its number kept, and its words go to the end of
  `## Verification`. It commits nothing, and a rerun finds nothing left to move. Then the
  builder carries on with the answer. A refusal from either is a stop for the change, reported.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
  ```

- **`amend`**: the person's answer to `amending`'s `decision` adds a requirement to the spec.
  The script makes one fixed edit to `spec.md`: one line after the last item of
  `## Requirements`, `R<k>. <the words> (added by D<n>)`, `<k>` the next number (`<k>.` on a spec
  whose requirements are numbered `1.`, `2.`, with no `R<n>` item). It commits
  nothing, and a rerun finds the requirement there and adds nothing. Then the builder carries on
  with the answer, and the next review checks the new requirement with the rest. A refusal from
  either is a stop for the change, reported.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
  ```

- **`rewrite`**: the person's answer to `rewriting`'s `decision` changes or drops its
  `requirement` (`kind` `change` or `drop`). The script makes one fixed edit to `spec.md`: the
  requirement becomes one line, its number kept, either the person's words marked `(changed by
  D<n>)` or its old words struck through marked `(dropped by D<n>)`. It commits nothing, and a
  rerun finds the mark and edits nothing. Then the builder carries on with the answer, and the
  next review reads the spec as it now stands. A refusal from either is a stop for the change,
  reported.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
  ```

- **`upgrade`**: the person's answer to `upgrading` makes this Tier 1 change a Tier 2. The script
  writes `build/round-<P>.upgraded.md`, `P` the upgraded run's first round, then runs `sdlc`'s
  own `sdlc.py upgrade`, which sets `tier: 2` and `stage: plan` and scaffolds `spec.md` and
  `plan.md` where they are missing, keeping a `plan.md` the builder wrote. It commits nothing,
  and a rerun finishes one cut short. A refusal is a stop for the change, reported. It happens
  once: there is no second upgrade, and no downgrade.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py upgrade <NNN>
  ```

- **`spec`**: an upgraded change owes its spec before round `round` builds. Go back to Step 1:
  `start` reports `upgraded`, and the spec-writer drafts it, told the upgrade, the person's
  answer and that the build so far is in the worktree; then ask Step 2's question, `start`'s
  `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the
  moves still owed when `written` is true. Nothing builds on the spec before that yes. Then come
  back to the loop: `verdicts` names `build` at round `round`.
