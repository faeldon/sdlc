# Decisions

- [x] D1 (builder round 1, default): For Bash, filter first with `NAMED_RE` (today's `STEP_RE`, plus a backslash-newline or a quote before the step) instead of `subcommands()`. Going ahead unless told otherwise. → settled by the approver: Spec Design step 2 requires a cheap exit before the scanner (R7). `NAMED_RE` is that exit, widened to take in the backslash-newline and quoted-step forms R2 names. It never narrows `STEP_RE`, which stays unchanged for `guarded()` and PowerShell (R5, R6). The code review found it "wide enough to include every pair the scanner can find". The wider filter only means the scanner sees more calls, so the failure direction is still a refusal.
  - OPTION: `NAMED_RE` for Bash — R2's `backslash-newline` and `quoted-step` runs are refused; `STEP_RE` itself is unchanged for `guarded()` and PowerShell
  - OPTION: `subcommands()` as the spec's design says — matches the design word for word; those two R2 cases pass unrefused
  - WHY: R2 lists both cases, and the old filter never names them, so the scanner would never see them.
- [x] D2 (builder round 1, default): Match a shell reading a pipe (`echo "…" | bash`, `… |& sh -s`) on its text, as before, instead of treating the piped text as data. Going ahead unless told otherwise. → settled by the approver: Intent line 50 says a string fed to a shell must stay refused. Matching a piped shell on its text keeps today's refusal, so it opens no new way past the guard. The test round found R2's shell-fed cases, here-strings and heredocs included, denied outside their skill.
  - OPTION: text match for a piped shell — `echo "<run>" | bash` stays refused, as it is now; a mention piped into a shell is refused too
  - OPTION: treat it as data, as the design's "any other program's arguments are data" reads — one rule; a string piped to a shell becomes a new way past the guard
  - WHY: the intent says a string fed to a shell must stay refused where it is refused now.
