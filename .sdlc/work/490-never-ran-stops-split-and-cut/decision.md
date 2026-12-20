DECISION: READY

**Why:** All three reviewers (code, test, docs) and the behaviour check return PASS, and the round-1 gate is green. I read no finding that is still open at Critical or High. Every requirement from R1 to R14 has a named test or a `checks.md` check. D1 and D2 are both defaults the spec answers. Only minor nits remain, and each is recorded as a nit in the round reviews.

**Open items**
- None. These round-1 nits are not blocking:
  - code reviewer: `_and_chain`'s `text.split()[0]` could raise on an empty part (`evidence.py:1270`).
  - code reviewer: the read-file branch is missing a comment (`evidence.py:1527`).
  - docs reviewer: the `other` bucket in `REFERENCE.md` could be worded more clearly.
  - test reviewer: no test pins that `NEVER_RAN_SHAPES` matches the order the judge tests the shapes in.

**Decisions to confirm**
- SETTLED: D1: R12 and R1 read never-run mends from the `runs/mend-causes` lines, as `autonomy_counts()` does. The spec's R12 says `roles` come from those lines. `test_autonomy_counts_split_never_ran` pins the counts.
- SETTLED: D2: R13 gives the clause as `by shape, over <n> citations: …` and adds it whenever the window has a never-run mend, so an all-`unshaped` window reads `none`. `test_autonomy_text_names_never_ran` and `test_retro_autonomy_splits_never_ran` cover it.
- D3 is a finding, not a default. It is carried to `notes.md` and given its disposition under UNDONE below.

**What the person should see at the landing**
- SHOWN: R8 loosens exact-text matching for one shape. A cited `&&` chain now passes when each of its commands ran on its own and passed. `;`, `||`, `|` and `! ` chains, and any chain with an unrun command, are still refused (R9). The approved spec's *Contracts touched* names this, so it is not a look.
- SHOWN: `runs/never-ran.jsonl` is new. It is unvouched and read only by the retrospective, like `runs/mend-causes`. R4 pins that it decides nothing.

**A check only the person runs**
- PERSON: After the next window's factory runs, read `autonomy.spurious_stops.never_ran` in the retrospective. A healthy result has `by_shape` filled for each new never-run mend, the behaviour check's `unseen` and `cd` falling, and the builder's `chain` near zero. The person who runs the retrospective does this.

**For the person at ship**
- Look first at `plugins/factory/scripts/evidence.py`: `_judged()`, `_and_chain()` and `_never_ran_shape()`. Then look at the `agent` append in `factory.py` and the `reviewer-behaviour.md` Evidence paragraph.
- The one contract touched is the evidence check's "judge only against the record". The approved spec's *Contracts touched* (R8) says it loudly. It is built as that spec describes.

- IMPACT: patch — a never-run stop now ends less often and is recorded by shape. The retro report gains a field and a clause, and nobody holding the previous release has to do anything.

**Undone items**
- UNDONE: The judge reads a reply through `_placeholders()` alone, while the evidence record is written through `_own_folder()` then `_placeholders()`. A citation of the change's own folder by its bare number (`ls .sdlc/work/NNN/build`) is read as `work/<NNN>/…` (`_defused()`), while the record holds the same call as `work/NNN-slug/…`, so a citation of exactly what ran is refused as never ran. Reading the reply through `_own_folder()` first, as the record is written, would cut it; it changes what the judge matches, so it is left out of this change (found building R3's test). → seed: Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record
