DECISION: READY

**Why:** All three round-2 reviews that could affect the rework (code, test, security) pass, as do docs and behaviour, and both changes kept from round 1 are made. Each requirement has a test that would fail without it, a regression test for kept behaviour (R7, R9) or a `checks.md` section (R16, R17). The interfaces that change (the `impact:` value, ship's refusal, the release notes, `next_major`, the tracker label) are all ones the spec names.

**Open items**
- None. No CHANGE is unresolved. The three nits (the `landing.py` docstring from code; two test nits from test) are recorded in `findings.md` as below the filing bar.

**Decisions to confirm**
- None. There is no blocking line and no open default. D1 is an agent's finding, shown by the landing.

**What the person should see at the landing**
- SHOWN: R18's rule only decides whether a list is plain-numbered, so a mixed list holding a real `R<n>` item is read as before — this is slightly narrower than the spec's Design wording, and `plan.md` explains it.
- SHOWN: the rounds' gate records are `./check.sh --round`, and the builder didn't rerun the whole suite after fixing its one failure (a long line in `skills/release/SKILL.md`) — the landing's check is the first full run on the final tree.
- SHOWN: after this lands, a host's `direction.md` override without the `## Next major release` heading is reported by `drift` as breaking — such a host has something to fix on update.
- SHOWN: reverting this later needs a step first, because the old script treats a change shipped as `impact: breaking` as a problem and blocks the next release — see How to recover.

**Checks only the person runs**
- PERSON: after landing, run `uv run --quiet --script scripts/sdlc.py release --check` on `main` and confirm the proposed version is minor or patch, breaking changes lead the notes and `next_major` shows the direction doc's text. You run it.
- PERSON: the `ship` skill's cases, with `sdlc.py run-cases`. It is a paid run, so it is your choice.

**For the person at ship**
- Look first at `scripts/sdlc.py`: `next_version()`, `release_notes()` and `late_notes()`, `cmd_ship()`'s refusal and `next_major()`. Then `impact_now()` in `scripts/run_records.py`, and `read_impact()` in the factory's `landing.py`, which guards the landing's self-approval.
- These published interfaces are all named in the approved spec (*Contracts touched* and *Design*):
  - the frontmatter `impact:` value `breaking`
  - ship refusing `major`
  - `Sdlc-Landed` possibly saying `breaking`
  - the notes' two headings
  - `release --check`'s `next_major` key
  - the `impact: breaking` issue label
  - the new `TEMPLATE_READS` entry

**Release impact**
- IMPACT: major — `impact: major` is renamed to `breaking` and ship now refuses the old value, so a person has to change what they write. The version now running takes `major`, and after this lands it is read as `breaking` and bumps only the minor version.

**Undone items**
- UNDONE: pre-existing: [context] docs/REFERENCE.md:1027: it says `sdlc.py ship` deletes a fixed bug's register entry with the fix. Ship edits nothing in the register and only reports "close retires bug …"; `/sdlc:close` deletes the entry in the `Close` commit, as REFERENCE.md:976-982 already says. The edit is to replace "`sdlc.py ship` deletes it with the fix, and `/sdlc:close` writes" with "`/sdlc:close` deletes it in the `Close` commit and writes". → nit: docs/REFERENCE.md: say close, not ship, deletes a fixed bug's register entry {docs S med}

**How to recover**
- RECOVER: templates/direction.md: revert with the rest of the change, in this order:
  1. Release any change already shipped as `impact: breaking`, or keep `breaking` in `IMPACTS` as part of the revert.
  2. `git revert <sha>`, which restores the old prompt and removes its `TEMPLATE_READS` entry together.
  3. `uv run --quiet --script scripts/sdlc.py record`, so `.sdlc/setup.json` matches the restored template.
  4. If a release already carried the new prompt, release the revert. A direction doc or template override a host wrote from the new prompt stays as written and needs no change.
  5. Remove any `impact: breaking` issue label by hand: `gh issue edit <n> --remove-label "impact: breaking"`.
