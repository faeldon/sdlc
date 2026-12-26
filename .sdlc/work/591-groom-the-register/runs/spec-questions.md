
**Nits:** none were offered with this change, none are named in the intent, and none were taken in. The spec has no `Nits taken in:` line.

**Open questions resolved:**
- **The rule for `Groom due`:** I took the recommendation (R8). Changes are `Close` commits only, and with no groom yet the count starts at the oldest open seed's day. Status's "moved" is the cheap subset: a cited path touched, or a cited path or name gone. `groom` adds the diff reading.
- **Where the last groom is recorded:** an `Sdlc-Groomed:` trailer on the groom's `inbox-commit`, with an empty commit when nothing changes (R3, R12). On issues, `GROOM_RECORD` in the git common dir (R14). See the left question below.
- **How cited code is found:** as recommended, with a rule for what counts as a path (a `/` or a file extension, no space, no URL), in R2. `cited_code()` matches each against the tree and the history from the seed's baseline.
- **Whether build groups are stored:** shown as commands from `groom --group` (taken from `seed_command()`), stored only as `After:` lines (R7, R19).
- **Where `Groom due` sits:** picked after `Retro due`, as recommended (R20). It is printed in the nudge block after `Retro due`, not above *Next up*. This departs from the intent's recommendation; the reason is under *Alternatives rejected*. Say if you want it above *Next up* instead.

**Open questions left for you:**
- **The groom record on GitHub issues.** I chose `GROOM_RECORD` in the git common dir, which only that clone reads: another clone counts from its oldest seed and may nudge early. The alternative is a marker comment on GitHub, which every clone reads but needs a holder issue the register doesn't have today, and a new kind of GitHub write.
- **Retags.** As drafted, the groom proposes a retag but hands it to `/sdlc:bug --retag`, because `--retag` is pinned to `/sdlc:bug` and a bug's severity is yours to pick. Writing retags in the groom's own commit would need a severity asked before the question, and a change to that pin.
- **Bugs and nits are never reworded.** R13 refuses it, since `/sdlc:bug` has no reword and nits are the review's. If a bug whose paths moved should get its `Paths:` line updated, that is a new edit `/sdlc:bug` would need first.
- **The default threshold of 10 changes.** At this repo's pace, that is a few days. A host landing a change a week would be nudged about every two months.
- **`README.md`.** I added one line beside *Retrospectives* (R21). The intent's *Affected* doesn't list it, but it is one of this repo's context docs, so ship would flag it anyway. Drop it if you'd rather keep the README to setup and a first change.

**How the design notes were used:**
- `/sdlc:idea --groom` as a pass, not a skill or status: R17. The nudge computed in status, not the orienting prompt: R8 and R10.
- The still-open rule, placement, pass shape and issues backend: R8, R10/R20, R5/R19 and R14.
- "agents … in parallel under ultracode": taken as Explore agents sent in one message, which run in parallel. "ultracode" isn't a term anywhere in this repo, and I didn't put it in the spec.
- The hand sweep's skeptic pass over two seeds is not taken; the reason is under *Alternatives rejected*.
- The notes and the intent don't disagree on anything material. The notes say "a landed change that already took it", and the intent says one "already names it". I read both as R5's `named_by`.
- The notes name no image or file I couldn't read.
