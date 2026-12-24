# Build — answers that change the run

Read when the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade
to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or `drop R<n>`; when
they answer once the reading holds a `decision`; or when `verdicts` names `move`, `amend`,
`rewrite`, `upgrade` or `spec`. Each adds to the step of `SKILL.md`'s loop it names.

## Answers to `decide`

**A typed answer that needs clarifying.** When it leans on what the builder can't see (as *A
clarified text* in `words.md` says), offer a clarified text in a second `AskUserQuestion` dialog:
**record the clarified text**, its `preview` the ticked line with ` → decided: <the clarified text>`
and `  - CLARIFIED FROM: <their words>` last in the line's indented run; **record my own words**, its
`preview` the ticked line alone. A typed correction is shown again first, and a dismissed or empty
answer records nothing. On the clarified option, `Edit` the line that way. Never clarify an answer
the script matches by its words (`done`, `not needed`, `upgrade to Tier 2`, `move R<n> to
Verification`, `drop R<n>`, an option chosen).

**An answer after the decision.** Once the reading holds a `decision` (at `precheck`,
`handback` or `done`), write no answer into `decisions.md` and run no `decided`: nothing would gate
or review that build. Tell the person that `/sdlc-factory:decide <NNN>` records the line after
handback, and that an ESCALATE goes back to build with `/sdlc-factory:build <NNN>`.

**The answers below** are chosen, or typed. Write each into its line starting with exactly the words
shown, and run no `decided` for it: the next `verdicts` names its step. Each is the person's alone,
never an agent's question or your reading of it, and you never edit `spec.md` yourself.

- **An answer that upgrades the change** to Tier 2: `→ decided: upgrade to Tier 2: <their words, if
  any>`, with no `decided` for any other line answered in the same dialog either. Only the person's
  answer upgrades a change.
- **An answer that moves a requirement** the factory can't check: `→ decided: move R<n> to
  Verification: <their words, if any>`. Only the person's answer moves a requirement.
- **An answer that adds a requirement:** `→ decided: add a requirement: <the requirement, in their
  words or the option's>`. Only the person's answer adds a requirement. Clarify only the requirement
  after those words.
- **An answer that changes or drops a requirement.** `→ decided: change R<n> to: <the requirement,
  in their words or the option's>` or `→ decided: drop R<n>: <their reason, if any>`: clarify only
  the words after `change R<n> to:`, and never a `drop R<n>`. Only the person's answer changes or
  drops a requirement.

## The steps they lead to

The script makes the one fixed edit each names, and commits nothing. A refusal is a stop for the
change, reported. `<D>` is the `decision` the reading gives.

- **`move`**: `moving`'s requirement goes to the spec's Verification.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
  ```

- **`amend`**: `amending`'s answer becomes the spec's next requirement.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
  ```

- **`rewrite`**: `rewriting`'s requirement takes the person's words, or is struck.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
  ```

- **`upgrade`**: this Tier 1 change becomes a Tier 2, once: there is no downgrade.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py upgrade <NNN>
  ```

- **`spec`**: go back to Step 1: `start` reports `upgraded`, and the spec-writer drafts the spec.
  Ask Step 2's question, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
  when `written` is true. Nothing builds on the spec before that yes. Then come back to the loop.
