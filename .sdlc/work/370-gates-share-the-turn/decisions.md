# Decisions

- [x] D1 (behaviour round 1, blocking): A gate on its fixed weight can now start ahead of a fit gate that is earlier in line and waiting for cores, including a landing's gate. Should it? Recommend no. → decided: keep a free turn from tickets behind a fit gate waiting on cores
  - OPTION: keep a free turn from tickets behind a fit gate that is waiting on cores — queue order holds as it did before. It needs `take_plan()` and its pinned copy to read the ticket's `cause`, and the fixed gate waits as it does today.
  - OPTION: accept it — no code change, and accepts and agents can already pass such a gate. But fixed or hand gates can then take the machine one after another while a landing's gate waits, until `SLOT_WAIT` expires and stops the train.
  - WHY: the intent says queue order holds and the landing's gate keeps its place at the head. The spec's R7 covers only a fit gate behind other tickets, not this direction.
- [ ] D2 (approver round 2, look): `plugins/factory/README.md:350-351` — the "never starts ahead of it" claim is false with `gate_jobs = 2`, which is deprecated but still read. The suggested fix is to begin that clause "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it".
- [ ] D3 (approver round 2, look): reconsider the approach — The approach holds and another build round isn't worth running: all that is left is to qualify one README sentence with "under the default `gate_jobs`", or to land as built and carry it as a seed.
