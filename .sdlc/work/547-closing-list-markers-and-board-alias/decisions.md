# Decisions

- [x] D1 (builder round 1, default): Does the board reach the tracker for the alias rule, or does the rule move to core? Going ahead with the tracker unless told otherwise. → settled by the approver: the intent's Approach allows reaching the tracker as 536 does, and *Adds or removes* asks for the tracker's one rule to replace the board's copy. `_issue_base()` calls `issues_url()` only where `ids_mode()` is `github`, and the code, test and behaviour reviews found it holds.
  - OPTION: through the tracker — one copy of the rule, reached as 536 does for pull requests; the board loads a tracker for a link, which `ids_mode()` already does
  - OPTION: move the rule to core — no tracker needed for a link; core would then hold GitHub's host names
  - WHY: what is GitHub's stays in the GitHub tracker, and links show only where that tracker numbers changes
  - REASON: spec
- [x] D2 (builder round 1, default): Does the person's throwaway-repo check gain these shapes? Going ahead without adding them unless told otherwise. → settled by the approver: the intent's Outcome makes a test per shape the proof and asks for no manual check, and its Constraint says an extra pair of backticks is the cheap mistake, so the shapes are right to quote whether or not GitHub would act on them.
  - OPTION: leave it — the check is only in 532's closed spec, and the tests cover each shape; GitHub's own reading of them stays untried
  - OPTION: write the check into `docs/CONTRIBUTING.md` with these shapes — it lasts and can be repeated; it adds a manual step to maintain
  - WHY: no living document holds the check, and the pattern quotes these shapes whether or not GitHub would act on them
  - REASON: spec
- [x] D3 (behaviour round 1, finding): the factory's slot gate refused five shell calls with exit 75, each after about 303 s, including a bare `python3 -c "print('shell ok')"`. Calls worked afterwards, but a reviewer on this machine can lose about 25 minutes to the queue. → decided: seen at landing
