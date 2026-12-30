
- **Nit 2026-12-30-11: taken in as R7.** It is cost S, and its path, `_through_pr()` in
  `scripts/closing.py`, is code this design edits anyway. I left the same pattern alone in
  `_plans()` (`c.trunk` bare as its fallback). That fix is outside the nit's text and could be a nit
  of its own.
- **Answered: how `status`, the board and `checkout` show a change whose direct push landed but
  whose finish hasn't run.** `status` and the board both go through `proposal_said()`, which gets a
  `direct` case saying close finishes it (R17). `checkout` has nothing to adopt: no branch is pushed
  for a direct change, and `proposed_entry()` refuses `way` ≠ `pr`.
- **Answered as out of scope, but your call: whether `/sdlc:publish` needs the key.** Publish pushes
  only what the local base already holds. Under `pr`, `_local_ahead()` refuses anything a local
  base holds that the remote doesn't, so publish is never a way to land a change. A role check there
  would make the key a boundary, which the intent says it isn't.
- **Left for you: what GitHub returns for an organisation's custom role.** The spec fails closed:
  any value other than the five is "not offered". One real read settles it (Verification).
- **Left for you: the key's name.** The spec uses `[git] direct`, kept beside `land`, which it
  qualifies, and read from the same commit. Renaming it before the build is a find-and-replace.
- **Where the notes and the intent disagree (the intent wins).** The notes order the landing as
  "fetch, refuse ahead, fast-forward, refuse behind…". The intent says nothing local moves before the
  push. The spec moves the fast-forward into the finish (see *Alternatives rejected*).
- **An interpretation to confirm: "the role is read in the run that asks, never from `--check`".** I
  read it as: `--check` reads the role to decide whether to offer the answer, and the `--way direct`
  run reads it again itself, never trusting `--check`'s reading or a cache (R8). If you meant
  `--check` should not read it at all, the question can't know whether to offer the third answer.
- **Every decision in the notes is accounted for.**
  - As requirements: the push first, the lock free during it, the floor key, unset meaning nobody,
    the base-branch read, `CLOSE_KEYS`, the key deciding only the offer, the role read with a timeout,
    `--check`'s `direct` report, `--way` in both handoffs, the record before the push in
    `PROPOSAL_LIFECYCLE`, and `Sdlc-LandedVia: way=direct`.
  - Under *Alternatives rejected*: no offline mode, a refused push's two ways on, and never a rebase.
  - Left out, as the intent says: a direct way for release, retro, setup, the register move and
    drops; switching a proposed change; reading bypass lists; a setup question. The intent's possible
    split is noted at the top of the Requirements.
- **Unread:** I couldn't read `.sdlc/reports/hybrid-landing-2026-12-30/research.json`, which the notes
  cite (346 KB on one line, too large for a single read). I relied on the notes' summary of it and
  checked each cited claim in the code myself.
- **Unresolved:** the seed's `After: 2026-12-30-3` names a seed that neither the register nor any
  change folder in this checkout holds. The spec assumes nothing from it.
