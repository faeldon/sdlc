VERDICT: PASS

- PREEXISTING: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when "a requirement it names really has no code or no test", with no exemption for one that only a revert could fail and that `checks.md` proves. It could still keep a "no test" finding for such a requirement. Add the same clause the code reviewer and approver now carry. The intent's title says "every factory role", but its Outcome names only those two, so I've filed this instead of sending it back.

## Notes
- NIT: plugins/factory/agents/reviewer-code.md:71: the inserted sentence runs into "Then look for what doesn't announce itself…" without a rewrap, leaving a line far longer than the rest of the file {style S low}
- **What's done well:** the history-write failure test now holds its block past the floor and asserts the write was tried. Without that, the new floor would have left it passing while testing nothing.
- **Requirements:** all three outcomes have code and proof.
  - The floor has two tests covering both sides of it and `measured_cores()`; the `MACHINE_USE` row is unchanged.
  - The two prompt wordings have `checks.md` sections. I read them against the files and did not run them: each greps squeezed text and would fail without the change.
- **D1 (floor of 2.0 s):** this is an open default, and I have nothing to add. Skipping short blocks also applies to short per-command agent calls, so a measure can only rest on longer runs. That errs toward the fixed weight.
- **Docs:** I left `docs/REFERENCE.md`'s "every measured block adds the cores it used" to the docs reviewer.
- **Gate:** `build/round-1.gate.md` records PASS for `./round-check.sh` (scope: round, exit 0). The lines it keeps show no test count.
- **Tests I ran:** `uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written"` (3 passed).
