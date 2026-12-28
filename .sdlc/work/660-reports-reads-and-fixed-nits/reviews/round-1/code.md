VERDICT: PASS

I found no Critical or Required findings. I read the diff and the gate record, and I ran no tests myself.

**Gate:** `build/round-1.gate.md` is PASS with Scope: round, exit 0, and the tree unchanged afterwards.

**Requirements by number:**
- **R1–R4, a builder's own report is kept:**
  - `own_report()` is gated on `EDITS_ROLES`, no reply holding the answer, changed bytes, and `## Evidence` in the written text.
  - For an added task, `before` is set to `start`, so the report is filed once and never repeated.
  - The kept report goes through the same passes as a reply, and `own_report: true` is set on the output.
- **R5–R7, the BUILT check:**
  - `unbuilt_in_report()` reads unfenced lines only.
  - The check sits after the evidence check, so it covers train rounds too.
  - It gives one mend, then a stop, and the problem text carries the `NO_BUILT` marker, which `_patch_task()` uses to pick the `built` mend part.
  - The mend cause stays `other`.
  - The `answers` part of `prompts/patch.md` now asks for the BUILT lines.
- **R8–R10, a read outside the checkout is slot-free:**
  - `_outside_file()` requires an existing path that resolves outside the folder, is a regular file, and is not under `/dev`, `/proc` or `/sys`.
  - Options and `~` words are never set aside.
  - The word is replaced by a placeholder, so the program and flags are still judged as before.
  - `landing.py`'s `read_only_command()` is untouched.
- **R12–R14, a patched nit is not filed:**
  - `patch_fixed_nits()` uses only done patch rounds' direction words and only findings written by a factory reviewer.
  - The map is passed through `nit_findings()`, `land_parts()`, `cmd_carry()` and the close guard's `write_findings()`.
  - The note-carrying `high` and `L` cases are checked before the new `fixed` case, so they keep their `note`.
- **R15, planted PNGs:** each PNG is removed before its command runs, and a failed removal sets the record's `problem` and stops the loop.

**Contracts:** The new code avoids the contract risks I looked for, with one exception, the Nits section's first item. The rest:
- A reviewer's target is never read as an own report.
- The slot rule only drops a path word; it never touches a program word or a flag.
- A nit is marked fixed only on a done round's direction words, never on a builder's line.
- The `docs/` and `plugins/factory/` docs are edited to match.

## Notes

- NIT: plugins/factory/scripts/factory.py:11110: `_outside_file()` compares `real` (resolved) with `here` (possibly not resolved, as on macOS `/tmp`). An in-checkout file can then read as outside and be set aside. This does no harm, since an in-checkout read is free anyway. Resolving `here` once would make the intent clearer. {robustness S low}
- Done well: the tests are built around the #658 shape and a second closing-message shape, and the 560 R4 test flips are called out in the spec.
- Not run: the gate, `checks.md` sections, and any test. I relied on the gate record.
