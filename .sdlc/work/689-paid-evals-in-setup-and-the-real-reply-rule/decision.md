DECISION: READY

**Why:** The three parts are built. They are the `cases` hint in `readiness`, setup's slow-gate line, and the FEATURES and REFERENCE pointers. The narrowed real-reply rule is in both reviewers' files and in `.sdlc/REVIEW.md`. Both reviewers returned PASS with only style nits, and the gate record is green. `guide/` and `defaults/` are untouched, and `complete` is unchanged. There is no `decisions.md` and no open finding of any severity.

**Open items**
- Nit from the code reviewer and the docs reviewer: `docs/REFERENCE.md:1036-1038` is unevenly wrapped. Rewrap it if convenient. The wrap is cosmetic, but it is the reason check 2 below is fragile.
- Nit from the code reviewer: `tests/test_skills.py:1712`, where the `split("- **")[0]` slice depends on another bold bullet following. Low value.

**Decisions to confirm:** none. There are no blocking decisions and no open defaults.

**Acceptance checks that could fail once a train stacks this change**

Neither check needs to compare against `"$SDLC_BASE"`. Each proves an edit the change adds, so a base comparison would only add a way to fail. Only the second needs a rewrite.

- **"The feature map has an entry for the skills' cases":** leave it as it is. It is anchored on the start of one map line, `^- \*\*`skills. cases`\*\*: `. It matches a term at the head of a line, not a phrase, so a rewrap of the entry's text can't fail it. The warning doesn't really apply to it.
- **"The slow gate's paragraph points to `[cases]`":** rewrite it before landing. It already uses `-z` and a space class between `in` and `` `[cases]` ``. But `model calls goes in` is still literal spaces, and the paragraph is already unevenly wrapped (`docs/REFERENCE.md:1036`, where "calls" sits at the end of a line). A later change that reflows it would fail the check although the sentence is intact. Use:
  `grep -qzE 'model[[:space:]]+calls[[:space:]]+goes[[:space:]]+in[[:space:]]+`\[cases\]`[[:space:]]+instead' docs/REFERENCE.md`

- SHOWN: the case-insensitive `Makefile` double read in `_task_names()` is not fixed. On macOS and Windows, `readiness` lists each task twice under `candidates`, the new `cases` key included. The new test compares sets, so it hides this. — the person sees it still stands, and it is filed below.
- SHOWN: the real-reply rule is narrowed on purpose, and it has no test. — it lightens review, so the person should know that invented replies alone are no longer a fault. A reviewer must quote a missing shape to ask for real replies.

**For the person at ship:** look first at `scripts/sdlc.py` (`CANDIDATE_KEYS`) and the slow-gate bullet in `skills/setup/drafts.md`. After those, read the rule's new wording in `plugins/factory/agents/reviewer-test.md`. No published interface needs prior approval. `readiness`'s `candidates` gains a key, which the intent's *Contracts* names, and every existing key keeps its meaning.

- IMPACT: patch — a host's setup now points a paid eval suite to `[cases]`, the docs say so, and review asks for real replies less often. No key, template heading or command changed meaning.

- UNDONE: `_task_names()` reads `Makefile`, `makefile` and `GNUmakefile` each by `is_file()`, so on a case-insensitive filesystem (macOS, Windows) one `Makefile` is read twice and `readiness` lists each of its tasks twice under `candidates`. Not this change's: its test compares sets, as `test_candidates_come_from_the_repos_own_task_files` already did. → nit: scripts/sdlc.py: `_task_names()` lists a Makefile's tasks twice on a case-insensitive filesystem {readiness S low}
