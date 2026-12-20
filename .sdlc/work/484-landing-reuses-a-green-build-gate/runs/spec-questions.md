
What changed in this revision: tracking was added as R11 (a `gate=` field on `Sdlc-Landed`, written at close) and R12 (the retrospective's `gated` figures), and the docs requirement became R13. The earlier open question about saying it in the commit message is now settled by R11.

Resolved from the code:

- **Q1, how a host says what `round_check` leaves out:** a new `[commands] land_rest`, read from the base branch alone, run with the same `SDLC_CHANGED` the round had (checked by digest). Without it, a round-scope gate is never reused and the landing runs `check`. This repo sets `./check.sh --rest`.
- **Q2, a train of one only, or a tip of several:** the tree comparison settles it. Only a change alone on the base can match: a train of one, a tip whose mates were ejected, or a bisected prefix of 1.
- **Q3, which build gate counts:** any vouched round or patch gate attempt whose recorded tree matches the landed tree. The newest such attempt decides, it must be a PASS with `Tree: unchanged`, and its command must be the base's current `check` or `round_check`.
- **Q4, the question's wording:** it names the reuse whenever the batch is gated, as a constant.
- **Where `gate=` is written:** at `land --close`, by a message-only amend, as `_relanded_by_person()` already does. `land` writes `Sdlc-Landed` before any gate runs, so the value can't be known earlier.
- **Nits:** none were offered on the paths this change names, so none are taken in.

Left for you:

- **The promise's wording changes.** REFERENCE.md and this repo's config say the landing "still runs `check`". The spec changes that to "nothing lands unless `check`, or `round_check` plus `land_rest`, passed on its tree as it lands, but for the register and its own folder."
- **A fifth `gate=` value, `none`,** for a landing whose base names no `[commands] check`. The intent lists four values; without `none`, an ungated landing would read as `unknown`, the same as a commit from before this change.
- **`alone` undercounts.** It counts `TRAIN: 1 of 1` only, so a train that began with two and ejected one isn't counted. Counting it would mean reading the train log in the git common dir, which isn't history. Say if you'd rather have a new committed field.
- **`saved_s` is an estimate** (counts times median gate seconds), labelled as one. Drop it if you'd rather the report give only the counts and medians.
- **This repo's `./check.sh --rest` is in scope** (R8), and it edits `check.sh`, a sensitive path. Without it, this repo's landings would all count as `full` or `train`, and the figures would show no reuse.
- **`.sdlc/SDLC.md`'s gate block** has been wrong since 445. R13 rewrites it along with the rest; say if you'd rather fix it separately.
