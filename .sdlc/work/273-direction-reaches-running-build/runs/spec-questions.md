Resolved:
- **One direction file, or `R<n> (person, direction)` lines in `decisions.md`?** `R` lines in
  `decisions.md` (R1). `revise`, `restart` and `fix` already keep the person's words there
  (`REVISION_RE`, `RESTART_WORDS_RE`, `landing.FIX_WORDS_RE`), and `LEDGER_RE` already reads past
  them.
- **Does a direction the reviewers must know reach them too?** Yes. Reviewers, the arbiter and
  the approver are told each direction the build was given (R8), so none asks to undo the
  person's word.
- **How a direction that departs from the spec is treated** (the intent's constraint): as a
  blocking decision naming the direction and the requirement, never a spec edit (R9).
- **Why the same question reached the person twice:** in the code, `cmd_decisions()` matches a
  reworded raise by its alternatives only under the same `source`, `builder round N`. A builder
  resumed in a later round misses that match and gets a new `D` line. Also, a blocking raise
  whose exact text matches an answered line is filed as nothing today, yet the builder that
  raised it stopped; nothing resumes it (R6).

Left for the person:
- **How "the same decision" is told** (partly resolved). The script matches by text, by first
  line, or by the same raiser role, kind, options and why with the round ignored (R5). A question
  reworded *with* different options is not caught, and still reaches you once more. Closing that
  gap needs a model to judge whether two questions mean the same (a cost per run, and a wrong
  match hides a question from you), or the builder citing the line (rarely there when it's
  needed). The spec takes neither. Say if you want one.
- **Where `direct` cuts in.** As drafted, it replaces `gate`, `parked` and `approve`, and waits
  out `review` and `arbitrate`. Letting it cut into a review round gets the words to the builder
  sooner, but throws away that round's replies (one round's reviewer cost).
- **A direction given at `stage: test`.** As drafted, the skill refuses it and points to
  `/sdlc-factory:decide` or a restart's `yes, <words>`. The other choice, recording it for the
  restart to pick up, would let words sit unread if no restart comes.
