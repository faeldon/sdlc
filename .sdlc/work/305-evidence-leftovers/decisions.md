# Decisions

- [x] D1 (builder round 1, default): Keep `EXIT_RE` and `session_calls()`'s echoed-exit read, and retire only `EVIDENCE_EXIT_RE`? Going ahead with keeping them unless told otherwise. → settled by the approver: the intent's third Outcome says to keep a reader that something still uses, and `session_calls()` still reads `EXIT_RE` for a call ending in an echoed exit (`plugins/factory/scripts/evidence.py:839-840`). `plan.md` and the comment on `EXIT_RE` both say why it stays.
  - OPTION: keep them — a session that still echoes out of habit is read on its real exit; one regex stays that no prompt asks for
  - OPTION: drop them, and read an echoed call as having no exit — no echoed-exit code is left; a green echoed run becomes a stop and a paid mend
  - OPTION: drop them outright — the least code; `X; echo "exit: $?"` reads exit 0 whatever `X` did, so a red test could pass
  - WHY: the intent keeps a reader something still uses, and its outcome says every other refusal reads as it does today
- [ ] D2 (approver round 3, look): `plugins/factory/scripts/factory.py: _through_links()` and its copy in `scripts/factory_records.py` — the kept behaviour finding is still open, so a correct citation of an in-checkout symlink can be refused when the checkout is reached through a link.
- [ ] D3 (approver round 3, look): reconsider the approach — Change how `_through_links()` matches, not the intent: replace only the leading part of a path that reaches the main checkout and keep the rest as written, instead of resolving the whole path and rebuilding it.
