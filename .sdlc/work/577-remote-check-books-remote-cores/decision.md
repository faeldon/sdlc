DECISION: READY

## Why
Every Outcome item is built and tested. The review's code, behaviour and docs rounds all returned PASS, and the gate passed on both attempts. `command_kind()` stays pure, `measured_cores()` keeps `remote` rows apart from `suite`, and a fallback keeps its own gate hold. The only open items are two style nits and one unlikely behaviour finding, which the landing shows as seen.

## Open items
- None open. The code reviewer left two nits: the long README line near 520, and a comment for the second `command_kind()` call in `cmd_command_run()`. The docs reviewer left the same README nit. None is blocking.

## Decisions to confirm
- SETTLED: D1: The Approach words it as `round_remote` alone, but `cmd_check()` goes remote only for a round-scope check, which needs `round_check`. The code reviewer (round 1) and the README agree on booking `remote` only when both keys are named, and the intent's Outcome says the kind follows where the check actually runs.
- SETTLED: D2: The code reviewer's round 1 restates and agrees with D1, and the tests pin the two-key rule. It is an internal booking rule in the factory's own pool, so it touches no published interface and no policy.

## SHOWN
- SHOWN: D3, the behaviour reviewer's finding — a `factory.py check` run by an agent at a landing round would be booked `remote` while it runs the whole local suite, because `_round_remote()` only reads the config keys. It is unlikely, since builders run `check`, and the booking only misjudges cores.
- SHOWN: Open question in the intent — whether 572's remote landing and bisect gates should book by the `remote` measure. This change does not take that up.

## For the person at ship
- Look first at `command_kind()` and its two-step call in `cmd_command_run()` in `plugins/factory/scripts/factory.py`, then at `measured_cores()` in `machine_pool.py`, and the README's *Per-command slots*.
- No published interface is touched. The history row's `size` gains the value `remote`, and that file is the factory's own.

- IMPACT: patch — a host that names `round_remote` gets better core booking. No config key or command changes.

`notes.md` does not exist, so there are no undone items.
