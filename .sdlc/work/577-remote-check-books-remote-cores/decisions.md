# Decisions

- [x] D1 (builder round 1, default): Book `factory.py check` as `remote` only when the base branch names both `round_check` and `round_remote`, not `round_remote` alone? Going ahead with both unless told otherwise. → settled by the approver: The Approach words it as `round_remote` alone, but `cmd_check()` goes remote only for a round-scope check, which needs `round_check`. The code reviewer (round 1) and the README agree on booking `remote` only when both keys are named, and the intent's Outcome says the kind follows where the check actually runs.
  - OPTION: both keys — matches when `cmd_check()` really goes remote (only for a round-scope check, which needs `round_check`); costs one more key read
  - OPTION: `round_remote` alone, as the Approach words it — simpler; a host naming only `round_remote` would book a check that runs here as nearly free
  - WHY: the kind should say where the check actually runs, and without `round_check` it runs here
  - REASON: spec
- [x] D2 (code round 1, default): (supersedes none) D1, which the builder raised, still stands. It books `factory.py check` as `remote` only when the base branch names both `round_check` and `round_remote`. That matches `cmd_check()`, which goes remote only for a round-scope check. I agree with the default, and the Approach wording ("`round_remote` alone") should be read as that. → settled by the approver: The code reviewer's round 1 restates and agrees with D1, and the tests pin the two-key rule. It is an internal booking rule in the factory's own pool, so it touches no published interface and no policy.
  - OPTION: both keys — the kind says where the check really runs
  - OPTION: `round_remote` alone — simpler, but a host with no `round_check` would book a local run as nearly free
  - WHY: booking by where the check really runs keeps the pool honest
  - REASON: spec
- [x] D3 (behaviour round 1, finding): `_round_remote()` only asks whether the base branch names `round_check` and `round_remote`. `cmd_check()` goes remote only when `_round_command()` returns scope `round`, and a landing round runs the full `check` locally. A `factory.py check` run by an agent at a landing round would therefore be booked `remote` while it runs the whole local suite. The intent doesn't cover that case. It is unlikely, since builders are the ones who run `check`. → decided: seen at landing
