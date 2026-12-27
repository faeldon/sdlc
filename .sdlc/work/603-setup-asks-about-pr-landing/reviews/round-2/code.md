VERDICT: PASS

The rework made the kept change. `docs/REFERENCE.md` lines 1049-1053 now say `status` names the record when `drift` finds something setup would draft. They also cover a repo tracked on GitHub with `[git] land` unset, where the landing question is still unasked. The next sentence now reads "with the landing question answered or the repo tracked locally, there is no nudge". That matches `setup_nudge()` and `complete`, which both fire on `land_unchosen()`.

## Notes
- Last round's nit on `_requires_pr` no longer applies, so I'm not raising it again. `_read` (`scripts/trackers/github.py:334-347`) returns `None` for every non-zero `gh` exit, timeout, `OSError` and non-JSON output. A `None` there can't be read as "reviews required". I read `_read` itself this time.
- Done well: the new REFERENCE.md passage cross-references *Landing through a pull request*, To switch. The `[git] land` config comment, the update paragraph and the readiness paragraph now agree with each other.
- I ran no tests or commands beyond reading the diff and the `_read` and `_requires_pr` code. The gate's record covers the suite.
