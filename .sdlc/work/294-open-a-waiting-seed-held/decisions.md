# Decisions

- [x] D1 (builder round 1, default): A seed held only by a dropped change still reads as `building` itself, while seeds that come after it wait (the R2 refusal says "no change has taken it"). Going ahead with this unless told otherwise. → settled by the approver: the code answers it, and the line's premise is wrong for real runs. `status` and the board pass `next_up()` only `analyze()`'s `open` list, which leaves out dropped changes. A seed held only by a dropped change therefore reads `ready`, not `building`, as the behaviour check saw in both rounds. Seeds that come after it wait, as R2 requires, and `test_open_seed_says_why_a_seed_is_no_longer_open` covers that path. Nothing about the seed's own placement differs from before this change.
  - OPTION: keep it `building` — the list of what's being built is unchanged, as the spec's design says; the refusal's wording is slightly loose
  - OPTION: read it as `ready` — status would put it forward again; that changes what `status` shows as being built for every dropped change
  - WHY: the spec says the list of seeds being built stays as it was, apart from the `After:` wait
