VERDICT: PASS

## Notes

No doc needs an edit. The change makes `_marked()` leave a path alone when it directly follows a mark. The docs describe which paths are written as `<path-to-clone>`, `<home>`, `<tmp>` and `<user>`, and all of that still holds:

- `docs/REFERENCE.md:1530-1532` covers the hand gate's record.
- `plugins/factory/README.md:1323-1324` covers records filed as marks.

Neither says anything about paths that follow a mark. The rule is internal, and `_marked()`'s docstring states it, including that a redirect's `>` still lets the path be marked. Nothing a reader needs is missing from the docs.

No nits.

**Done well:** the rule and its reason are stated once, in `_marked()`'s docstring. No map or reference doc was padded with an internal detail.

**Read:**
- `intent.md`. There is no `spec.md`, `plan.md` or `decisions.md` in the change folder.
- `git status` and `git diff`.
- The head of `build/round-1.gate.md`, which records PASS with `Scope: round`.
- A grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for the marks, "placeholder", "whole path" and `_marked`, plus the passages around the relevant hits.
- `placeholders()` and `_marked()` in `scripts/run_records.py`.

There is no `CLAUDE.md` in `scripts/`, `tests/` or `plugins/factory/`.
