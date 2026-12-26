VERDICT: PASS

## Notes

**Trust boundaries the change touches**

1. **GitHub issue comments into retro.** `register_history()` feeds `history_of()`, and so the retro JSON, the report and the insight agents. On a public repo anyone can comment.
   - Spoofing a member: `history_of()` drops every comment whose `association` isn't in `TRUSTED` before it reads any mark, verdicts included. A stranger can't add a filing, a retirement or a triage verdict. `test_history_counts_members_alone` passes; I ran it.
   - Tampering through the why line: a retirement counts only if its word is in `RETIRE_REASONS[kind]`.
   - Information disclosure: the tracker returns `author`, but `history_of()` never copies it, so no login reaches the JSON or the report.
2. **Closed `stage: dropped` issues into retro**, through `dropped_issues()` and `issue_drop()`.
   - What gates them: both labels, `stateReason == NOT_PLANNED`, a first line that matches `DIR_RE`, and no `Drop` commit for that change.
   - Values from the drop line are checked again on read: `reached` against `REACHED`, `proposed` against `^I\d+$`. Nothing from the issue is used as a path or a git ref, or put into a shell.
3. **Writes.** GitHub is only read:
   - `dropped_issues()` runs `gh issue list`, and `register_history()` runs `gh api --paginate` with no `--method`. Every `gh` argument is its own argv entry, with no shell.
   - `since` comes from git commit times and goes through `quote(..., safe=':-')`, so a `+` offset or an `&` can't change the query.
   - `drop_line()` checks `dropped_at` against `REACHED` and keeps only `I<n>` ids, so it can't write `-->` or anything else into the issue body.
   - The `Sdlc-Seeds:` trailer holds ids from `next_entry_ids()` or a rename, so no newline can inject a trailer.
4. **Offline paths.** A file register that lands locally makes no `gh` call (`test_a_file_register_s_retro_calls_no_gh` passes; I ran it). `next` and `vet` stay offline: `retired` is optional and `dropped_changes()` hasn't changed.

**Low**
- `scripts/sdlc.py` `issue_drop()` reads a drop's reason from any comment that starts with `<!-- sdlc:<name>:intent.md -->`, whoever wrote it. That reason, and the title, go into the retro JSON's `dropped` list, which the insight agents read.
  - **Exploit:** a stranger comments on a closed dropped issue. It only works when neither the body nor the earlier, real overflow comment holds a `Dropped` paragraph. Comments come in time order, so a real reason always wins, and the most a stranger gets is model-visible text in a report a person reviews.
  - **Fix:** keep only comments whose `authorAssociation` is in `register_github.TRUSTED`. The `comments` field `gh` already returns carries it. This is the spec's own rule ("Issue text is untrusted. Only a member's comment counts").
- `trackers/github.py` `register_history(None)` reads every comment in the repo. That happens when there is no earlier retrospective and the register has been on issues from the start. On a large repo that is many pages against the 5,000 requests an hour limit. It isn't exploitable and it's the person's own command, but a cap or a note in the report would help.

**Info**
- `dropped_issues()` relies on the labels as the gate. Only someone with triage access can add a label, but an issue form can apply labels for any author, and an author can close their own issue as not planned. So a host whose issue form applies both `sdlc` and `stage: dropped` could have a stranger's issue counted as a drop. That is unlikely, and the harm is a wrong count.
- `_gh()` sets no timeout. That was already true before this change and the new reads use it the same way, so this is not this change's to fix.

- NIT: scripts/sdlc.py:9512: `issue_drop()` takes an overflow `intent.md` comment from any author; keep only `authorAssociation` in `TRUSTED`, as `history_of()` and `view()` do {robustness S med}

**Done well:** one place reads the history; a failed read is null with its reason, never 0; `json_arrays` raises on a page that isn't a list; and the tests cover a stranger's marks and the offline file path.

**What I checked and ran:** I read the intent, the spec, the gate record (PASS, `Scope: round`) and the diffs of `trackers/github.py`, `register_github.py`, `closing.py`, `sdlc.py` and `retro.py`. I traced where `TRUSTED` is checked and where a drop's `reason` ends up. I ran two named tests, `test_history_counts_members_alone` and `test_a_file_register_s_retro_calls_no_gh`, and both pass.
