VERDICT: PASS

- FINDING: the factory's slot gate refused five shell calls with exit 75, each after about 303 s, including a bare `python3 -c "print('shell ok')"`. Calls worked afterwards, but a reviewer on this machine can lose about 25 minutes to the queue.

## Notes

**End-to-end path.** The intent is Tier 1 and names no command, so I ran the closest ones: `defused()` on the listed shapes, and the real `sdlc.py board` server on a scratch repo with a fake `ssh`.

- **`defused()`:** all six shapes in the Outcome now match their reference (`#12`, or the issue URL). The "see #12", `[the bug](#12)`, already-quoted and "the fix - #12" texts came back unchanged.
- **Board links:** the `gh-work` alias and plain `github.com` remotes both linked `https://github.com/o/r/issues/2`, and the GitLab alias had no link. `ssh -G` ran once per alias over three polls and not at all for `github.com`. The scratch repo's `git status` stayed clean.
- **Speed:** long inputs of list markers, brackets, links and entities each finished in under 10 ms.
- **Tests:** the named tests for the change passed, 149 of them. The gate record `build/round-1.gate.md` is green on attempt 2 (scope: round).
- **Not tried:** I did not check that the new tests fail without the change, and nothing was sent to GitHub.

**checks.md.** The change folder has none, so there is no check to predict.

## Evidence

```
$ PYTHONDONTWRITEBYTECODE=1 python3 - <<'EOF'
import importlib.util
spec = importlib.util.spec_from_file_location("gh_tracker", "scripts/trackers/github.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
for text in ["Fixes:\n- #12", "Fixes:\n+ #12", "Fixes:\n1. #12", "Fixes:\n1) #12", "fixes&nbsp;#12",
             "fixes [the bug](https://github.com/o/r/issues/12)"]:
    print(repr(text), [x.group(2) for x in m.CLOSING_PAIR_RE.finditer(text)])
EOF
$ python3 <tmp>/tmp.WQZNhKIq2d/e2e.py "$PWD"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does tests/test_board.py::test_a_change_s_issue_link_is_built_from_the_remote_only_when_github_numbers_it tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is tests/test_pull_request.py::test_no_closing_pair_survives_defusing
$ PYTHONDONTWRITEBYTECODE=1 python3 - <<'EOF'
import importlib.util, time
spec = importlib.util.spec_from_file_location("gh_tracker", "scripts/trackers/github.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
d = m.Tracker.defused
for name, text in [("markers", "fix" + "\n- - " * 5000 + "x"), ("stars", "fix:\n" + "* " * 5000 + "x"),
                   ("brackets", "fix " + "[" * 5000), ("links", "fix " + "[a](http://x) " * 2000),
                   ("entities", "fix" + "&nbsp;" * 5000 + "x")]:
    t = time.perf_counter(); d(text); print(name, round(time.perf_counter() - t, 3))
for text in ["the fix - #12", "fixes [the bug](#12)", "fixes `#12`", "see #12", "Fixes:\n- see #12"]:
    print(repr(text), "->", repr(d(text)))
EOF
```
