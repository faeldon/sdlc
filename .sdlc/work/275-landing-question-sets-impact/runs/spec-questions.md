
Resolved:
- **A new answer (`yes, with impact`) or part of `yes, with a fix`?** Neither as worded. A fifth
  answer breaks the 2–4 limit (`test_every_gate_offers_two_to_four_answers`). Folding it into the
  fix would set off the fix's builder round and its lasting `LANDING_FIXED` signal. So
  `yes, with a fix` becomes `yes, with a change`, covering a fix, a changed impact, or both (R2,
  R8). *Your call:* keep the old label to avoid the rename (R9 then goes, and the README and skill
  need wording that says a "fix" can be just an impact). Or use a re-asking `change an impact`
  answer in place of `leave one out`, which is closer to ship's `edit the message` but loses an
  answer people use.
- **Does a changed impact make the batch not clear, so a self-approving landing asks?** It can't
  arise there. A changed impact only comes from a person's answer, which is asked only when the batch
  isn't clear, and `--begin` refuses `--impact` with `--by auto` or `--by autopilot` (R3, R7).
  *Your call:* someone who wants to change impacts on batches that would otherwise land without
  asking would set `land.auto = false`. Nothing in this change does that for them.
- **Which values?** All four of `sdlc.py`'s `IMPACTS`, `none` included (the intent listed three).
  The approver can already propose `none` (`IMPACT_RE`) and ship accepts it, so leaving it out would
  stop the person from lowering a change to "nothing released". Say so if `none` should stay
  approver-only.
- **How the commit records it:** `impact=<person's> proposed=<approver's|unset>` on `Sdlc-Landed`,
  only when the person changed it, so the trailers alone tell the two calls apart. Reporting it in
  the retrospective is left out: the intent asks only that a retrospective can tell them apart.

Left for you: the label choice and the `none` question above. No nits are taken in.
