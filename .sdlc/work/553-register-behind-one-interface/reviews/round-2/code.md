VERDICT: PASS

All the changes kept last round were made. I read the code, the tests and the docs, and ran no tests. The gate record `build/round-2.gate.md` is PASS.

- **Edit-file refusal:** `FORMS` names every accepted form: `Retire`, `Set <Priority|Theme|Issue>`, `Update` and the unfenced entry. The new cases for the `Update <id>:` line, the lower-case `Set` line and the fenced entry assert it.
- **Refusal tests:** each `REFUSED` case now asserts both the diagnosis and the fix text, in the same refusal line. The missing case for `` `Update <id>` is there twice `` is added. Cases for an id not in the register, two operations on one id, a repeated key line, an unclosed fence, and an update or set that changes nothing are in as well.
- **Docs edits:** the `REFERENCE.md` lines at 780, 1091 and 1246, the `CONTRIBUTING.md` row at 387 and the `AGENTS.md` sentence at 281 all carry the requested wording.
- **Nits from last round:**
  - An unfenced `Retire`, `Set` or `Update` line inside an entry is now refused (the `ABOVE` cases).
  - `entries` catches `OSError` and `UnicodeDecodeError`.
  - `skills/bug/SKILL.md` now says "the whole entry as it becomes", at lines 223 and 249.

## Notes
- NIT: skills/bug/SKILL.md:37: `entries` still prints the whole register inside a `&&` chain with `config`, `bugs` and `upstream`. Past the Bash output limit, the other commands' output drops out of the preview; run `entries` as its own call. {robustness S low}
- Done well: `register_file.py` sits behind `register_of()`, and the refusal table pins the diagnosis and the mend together. That makes a mend that someone later drops show up as a test failure.
- I ran no tests and no commands; this was a read of the diff and the gate record.
