The KEPT change and the nit are both in, and the tests they touch pass on the final code. I didn't run the full suite, or rerun the adoption and archive tests this round.

## KEPT change

**C1, a fixup that replaces the work folder's parent.** Close now refuses a fixup when either path contains the other, whatever the case. The test is a small new function, `_overlaps()`, in `scripts/closing.py`. The refusal reads `<sha> changes .SDLC, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request`. `.sdlc/config.toml` and names like `.sdlc/workshop.md` can still be folded.

- **Test:** `test_a_fixup_under_the_work_folder_is_refused` has the `.SDLC` symlink case, alone and with a later commit taking it back. It answers yes with the question's own key, then checks that the ignored `.sdlc/reports/notes.md` is still there.
- **Red before the fix:** I reproduced the loss the reviewer reported. The test failed on `the fold deleted a file no commit holds`, and the taken-back case was folded with exit 0. The other ten cases failed only on the new wording.

## Nit

**A trailer forged through the email.** `test_an_author_s_name_forges_no_trailer` now has an author whose email holds U+2028 and an `Sdlc-Landed:` line. With the email collapse taken out, it went red: the commit read back `by=autopilot` where `by=person` was true. The collapse is back in.

## Also changed

- **Docs:** `docs/REFERENCE.md`, `skills/close/pull-request.md` and `AGENTS.md` now say that replacing the folder is refused too. A search finds the old wording nowhere else.
- **`plan.md`:** it names `_overlaps()` and the symlink case.
- **Test helper:** `_fixup()` can now commit a symlink.

## Test counts

- pull request and proposal tests: 209 passed, 1 skipped
- modules, skills, Windows, docs and defaults tests: 1216 passed

**Not covered:** the comparison ignores case and nothing else. A filesystem that treats other spellings as the same folder could still be fooled, such as older Mac HFS+ volumes, which ignore zero-width characters. I haven't tested that.

There is no `notes.md`, and I raised no decisions. The two steps for a person still stand:

- PERSON: on a scratch GitHub repo, push a commit to a waiting pull request from a second account and check that close folds and credits it, the maintainer
- PERSON: run the close skill's cases with `sdlc.py run-cases` (paid) and check they pass, the maintainer

## Evidence

```
$ uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q
$ uv run --group dev pytest tests/test_modules.py tests/test_skills.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_defaults.py -q
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 533
$ ! git grep -n -e "or touched .\.sdlc/work/" -e "takes nothing under" -e "a merge or anything under" -- docs skills README.md AGENTS.md scripts
```
