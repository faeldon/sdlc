# Decisions

- [x] D1 (builder round 1, default): Add no `TEMPLATE_READS["direction.md"]` entry for `## Proposed intents`, as the spec proposes. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: no entry — a host's own direction template without the heading isn't misread: its titles just read as unmeasured; no `breaking` setup nudge for an optional section
  - OPTION: add the entry — follows AGENTS.md's rule as written; every host that overrides the direction template gets a `breaking` nudge
  - WHY: the spec's Contracts section reasons it the way `retro.md`'s optional pillar sections are treated, and none of them is listed
- [x] D2 (builder round 1, default): Count an open change at `stage: dropped` that names a proposal as `dropped`, beside the closed drops `dropped_changes()` gives. Going ahead unless told otherwise. → settled by the approver: a change stamped `stage: dropped` is a dropped change under spec R5's `dropped` verdict, not work to credit as `done`. `plan.md`'s *As built* records this, and `test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop` covers it (round 2, `test` and `code`).
  - OPTION: dropped — a drop not yet recorded by close reads as what it is
  - OPTION: done — the spec's wording counts any open change; that would credit work that was abandoned
  - WHY: an abandoned change shouldn't score a proposal as done
