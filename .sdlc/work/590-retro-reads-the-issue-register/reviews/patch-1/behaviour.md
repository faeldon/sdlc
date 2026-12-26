VERDICT: PASS

The patch does what its report says, and I found nothing to change.

## Notes
- **`checks.md`** has one check, "The docs name the issue register's history". I expect it to pass. It greps `docs/REFERENCE.md` and `AGENTS.md` for fixed phrases. The patch changed only a parenthetical in REFERENCE's drop paragraph. That parenthetical doesn't touch "reads the drops back from their closed GitHub issues" or the `<!-- sdlc:dropped … -->` line. I did not run it.
- **Gate:** `build/round-1.gate.md` records a green, `Scope: round` gate. I did not rerun it.
- **Not run:** nothing I needed was left unrun.

## Evidence
I read the patch diff for `docs/REFERENCE.md`, `scripts/sdlc.py`, `scripts/trackers/github.py` and `tests/test_archive.py`.
- **Tracker side:** `dropped_issues()` now rewrites each comment to `{association, body}`. `association` comes from `authorAssociation` and defaults to `NONE`. The login is dropped.
- **Core side:** `issue_drop()` reads an intent-marker comment only when its `association` is in `register_github.TRUSTED` (`OWNER`, `MEMBER`, `COLLABORATOR`).
- **Shared constant:** `register_github` is already bound in `sdlc.py`, and `TRUSTED` is the constant the other readers use.
- **Callers:** the only caller of `dropped_issues()` is `retro.py`, through the lister, and `issue_drop()` is called only on those results. The comment shape change therefore reaches nobody else.
- **Tests:** I ran `uv run --group dev pytest -q -p no:randomly tests/test_archive.py -k drop`, and 21 passed. That includes the new `test_a_drop_s_reason_is_read_from_a_member_s_comment_alone`.
  - The test seeds a drive-by (`NONE`) comment and a member's comment, both carrying the marker.
  - It asserts that comments reach core as `{association, body}` only.
  - It asserts that the member's reason is the one read.
  - It asserts that with only the drive-by comment the reason is empty.
- **Docs and docstrings:** the docs and both docstrings match the behaviour.
