VERDICT: PASS

Checked each requirement against the diff and the tests. The gate record (`build/round-1.gate.md`) is green, with exit 0. The code and the tests for R1–R13 line up. I ran no tests myself.

- R1–R3: `guide_passage()` reads files only and calls no git. `_guide_imports()` follows imports one level deep and drops absolute, `~` and out-of-repo paths. The target order is the policy doc, then `AGENTS.md`, `CLAUDE.md`, `.claude/CLAUDE.md`, then the first import, then `AGENTS.md`. I traced the `CLAUDE.md`-imports-`docs/GUIDE.md` case by hand and it resolves correctly.
- R5–R6: `docs.guide_passage` is in `CONFIG_KEYS` and `BOOL_KEYS`, and `cmd_config` shows it. `_policy_doc()` is shared by `_resolve_docs()` and `guide_passage()`. Its `chosen` rule matches `load_config` (`set(docs)` of the `[docs]` table).
- R7–R10: the `passage` readiness item, the nudge, `setup_writable` and uninstall's `mentions` are all there. The three docstrings that state the shared rule name `passage_unasked()`.
- R11–R15: the `AGENTS.md` fixture, `drafts.md`, `REFERENCE.md`, `FEATURES.md` and this repo's own `AGENTS.md` all carry the passage.

## Notes
- NIT: scripts/sdlc.py:16639: `cmd_readiness` reads the guide files twice, once through `guide_passage(root)` and again inside `passage_unasked(root)`. Compute `unasked` from the dict already in hand. {refactor S low}
- NIT: scripts/sdlc.py:17975: uninstall's `mentions` reads only `docs.policy` and `docs.context`, so a passage in an imported guide such as `docs/GUIDE.md` is never listed. The builder already flagged this in `notes.md`. Reading `guide_passage()`'s `present` and `target` would close it. {robustness S med}
- NIT: scripts/sdlc.py:16403: `IMPORT_RE` is `@(\S+)`, so an import line with a trailing comment is not treated as an import-only file. That is acceptable, since it errs towards "holds content". {robustness S low}
- Done well: the passage reader shares one policy-doc helper with config instead of copying it. It also fits the `land_unchosen()` pattern, so the nudge, `complete` and the hook stay on one rule. The tests were written first, and the build report's evidence is specific.
- Not run by me: the gate, or any `checks.md` section.
