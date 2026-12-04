# Notes

- [x] An approver's reask sends the `approve` prompt as it would read at the stop: `exhausted` is → dropped: the reask answers what the script found in the reply, and the last reply still holds the reasons; revisit only if approver reasks prove common.
  false there (a stop never sets it), so a reask after a run that ran out of rounds isn't told so.
  Its own last reply still holds the reasons; worth a look if approver reasks prove common.
- [x] A reviewer's reask sends `review`'s `main` part alone, without the `reworked`, `handed` or → dropped: by design, since the reask only answers what the script found in the reply.
  `earlier` parts its first reply had: those depend on the step being `review`. It is told what
  the script found in its reply, which is what the reask answers.
