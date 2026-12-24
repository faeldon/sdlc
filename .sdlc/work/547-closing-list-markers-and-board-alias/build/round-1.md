Both nits are fixed, uncommitted in the worktree, and the tests I ran by name pass. My last lint run never started because the machine had no free slot, so the gate has to confirm lint.

**Slices**

1. **Closing keywords** (`scripts/trackers/github.py`):
   - `CLOSING_PAIR_RE` now also allows a list marker at a line start, an HTML entity, or a link's `[text](` before a URL, between the keyword and the reference.
   - `defused()` repeats until nothing changes. `fixes [#12](<issue URL>)` holds two references, and one pass would quote only the first.
2. **Board issue links**:
   - The tracker has a new `issues_url(url)`, which shares its URL and SSH alias reading with `_remote_of()`.
   - The board's `_issue_base()` calls it, and `GITHUB_RE` is gone.
   - The answer is kept in memory per URL, because the page polls every 2 seconds and an alias means running `ssh -G`.
   - `docs/CONTRIBUTING.md` (*Writing a tracker*) and `docs/REFERENCE.md` (*Trackers*) say so.

**Tests, and what I broke to prove them**

- **Outcome 1:** `test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused` has 13 cases, including the six shapes in the intent. With the three new alternatives removed from the pattern, 12 went red on their assertions. The `*` marker case was already covered and stayed green. Seven new cases in `test_prose_with_no_pair_is_sent_as_it_is` pin text that must stay unchanged.
- **Outcome 2:** `test_the_issue_link_reads_the_remote_as_the_tracker_does` runs eight remotes against a fake `ssh`. With the alias reading removed, both alias links came back `None` and went red.
- **Outcome 3:** the same test reads the fake's log and expects only `ssh -G <host>`, once per remote. With the memory removed, four cases went red on a second call. I didn't touch the board's routes or its `127.0.0.1` binding.
- **Changed test:** the existing issue-link test now sets `archive.target = "github"` in the config instead of faking `ids_mode`, since the link now comes from the tracker.

**Runs:** 149 passed in the named tests. The board, pull-review, module, Windows and nothing-local test files gave 1326 passed and 87 skipped. I didn't run the whole suite. Ruff's check and format were clean once the code was written, before I broke and restored lines for the proofs.

**Behaviour changes to know about**

- A remote on a host such as `notgithub.com` used to link to GitHub's `o/r`, and now has no link.
- A changed `~/.ssh/config` shows on the board only after it restarts.

**Plan and notes:** I wrote a short `plan.md`, as your prompt asked, although the change is Tier 1. `notes.md` has one unticked line: a task list box (`Fixes:\n- [ ] #12`) is still sent unquoted, because the intent names list markers alone.

- DECISION: [default: spec] Does the board reach the tracker for the alias rule, or does the rule move to core? Going ahead with the tracker unless told otherwise.
  - OPTION: through the tracker — one copy of the rule, reached as 536 does for pull requests; the board loads a tracker for a link, which `ids_mode()` already does
  - OPTION: move the rule to core — no tracker needed for a link; core would then hold GitHub's host names
  - WHY: what is GitHub's stays in the GitHub tracker, and links show only where that tracker numbers changes
- DECISION: [default: spec] Does the person's throwaway-repo check gain these shapes? Going ahead without adding them unless told otherwise.
  - OPTION: leave it — the check is only in 532's closed spec, and the tests cover each shape; GitHub's own reading of them stays untried
  - OPTION: write the check into `docs/CONTRIBUTING.md` with these shapes — it lasts and can be repeated; it adds a manual step to maintain
  - WHY: no living document holds the check, and the pattern quotes these shapes whether or not GitHub would act on them

## Evidence

```
$ uv run --group dev pytest -q tests/test_pull_request.py tests/test_board.py -k "marker_an_entity or survives_defusing or no_pair or issue_link"
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_pull_review.py tests/test_board.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py
$ ! git grep -n "GITHUB_RE" -- scripts tests docs AGENTS.md README.md plugins
```

The gate's one failure is fixed. `test_every_module_cache_is_reset_or_named` failed because the board's new in-memory cache, `_ISSUES`, wasn't registered with the test harness. That harness must empty every module-level cache before each in-process call. The rest of that run was 8067 passed and 108 skipped.

- **Fix:** I added `("board", "_ISSUES")` to `RESET` in `tests/in_process.py`, beside the board's other caches. I chose that over an exemption because a fresh process does start with this cache empty. No plugin code changed.
- **Broken run:** the red gate is the proof here. The test failed on its assertion with the entry missing, and passes with it.
- **Tests run:** that test and the board's nine issue-link tests, 10 passed. I didn't run the whole suite again.
- **`plan.md`:** it now lists `tests/in_process.py`. `notes.md` is unchanged, with its one unticked line about task list boxes.

There are no new decisions; the two defaults from my first report stand.

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_board.py -k "module_cache or issue_link"
```
