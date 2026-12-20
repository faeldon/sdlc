VERDICT: PASS

No doc this change touches says anything false, and no new doc is needed. The change moves the machine code from `factory.py` into `plugins/factory/scripts/machine_pool.py`.

- `plugins/factory/MACHINE.md` now points `machine_slots()` at `machine_pool.py`. That is correct.
- The new paragraphs in `plugins/factory/README.md` and `AGENTS.md` state the module's scope and where its rules live. Both say the constants stay in `factory.py`, where core's copies are pinned.
- `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` name no moved function as living in `factory.py`. I grepped the moved function names for that and found nothing.
- No stale lines were named.

## Notes
- NIT: `AGENTS.md`:495: the intent says the module is `machine.py`, and the change built `machine_pool.py`. The docs follow the built name, so they are consistent. The intent and spec are the only places left with the old name. {docs S low}
- Done well: the module's rules sit in its docstring, and the docs only point to it.
- I read `AGENTS.md`, the diffs to `AGENTS.md`, `MACHINE.md` and the factory `README.md`, `intent.md` and the head of `machine_pool.py`. I grepped `README.md`, `docs/*.md` and the factory docs for the moved names.
- I did not read `spec.md` or `plan.md`.
