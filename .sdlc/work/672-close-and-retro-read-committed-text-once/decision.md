DECISION: READY

**Why:** All four parts (A–D) are built for R1–R19, and each requirement has a test. The builder broke each one and watched its test go red. The round-1 gate is green (`./check.sh --round --remote`). All five reviewers returned PASS with only low nits and no open Critical or High finding. The change only rearranges git reads in close and the retrospective, and the `Close` commit is byte-identical (R19).

**Open items:**
- None blocking. These nits from the reviewers are on `findings.md`, and none of them changes behaviour:
  - code: fold `_read_by_name` into `_kept`.
  - code: add a one-line docstring note on `_batch`'s non-zero-exit case.
  - test: one test for a tree or newline spec going through `_git show`.
  - docs: no edit needed.
- Security's low performance note: `_review_at()` now batches about 19 blobs outside a memo to get `findings.md`. Inside `retro()` the memo absorbs this.

**Decisions to confirm:**
- SETTLED: D1: R17's parameters need the three test stand-ins to take the kept text, and the 3-argument stand-ins would otherwise break `_step_measure`. No assertion changed, and the test and code reviewers found every requirement still tested.
- SETTLED: D2: leaving `NEVER_RAN` out of `RECORD_NAMES` keeps 490's pinned rule that only `run_records.py` names it. `GIT_PER_CHANGE` at the measured 16 is still far below the old 42, and the gate is green on it.
- SETTLED: D3: R13 requires a body holding `\x1e` to read correctly. NUL framing keyed by full id meets that with the same one process, and the security review confirmed a commit body can't hold NUL. The code and test reviews found the walk equal to the per-change reading.

**What the person should see at the landing:**
- SHOWN: `scripts/closing.py` is a sensitive path, and `_step_delete_branch()` is a destructive operation. It now deletes only refs that exact-match both a `for-each-ref` listing and the named set. Security found it narrower than before, with the same order and the same report keys.
- SHOWN: `_step_verify()` now reads `intent.md` and `entries.md` once, at the branch tip's full id after the merge (`closing.py`, R17). Security found this ties the `Close` commit's register edits more tightly to what was read.
- SHOWN: the tests need `cat-file` allowed in `test_retro_hosts.py`'s read verbs. `read_host()` now uses `cat-file --batch` on other host repos, and security found it runs no textconv, filter or hook.

**A check only the person runs:**
- PERSON: Re-measure `TRAIN_GIT_BOUND` (547) in `tests/test_train.py` under the measuring pytest plugin kept outside the repo. This is the spec's Verification re-measure, which the builder did not do. The person runs it.

**For the person at ship:**
- Start with `scripts/sdlc.py`: `_blobs` and `_batch`.
- Then `closing.py`: `_kept`, `_step_verify` and `_step_delete_branch`.
- Then `retro.py`: `_records_at`, `_release_of` and the walk in `closed_changes`.
- No published interface is touched. The spec adds none, and `run_records.py` is unchanged.

- IMPACT: none — an internal reduction in git processes. No flag, key, path, trailer or output changed, and the `Close` commit is byte-identical.

**Undone items:** `notes.md` does not exist for this change, so there are no `- [ ]` items and no UNDONE lines.
