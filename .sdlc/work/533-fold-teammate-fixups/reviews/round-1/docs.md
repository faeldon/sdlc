VERDICT: CHANGES

- CHANGE: [context] skills/close/pull-request.md:16: it says "`--check` writes and fetches nothing". `--check` now does fetch: when the change's branch on the remote holds commits this clone lacks, `_read_fixups()` fetches them into a temporary folder that is removed once read. Edit it to say "`--check` writes nothing here: it fetches only a teammate's commits on the change's branch, into a folder it removes, and never the base branch". The rest of the sentence, about `unknown` and the base branch's new commits, still holds. Make the same fix in `_close_pr()`'s docstring at scripts/closing.py:2122, "writing nothing, not even a fetch".

## Notes

**Done well**
- `docs/REFERENCE.md`, *A teammate's commits*, covers what a team needs: the question, the credit lines, that nothing is gated or reviewed here, what is refused and the way on, and that the teammate takes the branch again.
- The old limit "aren't taken up" was replaced with the two real limits: GitHub merging before close folds, and the unsigned change commit.
- The lifecycle comments, `docs/PROCESS.md`, `AGENTS.md` and `--approved`'s help were all updated for the fold.

**Read**
- **Docs:** `AGENTS.md`, plus the parts of `docs/REFERENCE.md`, `docs/PROCESS.md`, `skills/close/pull-request.md` and `skills/close/SKILL.md` that bear on the change. I searched `README.md`, `docs/CONTRIBUTING.md` and `docs/FEATURES.md` for related terms rather than reading them whole, and found nothing this diff makes false.
- **Change records:** `intent.md`, `spec.md`, `plan.md` and `checks.md`; I only looked at the head of the gate record.
- **Commands:** `git status`, `git diff` (the docs, `scripts/closing.py`, `scripts/run_records.py`, `scripts/sdlc.py`), `rg` and `sed`. I ran no tests or gate.
