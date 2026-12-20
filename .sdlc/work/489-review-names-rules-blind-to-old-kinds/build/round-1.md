I added the bullet to `.sdlc/REVIEW.md` and it passes its acceptance check and `tests/test_defaults.py`. The work is uncommitted for the landing. I didn't run the full gate. The intent's Approach asks for it, but the script's gate runs it on this round anyway.

This change is Tier 1, though the prompt called it Tier 2. The Approach touches one file, so I wrote no `plan.md`.

**What changed:**
- **The bullet:** "A new rule blind to a kind already there", worded as the intent's Outcome has it. It is the last item in `## Pass 1 — Correctness`, right after "Two versions of the plugin's code in one run", wrapped at the file's width. It doesn't repeat `guide/review.md`.
- **The check:** a new `checks.md` in the change folder. It looks for the bullet's opening words inside Pass 1, with line breaks joined first so rewrapping the text can't break it. It failed (exit 1) before the edit and passed after.

**Tests:** `tests/test_defaults.py` passed, 129 tests, which shows the review doc still holds only this repo's own rules. This requirement only a deliberate revert could break, so it is proved by the check in `checks.md`, not a test in the suite.

Nothing is left in `notes.md`, and I raised no decisions.

- UNTESTABLE: none

## Evidence

```
$ awk '/^## Pass 1/{p=1} /^## Pass 2/{p=0} p' .sdlc/REVIEW.md | tr -s '[:space:]' ' ' | grep -qF '**A new rule blind to a kind already there.** A reading over the decision ledger, a run'"'"'s records or a change'"'"'s stages'
$ uv run --group dev pytest -q tests/test_defaults.py -n "${SDLC_CPUS:-2}"
```
