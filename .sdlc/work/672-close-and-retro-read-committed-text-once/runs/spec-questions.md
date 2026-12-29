
Open questions I answered:
- **How `register_plan()` hands its text over.** It stays inside the file backend: close calls `register_file.plan_text()` on the text it already read whenever `register_of()` returns the file backend. Close already checks which backend it has (`_close_commit()`'s `register is sdlc.register_github`), and `plan_text()` is already a named call of the file backend. `register_file.py` is not edited, and the issues backend and the interface are unchanged (R1, R2).
- **How `test_a_retrospective_repeats_no_kept_read` changes.** `_git_runs` also records stdin, so a batch counts as a repeat only when both its argv and its input repeat. The test keeps its name and its assertion, and gains a control (R11). `_blobs` also asks git only for specs the memo doesn't hold yet, so a retrospective makes no repeat (R6).

Open questions left for you:
- **One change or four.** The spec is one change written as parts A to D, in the order the notes recommend.
  - Four changes: each part becomes its own change's spec as written, reviewed, bisected and re-measured alone, at the cost of four landings.
  - One change: one review of a larger diff across two sensitive files.
- **Pinning close's merge to the commit its refusals read.**
  - The spec takes the other option: the kept reads are keyed by the tip `_step_verify()` reads after the merge. That changes no behaviour and stays inside the intent's constraint.
  - Pinning would add a requirement and a behaviour change: a branch that moved between the checks and the merge is refused at the merge, never merged unchecked. It would also let the reads before the lock be shared.
- **Close's folder: kept reads of `intent.md` and `entries.md` only, or a whole-folder batch.**
  - The spec takes the notes' recommendation: the kept reads only.
  - A whole-folder batch would also cover measure's record, findings and spec reads, and save more, but it brings a bytes-against-text comparison into a sensitive file.

What the design notes propose that the spec doesn't take, and why:
- **Batching `_as_held()`.** It isn't close's path, and the intent's Outcome doesn't name it.
- **Close's repeats before the lock.** Four to six processes a close, and not in the Outcome.
- **Batching `_keys_set()`, `_footprint()` and `hand_spec_counts()`.** They are reads per ref and don't grow with history.
- **`_pr_text()`'s intent read.** It can run where no verify has, so it stays a read by name.
- **Keeping the records' batch under `retro._once()`.** Replaced by keeping each spec in the git memo, for the reasons under Alternatives rejected.

Notes and intent: they don't disagree. The intent leaves open the split into four changes that the notes recommend, and the spec keeps it open.

Nits: the prompt offered none, the intent names none, and none were taken. The Requirements section therefore has no `Nits taken in:` line.

Unread: the research report the notes point to, outside the repo. That is its summary, its test and design appendices, its research and architecture-review documents, its `data/` measurements and the measuring pytest plugin. The figures in the spec are taken from the notes as written.
