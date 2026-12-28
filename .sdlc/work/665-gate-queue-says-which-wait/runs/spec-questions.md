
Open questions resolved:
- **Holders when many hold the pool (intent):** named by change and step, the three holding the most slots, then `and N more` (R5). Naming them all would break the one-line row.
- **Where the step's name comes from (intent):** from `machine_slots()`'s own `kind`, `step`, `level` and `size`, plus two new keywords: `fallback`, passed at the two fallback sites, and `task`, passed by `agent` (R11). `step` can't carry it because it's the history's key, and the fallback's `step` is `gate`, the same as a plain gate's.
- **Hand gate detail (intent):** `deciding`, every slots kind through the same pure `slot_wait()`, and memory as `mem-unread`. It gets no CPU kinds, since it has no fit admission (R15).
- **Retro "must read the same" (intent, Downstream):** the code answers this. Retro and tune read `runs/machine-waits.jsonl`'s `pool` and `memory` seconds (`run_records.machine_waits()`), not the ticket. R7 keeps those rows and `charge()` as they are.

Taken from the notes in a changed form:
- **"Decide behind in line before reading memory and CPU"** is taken as deciding the recorded wait first (R6). The reads and `cause` stay as they are (R7). The intent's own Constraint allows changing the ordering, but skipping the reads would change `cause`, which feeds admission, expiries, parks and retro's split. The reasons are under *Alternatives rejected*. If you want the reads skipped too, it's a narrow follow-up with those costs.
- **Critical memory** is an attribute of each memory kind, not a kind of its own, so `critical` and "from outside" can show together.
- **"Written when the wait starts and when its kind changes"** is widened. A slots wait is also rewritten when the change or step it names changes, and a memory or CPU wait at each of its 5 s polls, so the load and GB shown are current (R10). The original wait, on load 3.0, was hard to read partly because the figures didn't say what was happening.
- **"A review"** in the intent's list of steps shows as `review session` where `agent` passes its task. Autopilot's and a seed's sessions read `agent session`.

Decisions in the notes, accounted for:
- "Not folded into 664" is under *Alternatives rejected*.
- "Build after 661 lands" is under *Design*, *Boundaries*. The intent's `depends_on:` is empty, though. Should it name 661, so the factory holds the build until 661 lands?
- "'slots full' unchanged" was overruled in the notes by the widening, so the slots kinds are in (R5).

For you to decide:
- **The words themselves.** The table in *Design* is the contract R13 tests against. Edit any phrase now, before it's pinned.
- **Nits:** none were offered with this change and the intent names none, so the Requirements section has no `Nits taken in:` line.
