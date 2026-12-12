
Resolved:
- **Where the titles live:** in the direction doc, as `- I<n>.` lines under a new `## Proposed intents` section. `retro-commit` already commits that doc, and the report is rendered from history, so it can't hold them.
- **How a title is linked to the change that opens it:** by an id the retrospective gives it (`I<n>`, from `direction.next_ids`) and a `proposed: [I<n>]` line that `/sdlc:intent I<n>` writes. A title on its own only becomes a `same_title` question.
- **A title the next retrospective doesn't find:** it's `carried` while it's still open in the doc and `vanished` once it's gone from the doc with no change naming it. That matches the milestones, and `retro-commit` refuses silently removing an open one, so `vanished` only happens through a hand edit.

Left for you:
- **`TEMPLATE_READS`.** Should `## Proposed intents` be added to `TEMPLATE_READS["direction.md"]`? No (proposed) means a host's overridden template without it just leaves the titles unmeasured. Yes follows AGENTS.md's rule literally, but every host with an override gets a `breaking` setup nudge.
- **The key name.** `proposed:` is my choice for the intent's frontmatter key. Renaming it costs nothing now and is breaking once hosts write it.
- **Credit for a dropped change.** A proposal opened as a change that was later dropped is scored `dropped`. If you'd rather count it `done` because it was opened, R5 changes by one line.
