`defused()` now puts backticks around a reference that follows a closing keyword and a task-list box. For example, `Fixes:\n- [ ] #12` becomes ``Fixes:\n- [ ] `#12` ``.

The prompt called this Tier 2, but `intent.md` says `tier: 1` and there is no `spec.md`. I built to the intent's Approach and wrote no `plan.md`, since the change touches only two files.

## What was built
One slice, in `scripts/trackers/github.py`. `LIST_MARKERS` now accepts an optional box (`[ ]`, `[x]` or `[X]`) after each marker, and the comment above it says so.

**`*` marker:** it is accepted in `LIST_MARKERS` only when a box follows. A plain `*` was already covered as a markdown mark, and naming it twice would let long runs of `*` match in many ways, slowly. I timed runs of up to 2,000 markers, and the time grew in step with the length (about 3 ms at most).

## Tests added
All are in `tests/test_pull_request.py`:
- **Quoted, and a second pass adds nothing:** 11 marker forms, each with the 3 boxes and the 4 reference forms. There is also a quoted block with CRLF line endings, a box before a link, and `[x](url)`, which is still read as a link.
- **Left alone:** `see\n- [ ] #12`, `Fix:\n- [ ] see #12`, `Fix:\n- [y] #12` and `the fix [ ] #12`.

Before the code changed, 134 of the new cases failed on their assertions. The final run of the quoting tests is 279 passed. I did not run the whole suite.

## Proof the tests can fail
I made the last three breaks together, and different cases caught each. All are reverted.
- **Box after a marker:** without box support (the original code), `test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused` failed for every marker, box and reference form.
- **Box after `*`:** with that branch removed, the same test failed on its `*`, `> *` and indented `*` cases.
- **Only a real box counts:** with any character allowed in the box, `test_prose_with_no_pair_is_sent_as_it_is` failed on `Fix:\n- [y] #12`.
- **No keyword, no change:** with `see` treated as a keyword, the same test failed on `see\n- [ ] #12`.

## Docs and notes
- No doc lists what may stand between the keyword and the reference, so none needed changing. `docs/REFERENCE.md` describes the quoting only in general terms, and that is still true.
- Nit 2026-12-24-14 is on the intent's `Nits taken in:` line, so the landing retires it. I left the register alone.
- Nothing is left over for `notes.md`, and there are no decisions to raise.

## Evidence

```
$ uv run --group dev pytest tests/test_pull_request.py -q -k "defused or defusing or sent_as_it_is"
$ uv run --group dev ruff check scripts/trackers/github.py tests/test_pull_request.py && uv run --group dev ruff format --check scripts/trackers/github.py tests/test_pull_request.py
$ git grep -n -i "list marker\|list's marker\|closing keyword" -- README.md docs plugins/factory/README.md scripts
```
