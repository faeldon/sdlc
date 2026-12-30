# Decisions

- [x] D1 (builder round 1, default): After a run's pull moves the base, `pull.tip` is the commit the fetch brought in, not the one `ls-remote` named. Going ahead unless told otherwise. → settled by the approver: Spec R2 says `tip` is `R`, and the Design's step 5 has the pull report the tip it fetched. Round 1 and 2 reviews raised nothing against it, and the build matches the spec.
  - OPTION: the fetched tip — matches what the base now sits on; differs from R2's wording only if the remote moved in the seconds between the two reads
  - OPTION: the `ls-remote` tip — literal to the spec; can name a commit the base isn't on
  - WHY: the report should name the commit the base was brought up to
  - REASON: spec
- [x] D2 (builder round 1, default): When `ls-remote` read the tip but the fetch then failed, so the tip still isn't held here, the run reports `unreadable` under R8's rule, not `left`. Going ahead unless told otherwise. → settled by the approver: Spec R8 treats a remote that can't be read as `unreadable`, refusing only a landing that pushes. A failed fetch after a successful `ls-remote` is that same case, so the spec answers it.
  - OPTION: `unreadable` — refuses only a landing that pushes, as R8 says for a remote that can't be read
  - OPTION: `left` — always refuses, even offline with push off
  - WHY: a fetch that fails is the remote not being readable; R8 already settles that case
  - REASON: spec
- [x] D3 (builder round 1, default): `commits` is null for `unreadable` and `absent`. For `diverged` it is the remote's own count, with both counts in `why` and the refusal. Going ahead unless told otherwise. → settled by the approver: Spec R2 asks for one shape with a single `commits` number. Design step 5 puts both counts in `why` for `diverged`, and `tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape` checks the shape.
  - OPTION: as built — one number, matching `left` and `behind` (what the base lacks)
  - OPTION: a `{ours, theirs}` pair for diverged — both numbers machine-readable; a second shape in R2's one shape
  - WHY: R2 asks for one shape, and the refusal names both counts already
  - REASON: spec
- [x] D4 (approver round 2, look): scripts/closing.py: `close --check`'s question and the run's deploy and cleanup config (`_config_at()`) — the question names the commands from the base before the pull, and the run reads them after it. A commit pushed to the remote's base in between could change those commands under a yes given for the old ones. The person decides whether to accept this as built, file it, or send it back. Security's fix is to refuse when the commands change across the pull, or to have `--check` read them at the remote's tip. → decided: fix: refuse the run when the deploy or cleanup command differs across the pull from the one the question named, saying which changed, so the person runs --check again
  - RISK: medium: a host command run on close or deploy may differ from the one the person approved. Only someone who can already push to the base can cause it.
