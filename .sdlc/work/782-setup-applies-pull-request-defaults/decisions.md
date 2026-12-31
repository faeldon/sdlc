# Decisions

- [x] D1 (builder round 1, default): Keep the auto-merge clause's Step 4–6 detail (the clause added to the question, its preview, the run after the commit, the report) in `drafts.md`'s new *The auto-merge clause* section. `SKILL.md` keeps the rule, `allow-auto-merge` and "who may land directly". Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: side-file section — keeps setup's `SKILL.md` at its 150-line budget (it was at 149), and `drafts.md` is read on every run that drafts; but the spec places this text in `SKILL.md`
  - OPTION: raise the budget to about 160 and put the text in `SKILL.md` — follows R11's placement word for word; a rerun on a repo already set up reads more
  - WHY: `test_setup_s_skill_stays_under_its_budget`, and the defaults only arise on runs that read `drafts.md`
- [x] D2 (builder round 1, default): `allow-auto-merge` exits 1, with `on` as GitHub reports it, when the `PATCH` succeeds but the read-back still says off or unknown. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: exit 1 — setup's report says the setting isn't on and where to turn it on
  - OPTION: exit 0 with `on: false` — a write GitHub accepted counts as done
  - WHY: R8 says `on` is what the re-read says; a setting that didn't take shouldn't read as success
- [x] D3 (builder round 1, finding): plain `pr-check` now always makes two more GETs (the branch's rules, and the branch itself, plus classic protection's checks and reviews when the branch is protected). `land-check` and `train --begin` run it before each landing. R5 asks for the line on every `pr-check`; the extra cost is a few seconds at most. → decided: seen at landing
