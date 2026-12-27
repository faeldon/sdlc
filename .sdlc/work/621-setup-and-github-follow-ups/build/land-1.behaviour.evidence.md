# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ab4a734-dfef-404c-8b22-8a36b3807faa
Task: land-review

### Call 1

Command:
    ls .sdlc/work/621-setup-and-github-follow-ups .sdlc/work/621-setup-and-github-follow-ups/build; git diff 4255dd4ae91e1cdc60df41c2210a989c31b1f73a...HEAD --stat | tail -30; cat .sdlc/work/621-setup-and-github-follow-ups/intent.md
Exit: 0
Output:
    ## Approach

    **2026-12-27-3.** In `_authors()`, follow GitHub's paging (`page=<n>`, or the `Link` header's
    `next` through `gh api --paginate` read page by page) up to `LAND_PAGES` pages, stopping as soon as
    `enough` distinct authors are seen or a page comes back short of `LAND_PAGE` (the window has
    ended). `capped` is true only when it stopped at the cap on a full page with fewer than `enough`
    authors. `land_facts()` takes `enough: int = 2` and passes it on; `closing._land_facts()` passes
    `LAND_TEAM`. Update the docstrings, CONTRIBUTING.md's interface line and `land_advice()`'s
    "full page" wording.

    **2026-12-27-5.** In `skills/setup/drafts.md`'s Step 2, ask for the base branch when
    `git.base_source` is `unset` or starts with `refused: `, saying the refusal's reason first; Step
    3's `[git] base` line already writes the answer. Check `cmd_readiness()` reports a refused base as
    `missing` (add it if not), and pin both with tests.

    **2026-12-26-50.** In `post_verdict()`, `there()` compares `verdicts(home).get(number)` with this
    call's `verdict`, `ref` and `why`; in `post_notes()`, it compares the entry's notes as
    `view()` parses them with this call's text, keeping whatever the notes reader can give (the text,
    or its digest if the reader keeps only that). Add the stop-and-rerun tests.

### Call 2

Command:
    cat .sdlc/work/621-setup-and-github-follow-ups/build/round-2.gate.md | head -20; git diff 4255dd4ae91e1cdc60df41c2210a989c31b1f73a...HEAD -- scripts skills docs tests/conftest.py | head -400; ls .sdlc/work/621-setup-and-github-follow-ups/checks.md
Exit: 1
Output:
             done(1)
         done(out=json.dumps({"name": args[1].rsplit("/", 1)[1], "protected": branch == "protected"}))
     if args[0] == "api" and "/commits?" in args[1]:
    -    # ... and its commits, newest first, a page at most; `empty` as GitHub answers an empty repo.
    +    # ... and its commits, newest first, the `page` asked for (the first unless named), a page
    +    # at most; `empty` as GitHub answers an empty repo.
         commits = land.get("commits", [])
         if commits in ("empty", "fail"):
             words = "Git Repository is empty. (HTTP 409)" if commits == "empty" else "boom (HTTP 500)"
    @@ -604,7 +605,8 @@ if args[0] == "api" and "/commits?" in args[1]:
         query = dict(q.split("=", 1) for q in args[1].partition("?")[2].split("&") if "=" in q)
         rows = [{"sha": f"{k:040x}", "author": {"login": c["login"]} if c.get("login") else None,
                  "commit": {"author": {"email": c.get("email", "")}}} for k, c in enumerate(commits)]
    -    done(out=json.dumps(rows[: int(query.get("per_page", 30))]))
    +    size, page = int(query.get("per_page", 30)), int(query.get("page", 1))
    +    done(out=json.dumps(rows[(page - 1) * size : page * size]))
     if args[0] == "api":
         # Lists from the state, as the `--jq` the tracker passes would leave them.
         for kind in ("milestones", "assignees"):
    ls: .sdlc/work/621-setup-and-github-follow-ups/checks.md: No such file or directory

### Call 3

Command:
    git diff 4255dd4ae91e1cdc60df41c2210a989c31b1f73a...HEAD -- scripts/sdlc.py; uv run --group dev pytest -q -n 2 tests/test_readiness.py tests/test_register_github.py tests/test_pull_request.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    +    # base set to a branch this clone lacks is no question setup asks, so it says so and stops
    +    # nothing.
    +    base, source = cfg["git"]["base"], cfg["git"]["base_source"]
    +    if ignored is None:
    +        item("git.base", "n/a", "not a git repo")
    +    elif not base:
    +        item("git.base", "missing", trunk_refusal(home, base, source), required=True)
    +    else:
    +        item("git.base", "ok", trunk_refusal(home, base, source) or f"{base} ({source})")
         for key in ("process", "review", "policy"):
             rel = cfg["docs"][key]
             found = doc_path(root, key, rel) if rel else None
    ........................................................................ [ 44%]
    ........................................................................ [ 55%]
    ........................................................................ [ 66%]
    ...............................................s........................ [ 77%]
    ........................................................................ [ 88%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    652 passed, 1 skipped in 180.58s (0:03:00)

