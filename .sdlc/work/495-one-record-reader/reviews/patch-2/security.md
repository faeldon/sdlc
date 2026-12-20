VERDICT: PASS

## Notes

This round moves code and changes no behaviour, so nothing in it is exploitable. It deletes ten functions from `plugins/factory/scripts/machine_pool.py` and has every caller use the one copy in `scripts/run_records.py`. It adds no new input, command, subprocess, dependency, network call or write.

**Trust boundaries.** The only untrusted input this code handles is the JSON in the git common dir's gate-queue tickets, holds and urgent file, which any process on the same machine can write. `read_ticket()`, `read_hold()` and `read_urgent()` check that input. The risk is that the fold weakens one of those checks (Tampering) or lets a bad file crash or stall a gate (Denial of service). I checked that it doesn't:
- **The parsers are unchanged.** I parsed the deleted functions from `a92a2d11`'s `machine_pool.py` and the surviving ones in `run_records.py`, removed their docstrings, and read `factory.run_records.X` as `X`. Eight of the ten are identical: `_whole`, `gate_turns`, `read_hold`, `read_ticket`, `read_urgent`, `slot_pick`, `slot_range` and `take_plan`. The other two differ only in form, which I read by hand:
  - `queue_order` uses `QUEUE_LEVELS` directly instead of through a local name.
  - `step_weight` builds its error message inline.
  
  The type checks, the `bool`-is-not-`int` guard, the limits on `cores`, `weight` and `dependents`, and the fallback to None or an empty set on a bad file are all unchanged.
- **No caller is left behind.** I searched for `machine_pool.<removed name>` and for `getattr` or `monkeypatch` on `machine_pool`. No call or patch names a deleted function: the remaining patches are on `usable_cores`, `memory_pressure`, `process_list`, `_factory_roots`, `machine_slots` and `memory_figures`, all still defined.
- **The other files.** In `scripts/sdlc.py` only a comment changed. In `factory.py`, three `step_weight` calls now go through `run_records`.
- **Secrets and local details.** The test changes and the new `plan.md` entry hold no secret, credential or local path.

**The gate.** `build/patch-2.gate.md` records a PASS on `./check.sh --round` (round scope), exit 0, tree unchanged.

**What's good.** Each validator now exists once, so the factory and the hand gate can no longer drift apart in how they check a ticket or hold. Adding `machine_pool.py` to `FACTORY_SIDE` means R5's test now blocks anyone from copying them back.

**What I ran.** `git diff a92a2d11… --stat` and the diffs of the changed paths, the parser comparison above, and the searches for leftover callers and patches. I did not run the gate.
