
**Nits:**

- Took 2026-12-31-51 (cost S, path `skills/setup/drafts.md`, which the design edits) as R8.
- Took 2026-12-31-52 (cost S, the same path) as R2, R5, R6 and R7.
- No other nit was offered.

**Open questions resolved:**

- *Does `allow-auto-merge` take the approved repo's name and refuse another, or is showing it enough?* It takes the name, as the intent recommends, and the code supports this. `scripts/trackers/github.py`'s `_allows()` comment and `allow_auto_merge()`'s PATCH both leave `{owner}/{repo}` for `gh` to fill at each call, so showing the name alone can't bind the write (R4 to R6).
- *Where does the name come from?* From the same GraphQL query that reads the settings (`nameWithOwner`), so the name and the off reading come from one call (R1).

**Left for the person:**

- *With no commit approved, is auto-merge still turned on?* The spec takes the intent's recommendation: yes, whenever the chosen yes carried the clause (R8). The other answer would mean Step 5 skips `allow-auto-merge` when `--check` refused, and Step 6 sends the person to the settings page. The yes would still have named the change, so the question's wording would have to change too, to drop the clause when there's no commit.
- *Is the case-insensitive name match right?* GitHub treats `Owner/Name` and `owner/name` as the same repo, and `_remote_of()` compares names that way. An exact match would refuse a name typed in another case, which setup never does, since it passes the script's own string.

**Design notes:** none were named in the prompt, so none were read.
