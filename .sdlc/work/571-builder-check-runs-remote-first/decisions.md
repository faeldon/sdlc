# Decisions

- [x] D1 (builder round 1, default): After a remote exit 75, run the full `[commands] check` here, not `round_check`? Going ahead with `check` unless told otherwise. → settled by the approver: The intent's Outcome ("runs here as today") and Approach ("run today's local path") already choose the full `[commands] check` as the fallback after exit 75, and the build follows it. The Constraints keep `check` as it is without `round_remote`. This is neither a policy nor a published-interface call.
  - OPTION: full `check` — keeps a builder's local run what it was, as the Outcome and Approach say ("runs here as today"); a fallback costs the whole suite here
  - OPTION: `round_check` — the same as `gate`'s fallback and lighter; a builder's local full run would no longer be the whole suite
  - WHY: the intent's Outcome and Approach both say the fallback runs as today; the open question was left for this call
  - REASON: spec
