
- **Resolved:** *How does the script tell the screenshots show the change?* The intent's
  recommendation assumed the shoot step already has the base's shots. It doesn't: `shots()` takes
  only the change's build, one set per round and role (`factory.py`, `shots()` and its caller in
  `agent`). R12 adds a base set, shot once in the change's worktree before its first build. It is the
  largest piece of this change and the smallest saving. If you'd rather not take it on, R12–R16 come
  out cleanly and the UI outcome becomes a follow-on seed. A better follow-on may be shooting the page
  the change touched (*Alternatives rejected*).
- **Resolved:** *Should ui and ux merge?* No. They stay two under one condition, as the intent
  recommends. The design notes say "merged". The intent, which wins, leaves it open and recommends
  against it, so that is the disagreement.
- **Resolved:** *Is light-depth behaviour trimmed too?* No, per the intent. The notes proposed
  dropping it together with the landing trim. Named under *Alternatives rejected*.
- **Resolved:** 648 is met in code: `run_records._says_none()` is in this branch's base.
- **Left for you:** the intent's constraint "no trim where a full-depth review hasn't already read
  the same code" holds literally only for the landing trim (R1). The light test trim (R9), the
  patch trims (R5–R7) and the UI trim (R13) all leave out a review where no full-depth review read
  that code. The intent's Outcome asks for each of them, so I read the constraint as governing the
  landing. If you meant it for all four, R5–R16 would shrink to almost nothing.
- **Left for you:** does a host that set `[patch] review_lines` "keep its choice" (Constraints) when
  a due round is reviewed by fewer roles? I read the key as deciding *which* rounds are reviewed,
  which R5 keeps. The other reading, where a set key keeps today's full panel, is one more condition
  in `patch_verdicts()`. It would mean a host with `review_lines = 0` gets no saving.
- **Left for you:** a due patch round whose ask names no reviewer-raised line (your words, a carried
  fix, a builder's or approver's default) keeps the full panel (R5), since there is no role to narrow
  to. The alternative is no review at all, which would leave a patch built from your own words read
  by nobody.
- **Left for you:** train rounds lose their by-path `code` and `test` reviewers and the `test` on a
  red (R6, R7). That follows the intent's "only the roles", but it goes further than the "run's
  panel" the Problem names. Say if you meant only the full-panel-when-due part.
- **Left for you:** the patch round's trim is said in its question, its preview, the landing
  question and `patch-verdicts`' `review`, but not on the board. The board's patch track reads no
  record of a round's reviewers today, so it isn't a place "where the panel is said".
- **Left for you (out of scope, not designed):** the retrospective's `Landing catches: k of n`
  counts every factory-reviewed change in `n`, so changes whose landing ran no review now dilute it
  (`retro._landing_catches()`). Worth a seed if you read that figure.
- **Nits:** none was offered with this change, and the intent names none, so none is taken in.
- **Unread:** none. The design notes name no image or file.
