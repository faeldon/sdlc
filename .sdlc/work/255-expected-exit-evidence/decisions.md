# Decisions

- [x] D1 (builder round 1, default): Accept only the `!` form, not an `expect: <n>` note (the intent's open question). Going ahead with `!` alone unless told otherwise. → settled by the approver: The intent's Outcome names only the `!` form, and the code reviewer agreed with `!` alone. The tests pin the one form, so a second `expect: <n>` syntax isn't needed to meet the Outcome. The `expect: <n>` note can come later as a seed if anyone wants it.
  - OPTION: `!` only — one form, which bash itself reads, and it covers every "nothing matches" check; a check needing one exact non-zero code can't say so
  - OPTION: `!` and `expect: <n>` — handles a specific exit code; adds a second syntax to parse and explain, which can drift from what actually ran
  - WHY: the bug's case, and every absence check by `grep` or `git grep`, is any non-zero exit, which `!` states exactly
