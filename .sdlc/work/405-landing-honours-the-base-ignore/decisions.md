# Decisions

- [x] D1 (builder round 1, finding): The "changed since its last review" signal (`land_unreviewed()`, through `_tree_hashes()`) still counts an untracked file the base ignores. Gate output written before the commit therefore takes an `auto` landing away, and a change landed again after an ejection, still carrying that output, goes to the person. This change's intent covers only the untracked and dirty checks, so the new test lands as the person; it's in `notes.md`. → decided: seen
- [x] D2 (behaviour round 1, finding): The change touches `factory.py` as well as `landing.py`. It adds `ls-tree` to `_GIT_KEPT` and `check-ignore` to `_GIT_PASSED`. The intent's Affected list doesn't name `factory.py`, but the edit is small and the new code needs it. → decided: seen
