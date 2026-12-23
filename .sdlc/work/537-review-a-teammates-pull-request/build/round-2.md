All eight kept changes and the three nits are made, and the work is still uncommitted. `tests/test_pull_review.py` passes with 128 tests, up from 83. I left the whole suite to the gate this round.

## Kept changes
For each one I broke the code afterwards, saw the named test fail, and put the code back.

- **C1, stale doc lines:** a stale entry now carries the doc, line number and path, never the line's text. `agents/docs.md` says so. With the text kept, `test_the_docs_reviewer_is_told_what_to_read` failed.
- **C2, `Where:` shapes:** ranges, and backticks around the path or the whole place, are now read. A range becomes a comment on its first line that the diff holds, and the comment says the full range. Without each part, `test_a_finding_goes_on_its_line_or_under_its_path` or `test_a_finding_past_the_range_s_first_line_is_on_the_first_the_diff_holds` failed.
- **C3 and C5, refusals that say the mend:**
  - Each refusal you listed now says what to write instead. The stray-line and unknown-heading ones name the accepted headings, and the stray-line one also names the reviewer lines.
  - An unclosed code block and a repeated section now have tests.
  - `[Nit]`, `**Where:**`, `**Fresh review:** ran` and bulleted reviewer lines are accepted.
  - With the wording or the checks removed, `test_a_refused_draft_is_told_its_mend` failed. Without the lenient reading, `test_a_draft_is_read_in_the_shapes_a_session_writes` failed.
- **C4, what moved before the post:** `--post` now also refuses when the base branch changed, or when auto-merge came on since the reading. Auto-merge turned off since then doesn't stop it. Without each check, `test_a_pull_request_that_moved_is_refused` failed. Refusing on any auto-merge change made `test_auto_merge_turned_off_since_stops_nothing` fail.
- **C6, remote URL forms:** SSH, `ssh://` and HTTPS are tested with and without `.git`, along with `o/r2` and `notgithub.com`. The code already handled them. Three breaks of the pattern each failed `test_the_remote_is_known_in_every_form_people_have`.
- **C7, draft pull requests:** `test_a_draft_pull_request_is_read_and_said_to_be_one` is new, and failed with `is_draft` fixed at false.
- **C8, tracker methods:** `docs/CONTRIBUTING.md` now lists `upstream_unavailable()` and `login()`. I also added both to `REVIEW_NEEDS`, so a tracker without them is refused rather than crashing. Without that, `test_a_tracker_short_of_any_method_it_calls_is_refused` failed on the crash itself.

## Nits
- **Case folding:** names are compared with `.casefold()`. With `.lower()`, `test_the_head_s_files_are_inert` failed on `AGENTſ.md`.
- **`writes()`:** it now counts every way `gh api` takes a method or a field. A comment sent with `-f` beside the review made `test_a_yes_posts_what_was_shown_and_nothing_else` fail.
- **Uncommitted `land = "pr"`:** there is a new `land-uncommitted` case, which failed when `land` was read from the working tree.

## Docs, `plan.md` and `notes.md`
- The skill, `docs/REFERENCE.md` and the module's docstring name the two new refusals.
- `plan.md` lists what now goes beyond the spec: the two refusals, the ranges, and stale lines told by number.
- In `notes.md`, the auto-merge item is gone because it is built. A new open item says a remote using an SSH host alias (`git@github-work:o/r.git`) is refused. That comes from reading the pattern; I haven't tried it.

- BUILT: D2: `--post` refuses when auto-merge was turned on after the pull request was read, and says to read it again and ask again. It refuses under every verdict, not only an approval, because the question shown was no longer true.

## Evidence

```
$ uv run --quiet --group dev pytest -q -n 1 tests/test_pull_review.py
$ uv run --quiet --group dev pytest -q -n 1 tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_windows.py tests/test_nothing_local.py
$ uv run --quiet --group dev ruff check .
$ uv run --quiet --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 537
$ ! git grep -n "needs three more" -- docs
```
