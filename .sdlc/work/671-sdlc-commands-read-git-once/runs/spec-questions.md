
Resolved:
- **Show first, or `cat-file --batch`?** Show first (R1). It gives the same answers with no new reader, and the batch reader is the retrospective's seed. Because a show that succeeds proves the ref, `_host_cases()`'s extra verify goes away with no change of its own.
- **Keep the signatures, or change the tests?** The intent's Affected section already lists the stand-in tests, so they change with the code. Every hand-down is an optional keyword, so only stand-ins on the hand-down path change, and none is renamed. I found more than the notes list: `tests/test_evals.py:294` and `:547` stand in for `_cases_report`, and `tests/test_deploy.py:520` and `tests/test_proposal_lifecycle.py:215` for `_config_at`, whose signature doesn't change.
- **Base files: reuse `base_config()`, or hand a value down?** Hand down (R9), and only for `factory.toml` in `status` and the board. `preflight`'s `config.toml` readers follow different rules on purpose (Alternatives).
- **Fold `work_ignored()` into the `--stdin` call?** Taken, behind a test written first (R6). From git's code, `--stdin` paths go through the same check as paths given as arguments, so the slash should still mark a directory. If the test shows otherwise, the build stops and asks. Separately, handing `analyze()`'s answer to `next_up()` (R7) is safe only when both read the same checkout. `status` runs `analyze(root)` but `next_up(home)`, and a worktree's `.gitignore` can differ, so R7 limits the hand-down to that case.
- **The combined root and common-dir read?** Not taken. It needs a new store of roots, which the intent rules out, or it fails on a bare layout. Its payoff isn't established.
- **Re-key `_TRUNKS`?** Not taken. The intent takes it only on a measurement, which belongs after this change. Verification names the row to look at.
- **Nits:** the prompt offered none and the intent names none, so the Requirements section has no `Nits taken in:` line.
- **Design notes, decision by decision:**
  - The person's three decisions are served: a faster suite, the code changing first, and this as one of four seeds.
  - Taken, each as a requirement: preflight's diff (R3), ship (R5), the folder question (R6 and R7), the listing (R8), `main()` (R2), `_config_at()` (R1), the board's reading (R9 and R10).
  - The base files piece is narrowed to R9.
  - Everything under *Turned down* is under Alternatives.
  - The commands' own `--show-toplevel` and `_own_script()`'s order are not taken, with reasons there.
- **Where the notes and the intent disagree:** the notes recommend two changes and the intent asks for one. The intent wins, so this is one spec, with the cut marked at R2.
- **Unread:** the review's report files the notes name (`README.md`, `appendix-tests.md`, `appendix-design.md`, `appendix-research.md`, `architecture-review.md` and `data/`). I relied on the notes' quotes of them and checked each cited line against the code, where the line numbers match today's base.

Left for the person:
- **One change or two?** As written it is one. To split it, R1 and R2 become the first change (no signature changes, lowest risk, measured on its own), and R3 to R12 the second.
- **Should R6's fold stay in if its test fails?** If git doesn't report the slashed folder through `--stdin`, you choose between keeping two check-ignore calls with R7's hand-down only (about 2,100 processes saved instead of about 7,300), or another shape.
- **`cmd_new()`'s `--show-toplevel` (1,700 in the run).** It is a repeat only when `new` is called through `main()`. Taking it would make `cmd_new()` trust that its caller passes the top level. I left it out; say if you want it in.
