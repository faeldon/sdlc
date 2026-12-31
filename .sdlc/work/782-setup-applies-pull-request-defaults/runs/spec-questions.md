
- **Answered: how a declined direct landing is recorded, so an update asks once.** The spec writes
  `direct = "none"`, a new value meaning nobody, and an unset key keeps that meaning too (R1, R2).
  This is my proposal, not something the code decides, so please confirm it. The other choice is a
  flag in `.sdlc/setup.json`, which you couldn't see in the config (*Alternatives rejected*). One
  cost: a teammate on an older plugin gets a config warning for `"none"`, though it still means
  nobody.
- **Answered: own approval for auto-merge, or a clause in the one WAIT?** A clause, named in the
  question and in each yes option's preview, along with how to undo it in GitHub's settings. Setup's
  single WAIT is a tested rule, and *leave one out* still lets you drop it.
- **Answered from the code: can `pr-check` tell required reviews from nothing required?** Yes, with
  a small addition. The tracker's `_requires_pr()` already fetches the ruleset rules and classic
  protection's review settings (`scripts/trackers/github.py`), but keeps only whether a rule exists.
  The review count (`required_approving_review_count`) is in those same replies, and
  `merge_requirements()` reads it (R5). GitHub shows classic protection only to an admin, so for
  anyone else the line says `unknown`.
- **Answered from the intent: is turning auto-merge on for the whole repo right?** The intent's
  Outcome already says setup turns it on, and GitHub has no per-role switch. The preview says it
  covers the whole repo. Auto-merge only merges a pull request once GitHub's own requirements pass,
  so nobody can merge anything they couldn't already.
- **Answered: the `setup` case's fixture**, named in the intent's Affected. It stays unchanged: it
  tracks locally, so the new `direct` item doesn't apply to it, and
  `test_the_set_up_fixture_is_complete` keeps passing.
- **Left for you: one person's repo with a required review.** Auto-merge then counts as having
  something to wait on (`met`), but GitHub won't let an author approve their own pull request.
  Should the line say so? I left it out to stay inside the intent.
- **Left for you: a "leave one out" of the `direct` line in Step 4.** It writes nothing, so the
  offer comes back on the next run. If dropping the line should count as a no, Step 3 would draft
  `"none"` in its place.
- **Nits:** the prompt offered none, and the intent names none, so the Requirements have no
  `Nits taken in:` line.
- **Design notes:** every point is accounted for.
  - The supervisor's four proposals are taken: writing `direct = "admin"` (R10), the auto-merge
    offer named in the approval (R7, R11), saying when nothing is required and adding no rule (R5,
    and *Alternatives rejected*), and the one offer on an update (R2–R4, R10).
  - The issue's points are taken too:
    - where the default lives: written in the config;
    - no per-role switch: answered above;
    - a required check can refuse an admin's direct landing: in R5's text;
    - instructions versus a change: the change is made behind setup's yes where the account may
      make it, with instructions where it can't (R7, R8).
  - The notes and the intent don't disagree, and nothing they name went unread.
