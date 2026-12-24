VERDICT: PASS

## Notes

**End-to-end path.** The intent is Tier 1 and names no command, so I ran the closest ones against the rebased tree.

- **`defused()`:** all six shapes in the Outcome come back with the reference in backticks. "the fix - #12", `[the bug](#12)`, an already-quoted reference and "see #12" come back unchanged.
- **Board links:** I ran the real `sdlc.py board` server on scratch repos, with a fake `ssh` and a `gh` that always fails.
  - The `gh-work` alias and plain `github.com` remotes both link `https://github.com/o/r/issues/2`.
  - The GitLab alias has no link.
  - Over three polls, `ssh -G` ran once for each alias and not at all for `github.com`.
  - Each scratch repo's `git status` stayed clean.
- **Speed:** long inputs of list markers, brackets, links and entities each took under 10 ms.
- **Tests:** the 150 named tests passed, including the module-cache test that failed on the build gate's first attempt.
- **Gate:** the only gate record I found is `build/round-1.gate.md`. It is green on attempt 2 with `Scope: round`, and it predates this rebase.
- **Worktree:** the only changes `git status` shows are under the change's `runs/` folder. I edited none of them.
- **Not tried:** I did not check that the new tests fail without the change, and nothing was sent to GitHub.

**checks.md.** The change folder has none, so there is no check to predict.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does tests/test_board.py::test_a_change_s_issue_link_is_built_from_the_remote_only_when_github_numbers_it tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is tests/test_pull_request.py::test_no_closing_pair_survives_defusing tests/test_land.py::test_every_module_cache_is_reset_or_named
$ python3 <tmp>/tmp.80s6IxHtqc/e2e.py "$PWD"
$ PYTHONDONTWRITEBYTECODE=1 python3 - <<'EOF'
import importlib.util, time
spec = importlib.util.spec_from_file_location("gh_tracker", "scripts/trackers/github.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
d = m.Tracker.defused
for text in ["Fixes:\n- #12", "Fixes:\n+ #12", "Fixes:\n1. #12", "Fixes:\n1) #12", "fixes&nbsp;#12",
             "fixes [the bug](https://github.com/o/r/issues/12)", "the fix - #12", "fixes [the bug](#12)", "fixes `#12`", "see #12"]:
    print(repr(text), "->", repr(d(text)))
for name, text in [("markers", "fix" + "\n- - " * 5000 + "x"), ("stars", "fix:\n" + "* " * 5000 + "x"),
                   ("brackets", "fix " + "[" * 5000), ("links", "fix " + "[a](http://x) " * 2000),
                   ("entities", "fix" + "&nbsp;" * 5000 + "x")]:
    t = time.perf_counter(); d(text); print(name, round(time.perf_counter() - t, 3))
EOF
```
