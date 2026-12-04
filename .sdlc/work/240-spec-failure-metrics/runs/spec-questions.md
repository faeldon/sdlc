
Resolved from the code:

1. **What counts as drift for a hand-written Tier 2 spec?** Nothing on record holds the spec as it
   was when design ended: `/sdlc:spec` commits nothing before ship. So for `model=hand` drift is
   left out, never written as 0. The transcript-based `spec_edits` stays where it is.
2. **When does an escalation's reason cite a requirement?** When the decision escalates, and one
   of its `- ESCALATED:` reason lines or its `## Reconsider the approach` section names, as a whole
   word, an `R<n>` that is in the draft's or the spec's requirements. `UNTESTABLE` lines are
   counted on their own, as `untestable=`. `decisions.md` is never read for this, because its
   `R<k>` ids number revisions and restart words (`REVISION_RE`, `RESTART_WORDS_RE`).
3. **Backfill.** Every record the figures need is in the change's own commit (`_records_at()`). So
   the retrospective works out older changes' figures from history on every run (`source:
   history`), with the same functions close uses, and a test holds the two equal.
4. **Where the spec-writer's model comes from.** `runs/costs.jsonl` rows with `role:
   spec-writer`. `models_at` is never recorded, and the sessions file holds ids only.
5. **Does `spec_edits` stay as it is?** Yes. The constraint requires it, and its docstring will say
   it covers only the edits the transcripts show.

Left for you:

1. **Drift for hand-written specs.** Leaving it out (what the spec does) costs nothing, but the
   retrospective can only compare drift across factory-specced changes. Recording a hash when
   `/sdlc:spec` ends would give hand specs a drift figure. That needs a write in the spec skill's
   flow, so it would be a follow-up change.
2. **Requirement-count bands** (`0`, `1-5`, `6-10`, `11-20`, `21+`). This is a judgement call:
   finer bands split a small window too thin to read.
3. **"By tier."** Only Tier 2 changes carry a spec, so today the split has one row. It's kept so
   the shape matches the intent. Say if you'd rather drop it, or split Tier 2 by whether a change
   was upgraded from Tier 1 mid-run.
4. **Hosts.** The spec keeps the new figures out of `hosts_figures()`. Pooling them across host
   repos would need a vocabulary decision of its own.
5. **Build versus landing.** No record holds `spec.md` between the two, so drift is reported only
   as `after_yes`. Telling them apart would need the factory to snapshot `spec.md` at hand-back,
   which would be a change of its own.
