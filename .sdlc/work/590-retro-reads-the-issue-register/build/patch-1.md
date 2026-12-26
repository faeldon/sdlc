# Patch round 1: `issue_drop()` now reads a drop's reason only from a trusted comment

A dropped change's reason is now read from a comment on its issue only when an owner, member or collaborator wrote it. Anyone else's comment is ignored, even if it copies the marker. The new test was seen to fail with the filter broken, and the full gate passed afterwards with nothing edited after it.

- BUILT: R1: `issue_drop()` reads a reason from a comment only when its author's association is in `register_github.TRUSTED` (`OWNER`, `MEMBER`, `COLLABORATOR`). The tracker's `dropped_issues()` now hands each comment over as `{association, body}` alone, with no login, as `_holder()` already does.

**What changed:**
- `scripts/trackers/github.py`: `dropped_issues()` turns each comment into its association and body, and its docstring says so.
- `scripts/sdlc.py`: `issue_drop()` skips any comment whose association isn't trusted; its docstring says so too.
- `docs/REFERENCE.md`, *A drop makes no commit*: the reason comes from the body, or from a comment only when an owner, member or collaborator wrote it.
- `plan.md`: one line on this patch under the tracker's entry.

**Test added:** `tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone`. It gives a dropped issue two comments carrying the change's `intent.md` marker: a drive-by commenter's (`NONE`) first, then a member's. It checks that:
- each comment reaches core as `association` and `body` only;
- the member's reason is the one read;
- with only the drive-by comment, the reason is empty.

**Seen to fail:**
- It failed first on the comment shape (gh's raw fields, login included), then on the reason (`"Anyone's reason."` was read).
- With the trust check in `issue_drop()` replaced by `True`, it failed on its reason assertion. With the check put back, it passed.

The six existing drop tests, run by name, still pass. The acceptance check in `checks.md` still passes. No decisions raised.

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone tests/test_archive.py::test_a_dropped_change_s_issue_carries_the_drop_line tests/test_retro.py::test_drops_through_a_pull_request_are_read_from_issues tests/test_retro.py::test_an_issue_drop_reaches_every_reader tests/test_retro.py::test_drops_unmeasured_only_when_unread tests/test_retro.py::test_retro_on_issues_reads_once_and_names_nobody tests/test_record_pull_request.py::test_a_reworks_line_may_name_a_kept_drop
$ uv run --group dev ruff check scripts tests
$ uv run --group dev ruff format --check scripts tests
$ uv run --quiet --script scripts/sdlc.py accept 590
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 590
```

Counts: 7 passed (the drop tests by name). The full gate's remote run 51898946227 passed, then both plugin validations passed.
