
**Open questions resolved**

- *Where each side file's line falls in build's Steps 0 and 3, and how many files that makes.*
  Seven for build, grouped by the condition that reads them: `seed.md`, `patch-round.md`,
  `hold.md`, `rerun.md`, `park.md`, `answers.md` and `words.md`. **Design** lists what each takes
  from Steps 0, 1 and 3. Step 2 stays whole, and each step `verdicts` names keeps a bullet in
  `SKILL.md` (R7), because `test_the_build_skill_handles_every_step_verdicts_names` reads only
  `SKILL.md`.
- *Whether land is split too.* Yes, with two files: `cases.md` and `resume.md`. `resume.md` also
  takes the stop list and the after-summary paragraph, which only a stopped or resumed train
  reads.
- *Whether the hook prints `orienting.md` whole or only its second part.* Whole, because a summary
  cuts both parts and the picks are in the first.
- *How a test pins the order of picks without pinning its prose.* By a `checks.md` section, not
  the suite: the four group names in order, ten numbered picks by their lead words, each rule's
  key phrase, and no finding as a pick. Only a deliberate edit breaks it.
- *What size ceiling each `SKILL.md` gets, and whether it is a test or a `retro` figure.* Both.
  The test pins a ceiling in bytes (bytes / 4 is `prose`'s token estimate): the size after the
  split rounded up to 500, at most 45,000 for build and 31,000 for land. `retro` reports it
  through the new `factory_skills`.

**Left for the person**

1. **`retro`'s `prose` doesn't include the factory's skills today.** `prose_metrics()` reads only
   the core's `skills/`, so the intent's measure ("`retro`'s `prose` shows each skill's
   `SKILL.md`…", Moves O5) can't be read as things stand. R10 adds `factory_skills`, a read-only
   figure present where the factory is in play. The other choice is to drop R10 and measure by
   the budget test alone, in which case the O5 line needs rewording. The retro skill's "three
   skills at most" rule still reads `prose.skills` alone. Extending it to the factory's skills
   would be a behaviour change I left out.
2. **Land comes out at about three quarters, not two thirds.** The intent's Outcome names
   *Resuming* and the cases' run for land and also says "about two thirds". Those two, the stop
   list and the after-summary paragraph together come to about 9 KB of about 39. Reaching two
   thirds would also need *What the loop does* (about 9 KB) moved to `resume.md`. That text is read
   on every landing, and `tests/test_skills.py` asserts its `filed_nits` under Step 3, which the
   intent wants to pass unchanged. Moving it is your call. The notes' table (land core about 6.5k)
   assumes more moves than the intent names.
3. **Output order and a possible cap.** The hook prints the file's text before the open
   instructions, as the intent orders them. If Claude Code caps a hook's added context, a long
   file could push the instructions out. The alternative is the instructions first, then the
   text. The `/compact` check in Verification will show which is safe.
4. **Removing the example update.** The register entry and the intent's Problem ask for it to go,
   and the format's rules stay in prose. If you'd rather keep a three-line example, it's a small
   edit to R12.
5. **Nits.** The intent names none, the prompt offered none, and none is taken in. So the
   Requirements carry no `Nits taken in:` line.

**Design notes, accounted for**

- Four groups, focus only within groups, a high bug before the ranked instructions, grooming last
  and only proposed, and standing instructions kept: all in R11.
- The flat list and focus winning outright: Alternatives rejected.
- The hook prints the file and the trim: R12, R13.
- Not a skill, a script or `AGENTS.md`: Alternatives rejected.
- Build split, land in the same change, each pointer stating its condition plainly: R1 to R3.
- The seed path read often: `seed.md` is a file of its own.
- One change, not two: Alternatives rejected.
- The only disagreement between the notes and the intent is land's size, item 2 above.
- The notes name no image or file outside the repo that I couldn't read.
