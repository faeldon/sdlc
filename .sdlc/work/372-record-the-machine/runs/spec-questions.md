
I left one thing for you, and answered the rest from the code.

**Your decisions:**

- **What goes into the class hash (D2, R2/R3):** I've written cores, memory rounded to a power of two, and architecture, and left out the CPU model.
  - Adding the model would separate two same-size, same-arch machines of different speed, but it is closer to identifying your machine and its text varies by OS.
  - Dropping arch would make an Apple-silicon and an Intel 8-core/16 GB machine one class, though they run at very different speeds.
  - Decide before this lands: changing the facts later splits every class in history into an old and a new one.
- **Scope: lead time, stage clocks and the scorecard stay pooled.** Your outcome says "each duration it reports". I've applied it to the pipeline's machine-bound durations only: gates, waits for the machine, and machine use. My reason is that lead time and the stage clocks are mostly people's and queues' time. If you want those split too, it's a scorecard change in `indicators.py` and a larger spec.

**Questions I answered from the code:**

- **Which machine is recorded?** The one close runs on (D1). Every factory duration the retrospective reads comes from a record that counts only while this clone's records ledger vouches for it (`vouched()`, `RECORDS_LEDGER` in the git common dir). So those steps ran in the clone that closes. Recording the machine on each `runs/machine-use.jsonl` row would touch `factory.py` and `factory_records.py` and their pinned copies, and still give a hand-built change nothing. A clone moved to another machine mid-change is the accepted limitation, and the docs will say so.
- **Per-core figure: CPU seconds, wall × cores, or both?** Both, each where its data exists (D3, R11). Gate records hold wall seconds alone (`_gate_spreads()`), so gates get wall × cores. The factory's use rows already carry CPU seconds (`use_by_step()`), so those get CPU seconds per run.
- **An all-digit class reading back as a number** (found in the code, not in the intent): the generic `parse_trailers()` path would turn a class like `01234567` into the int `1234567`. R4 keeps it as text.

No nits are taken in: neither the intent nor the request names one.
