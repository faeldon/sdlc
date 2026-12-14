DECISION: ESCALATE

**Why**

The rounds ran out with one docs change still kept: a sentence in the factory README says more than the code does. By the reviewers' account, all eleven requirements and D1 are built and tested, and the code, test and behaviour reviews passed round 2.

**Open items**

- docs: `plugins/factory/README.md:350-351` says a fixed-weight gate "never starts ahead" of a fit gate waiting for cores, which holds only under the default `gate_jobs = 1`.

**Decisions to confirm**

None. D1 is ticked with the person's own answer, and there are no open defaults.

**Reasons for escalating**

- ESCALATED: look: `plugins/factory/README.md:350-351` — the "never starts ahead of it" claim is false with `gate_jobs = 2`, which is deprecated but still read. The suggested fix is to begin that clause "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it".

## Reconsider the approach

The approach holds and another build round isn't worth running: all that is left is to qualify one README sentence with "under the default `gate_jobs`", or to land as built and carry it as a seed.

- **Round 1:** it kept a real R1 fault, where `accept` and agent tickets wrote `turn: false`, and a stale "one gate at a time by default" line that two reviewers raised. Both were fixed.
- **D1:** round 1 also showed that the spec's R7 covered only one direction of queue order. You decided it, and it was built.
- **Round 2:** the only kept change is in the sentence written for D1.

What recurred is README wording lagging the behaviour. R11 lists particular sentences to update, so its check can't catch other claims. The spec's design, the plan and the code don't need to change.

**For the person at ship**

- **Read first:** `take_plan()` in `plugins/factory/scripts/factory.py` and its copy in `scripts/factory_records.py`, where D1 adds the kept-back turn. Then the `turn = not (kind == "gate" and ...)` line in `machine_slots()`.
- **Published interfaces you already approved in the spec's *Contracts touched*:**
  - The new ticket field `turn`, which is additive.
  - The pinned copies in `factory_records.py`.
  - The narrower meaning of `[machine] gate_jobs`, which now bounds only gates on their fixed weight.
- **A gap in D1's protection, seen by the behaviour reviewer and not filed as a change:** the waiting gate's `cause` can briefly read `slots` (about 0.25 s) when another waiter probes the locks. A fixed gate polling in that window could start ahead. The reviewer couldn't make it happen.
- **A minor cost (code review nit):** a fit gate waiting for cores now holds back one slot more than before this change.
- **Your real-run checks:**
  - 366 Verification step 2: two measured gates run at once. The repo tests cover this with stand-in readings, so the real run doesn't replace a test.
  - The spec's second step: a hand gate beside a fit gate.
- **Gate:** the round 2 record is a `round_check` pass (`Scope: round`), not the full check.

- IMPACT: patch — factory gates that fit the machine now run at once instead of one after another, and no host has to change anything.

- UNDONE: docs: [context] plugins/factory/README.md:350-351: the rework's new sentence, "While it waits for cores it keeps a free turn from the steps behind it, so a gate on its fixed weight never starts ahead of it", is true only under the default `gate_jobs = 1`. `take_plan()` holds back one free turn, so with `gate_jobs = 2`, which is deprecated but still read, a fixed-weight gate behind takes the second turn and starts. I ran `factory_records.take_plan()` on 10 slots, with a fit gate of weight 2 waiting on `cpu` ahead of a fixed gate of weight 3: `gate_jobs = 1` gave `None`, and `gate_jobs = 2` gave `[1, 4, 5]`. Edit the end to "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it". → seed: Qualify the factory README's "never starts ahead" claim to the default gate_jobs
