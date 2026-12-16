VERDICT: PASS

I found nothing that needs rework. I read the diff against the intent's six items and read the gate record, but I ran no tests myself.

- **REFERENCE.md audit name:** Every spot that means the change-folder and register audit now says `vet`. Each `check` left in the file means the host's `[commands] check`, the `factory.py check` step, a factory step's own record, or the historical rename note, so they are correct.
- **Guard wording:** The deny text, the guard module's docstring and REFERENCE.md's guard bullet all say the same thing. The mention case is a pure addition to the existing reason, and the decision logic is untouched. `tests/test_guard.py` pins the new words.
- **Factory README:** The risk-signal list now includes a person's step and `[land] behind`. `mode` and the commented `gate_jobs` moved above `[light]`, and the `gate_jobs` comment now says "kept above [light]". That fixes the old comment's wrong "above [machine]".
- **`templates/checks.md`:** The note keeps its shape (one title, one `>` note, sections). The same text is mirrored in the builder agent's embedded template, so the two stay in step.
- **Spec-writer:** The bullet now reads "the test or check that would fail without it".
- **Gate:** The gate record `round-1.gate.md` says PASS.

## Notes
- NIT: plugins/factory/agents/spec-writer.md:42: The reflowed bullet leaves one line of about 109 characters beside shorter neighbours; rewrap the paragraph. {style S low}
- Done well: the change is minimal and behaviour-neutral. The guard test pins the new wording.
- Ran: `git diff`, `git status` and greps only. I ran no tests, and I did not run the gate.
