VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** This change only reads data, inside the retrospective. Three kinds of untrusted input reach it:

1. **Register entry text** (`_bug_texts_at()`, the `text` on open bugs). An entry can come from an issue someone else filed. In `_names()` it is only searched. Every pattern built from data goes through `re.escape`: the bug id, the change number and slug, and the finding's own id. The class check is a plain `in` on folded text. The patterns have no nested quantifiers, so a crafted entry can't make the regex run slowly or inject anything. The results are booleans and counts, and they go into the report and the `sdlc:insight` bundles as figures. Bug titles already reached the report before this change, so no new free text flows to a model.
2. **History refs.** `_bug_texts_at()` runs `git show {sha}:<work_rel>/inbox.md`. The `sha` is `rec["sha"]` from `closed_changes()`'s own walk, not text typed in. The call is an argv list run through `_git()`, with no shell.
3. **Host commands.** `retro.evidence`, `retro.indicators` and `retro.test_times` still run only in `_evidence()`, and now inside `git_memo_off()`. A ref the command moves therefore can't be answered from an older read, and the outer memo is emptied when the block exits. The one write in a retro run, `cmd_retro_commit`'s `add`/`commit`, comes after `retro_report()` has returned, so after the memo is closed. It uses `subprocess.run` directly, not `_git()`, so the memo can't serve or hide it either way.

**STRIDE on the memo (`sdlc.py` `git_memo()` / `_git()`):**
- **Tampering (stale reads):** any command class that isn't recognised counts as a `write` and empties the memo. Reads of the working tree or index (`status`, `ls-files`, `:<path>`) always run fresh.
- **Threads:** the board's server runs on worker threads. Those threads neither read from nor write to the memo (`_main_thread()`), so no data is shared between requests.
- **Disclosure:** the memo lives only in this process's memory for one call. It is set back to `None` in a `finally`, so it is cleared on an exception too, and nothing is written to disk, as the constraint in `intent.md` requires.
- **Spoofing, repudiation, denial of service, elevation of privilege:** nothing in this change touches them. There are no new dependencies, no network calls, no secrets, and no destructive operations.

**Landing resolution.** The landing (`build/land-1.md`) merged the conflicts in `retro.py`, `test_bugs.py` and `test_retro.py` by keeping both sides. That adds no surface beyond what each side adds alone.

**Low / Info:**
- `_GIT_MEMO` is one global per process. A future caller that opens `git_memo()` around code that writes through raw `subprocess.run` would be served stale reads. Today the only callers are the three retro entry points, and their one write happens after the memo closes, so this is not exploitable. The docstring already limits the memo to those callers.

**What I checked:** I read the full diff `76adf4c6...HEAD` for `scripts/`, `skills/` and `docs/`, along with `intent.md`, `decisions.md`, `build/land-1.md` and the landing gate's record. The gate `./check.sh` passed (exit 0, 485 s). I also checked every `subprocess`/`_sh` call site in `retro.py` against where the memo is open. I ran no tests myself.
