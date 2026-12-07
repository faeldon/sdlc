
I've drafted the spec for the evidence-module change; nothing is written to disk, as the brief requires. It has 11 requirements, each with a test that runs with no person present. No nits are taken in: the intent names none, so there is no `Nits taken in:` line.

**Questions the code answered:**
- **Which shared words move with the code?** `EVIDENCE`, `EXIT_RE` and `RUNS_THE_CHANGE` move too. Every module-level constant in the evidence block is built from them, and a bound module may not read `factory.<name>` while it loads. The cost is about a dozen call-site edits in `factory.py`, `landing.py`, `run_state.py` and four test files, plus the `EXIT_RE` pin in `test_modules.py` reading the new file (R7).
- **Can it load at the end of `factory.py` like the other modules?** No. `MEND_MARKERS` (~7323) reads the refusal wordings while `factory.py` loads, so `evidence.py` has to load before the first use (around line 350). That's safe because the module reads nothing of `factory`'s at load and its binding is a live view of `factory.py`'s names.
- **Does `factory_records.py` copy any evidence name?** No. Its shared names (`MEND_CAUSES`, `MEND_CAUSE_NAMES`) stay with `mend_causes()` in `factory.py`, so `test_every_shared_name_is_the_factorys` is unaffected.
- **What does "pure where it can be" mean here?** The module runs no command of its own and imports no `subprocess`. Its only reach into `factory.py` is `vouched`, `_vouch`, `_placeholders` and `_own_folder` (R4). The ledger and its lock stay single implementations, and the existing test that stands in for `factory._vouch` still reaches the record writer.
- **Do the tests need to move?** They're already in one file, `tests/test_evidence_record.py`. "Move with it" means their references change to `factory.evidence.<name>` and nothing else changes (R5).
- **Do other docs name these functions?** No. Only `AGENTS.md` and the factory README name evidence functions; `docs/`, the top-level README, the skills and the agents name none.

**Left for you:**
- **"Unchanged in count":** I read this as no test removed, skipped or renamed, with the count going up only by the new module cases (R11). If you meant exactly the same count, the `[evidence]` parametrizations would have to replace existing cases rather than add to them, which loses a check on the landing, run-state or autopilot modules.
- **`[review] sensitive`:** should `evidence.py` be added? Yes means every change to the factory's most frequent stop gets the deep review, and every run that touches it is held from autopilot's self-approved landing. No, the draft's default, keeps the intent's scope and treats it like `run_state.py`.
- **`docs/CONTRIBUTING.md`'s file table** lists `landing.py` alone of the factory's modules. Adding an `evidence.py` row is outside the intent, which names the README and `AGENTS.md`, so the spec lists it under *Ask first*.
