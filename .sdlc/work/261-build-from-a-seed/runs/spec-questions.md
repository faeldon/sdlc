Resolved:

- **Where do the private drafts live?** In `.sdlc/reports/seeds/<id>/`:
  - `_reports()` makes the folder ignore itself, so nothing dirties a checkout.
  - The spec-writer, a session in the main checkout, reads files from there.
  - Autopilot already keeps its intent drafts under `.sdlc/reports/autopilot/<id>/intents/`.

  The git common dir is kept for state: the locks, the train and autopilot.
- **Does 261 wait on 258?** No. 258 (Tier 1, at `stage: build`) edits these parts of build's `SKILL.md`: the overview's "It ends before anything is committed" paragraph, the decisions paragraph, Step 4 and the "what's ready" paragraph. This change edits the frontmatter, Step 0 to Step 3 and the new seed path. These are different paragraphs, so whichever lands second rebases, and `resolve` settles any textual overlap. There is no `depends_on:`.
- **Should `/sdlc-factory:spec` take a seed id?** Not in this change. The intent's Outcome names only build. A spec-only seed form would duplicate `/sdlc:intent` followed by `/sdlc-factory:spec`.
- **Should a batch of seed ids open and build several in one question?** Not in this change. `seed` refuses `;` and points to `/sdlc:intent`'s batch. Several spec drafts can't fit one 40-line preview, and a batch's answers would exceed four.

Left for the person:

- **The policy edit.** Approving this spec adds the seed folder to AGENTS.md's *Writes before a WAIT* as a seventh named exception. The alternative is to treat it like `runs/spec-draft.md`, as an uncommitted run record that needs no entry. That is cheaper, but it leaves a pre-WAIT write the paragraph doesn't name.
- **Tier 2's four answers.** `AskUserQuestion` allows at most four, so the Tier 2 dialog offers `yes / edit the intent / revise a requirement / change the tier`, and a no is a dismissed dialog or a typed no. The intent lists `no` explicitly. Keeping it means dropping one of the other three; `change the tier` could go, since `edit the intent` can change `tier:`.
- **Repos with `commands.worktree_setup`.** The design refuses the seed path there (R2), because running the host command from the factory breaks the `_run_check()` rule. Allowing it would mean the skill runs the command from its own bash after the yes, as `/sdlc:intent` does, with a rule for it in build's `allowed-tools`.
- **The spend on a no.** On a no, the spec-writer's cost is discarded with the seed folder, so no retrospective sees it. Keeping it would need a record outside the change, such as the factory's records ledger in the git common dir.
