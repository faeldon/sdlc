# Decisions

- [x] D1 (builder round 1, default): Should `slot_free()` replace an outside regular file with a placeholder word, rather than removing it as the spec's "set aside" reads? Going ahead with the placeholder. → settled by the approver: The spec says a set-aside word "never changes how the list reads a program or a flag" (R10 and *The slot rule*). A placeholder keeps every word in place, so `git <file> log` stays held. Removing the word would shift the subcommand. The code review and security review both confirmed the placeholder, and the R10 test pins it.
  - OPTION: placeholder `outside-file` — no flag's value or git subcommand shifts, so `git <file> log` stays held; one word the list sees isn't what the shell runs
  - OPTION: remove the word — the spec's literal wording; `git <file> log` would read as `git log` and be freed
  - WHY: the spec's rule that a set-aside word "never changes how the list reads a program or a flag"; R10's test pins it
