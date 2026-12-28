---
id: 663
slug: manifests-say-what-ships
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T09:59Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-31
depends_on:
serves: [O1]
origin: self
fixes: [2026-12-28-31]
---

# 663 — The plugins' manifests describe what ships today

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

- **Moves O1:** a person deciding whether to install reads a true account of where a change's files
  live and which agents the factory runs.

## Problem

`.claude-plugin/plugin.json`'s `description` says "numbered intent/spec/plan artifacts under work/",
but a change's folder has been `.sdlc/work/NNN-slug/` since the move to `.sdlc/`. The factory's
manifest, `plugins/factory/.claude-plugin/plugin.json`, says "a spec-writer, a builder, code,
security and test reviewers, and an approver", leaving out the behaviour, docs, ui and ux reviewers,
the arbiter, the marshal and the resolver it now runs. A manifest's description is what the
marketplace shows before anyone installs, so both mislead at the moment a person decides.

## Outcome

- The sdlc manifest's description names `.sdlc/work/` as where a change's artifacts live, and says
  nothing the README's opening contradicts.
- The factory manifest's description names its agents as they ship (by kind where a list would run
  long), and nothing the factory README contradicts.
- `tests/test_feature_map.py`'s `test_no_doc_uses_a_retired_phrasing` refuses "artifacts under
  work/" in any doc or manifest, so the old wording can't come back.
- `./check.sh` passes, `claude plugin validate --strict` included.

## Adds or removes

Rewrites two `description` strings and adds one retired phrasing to an existing test. Nothing
underneath would do instead: the manifest text is what the marketplace shows.

## Affected

- **Area:** the plugins' manifests.
- **Files & components:** `.claude-plugin/plugin.json`, `plugins/factory/.claude-plugin/plugin.json`,
  `tests/test_feature_map.py`.
- **Downstream:** the marketplace listing, after the next release.
- **Contracts:** the manifest name stays `sdlc`, the license `MIT`; nothing public names the agent
  as an author; nothing names a host project.

## Constraints

- Only the `description` fields change; no version bump here (release does that).
- Descriptions stay a sentence or two, in the README's terms.

## Open questions

None.

## Approach

Rewrite the sdlc manifest's description from README.md's opening, keeping its points (a change
pipeline, tier-sized overhead, a person's approval at every stage that writes, policy from
`.sdlc/config.toml`) and naming `.sdlc/work/` for the artifacts. Rewrite the factory manifest's
description from the factory README's account of its agents: a spec-writer, a builder, reviewers
(code, security, test, behaviour, docs, ui, ux), an arbiter and an approver, and the landing's
marshal and resolver, behind the same approvals. Add the phrasing "artifacts under work/" to
`test_no_doc_uses_a_retired_phrasing`'s list, with its fixture line, so the manifests are checked by
it as they already are read.
