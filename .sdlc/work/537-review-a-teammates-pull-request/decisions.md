# Decisions

- [x] D1 (builder round 1, default): Leave `_base_tree()` unshared, though the spec's design has the new module share it? Going ahead unshared unless told otherwise. → settled by the approver: `plan.md` (*Where this departs from the spec's design*) explains leaving `_base_tree()` unshared, since `plugins/factory/scripts/landing.py` holds a copy of it that tests pin. `scripts/pull_review.py:162` builds its own tree the same way, no requirement asks for sharing, and no reviewer in either round objected.
  - OPTION: leave it unshared — the factory's landing code stays untouched; two short pieces of code write out a tree
  - OPTION: share one helper — one place to change; it means editing `landing.py`'s pinned copy too
  - WHY: `tests/test_windows.py` pins `landing.py`'s copy to it, so sharing would change the factory's landing for no gain in behaviour
  - REASON: spec
- [x] D2 (code round 1, default): Should `--post` refuse an approval when auto-merge was turned on after the question was shown? Assuming yes. → settled by the approver: spec R14 requires the question to warn when an approval may merge, which a post made after auto-merge came on would not have done. Security round 1 raised this as important (C4/F6), round 2 verified the refusal in `_moved()` (`scripts/pull_review.py:551`), and the `auto-merge` test case covers it. It only adds a refusal and a re-ask.
  - OPTION: yes, refuse and ask again — no approval merges a pull request without the warning; one more check in `_moved`, and a re-read and re-ask when it fires
  - OPTION: no, keep R19's three checks — matches the spec as written; an approval could merge a pull request the question didn't warn about (the open item in `notes.md`)
  - WHY: the intent treats an approval that can merge as outward-facing, and the check costs little since `_moved` already reads `auto_merge`
  - REASON: spec
