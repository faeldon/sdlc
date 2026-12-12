VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1885: it says each proposed intent title is carried, never silently gone, "until `/sdlc:intent I1` opens it (writing `proposed: [I1]` on the change's intent) or it is struck". Opening it doesn't end that. The line stays open in the direction doc, `status --json` still lists it under `direction.intents`, and `retro-commit` still refuses a doc that drops it until it has been struck (`cmd_retro_commit()` checks only the doc's status, not any `proposed:` line). Edit the sentence to say that `/sdlc:intent I1` opens it, writing `proposed: [I1]` on the change's intent, but the line stays open until a retrospective strikes it (`Done: <change>` once follow-through scores it done, else `Dropped:` or `Revised →`). `templates/direction.md`'s `## Proposed intents` prompt has the same "until a change opens it" wording and is worth aligning in the same edit.

## Notes

- NIT: docs/REFERENCE.md:49: the `direction` key's comment says "goals and milestones", and the doc now holds proposed intents too {docs S low}
- NIT: docs/FEATURES.md:172: the `direction doc` entry, and `direction` at line 68, list goals, milestones and the next major release but not the proposed intents, which the new `proposed:` entry points at {docs S low}

**Done well**
- The `follow_through` paragraph in `docs/REFERENCE.md` matches `_intent_follow()`: the verdict order, `same_title`, the three-kind `share`, and null versus empty for older retrospectives.
- The "which nothing records" claim is gone, and `docs/RETRO-SCORECARD.md`'s status line now says what is captured.

**What I read**
- **Change records:** `intent.md`, `spec.md`, `plan.md` and `decisions.md`.
- **Diff:** `git status` and `git diff`.
- **Docs:** the relevant sections of `docs/REFERENCE.md`, a passage of `README.md`, and the `AGENTS.md` text in my context. I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for intent and direction mentions rather than reading each in full.
- **Commands:** `git grep` across the Markdown files for direction, follow-through and intent-title wording, plus `sed -n` and `grep -n` on the docs above. I ran no gate or tests.
