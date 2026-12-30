VERDICT: PASS

## Notes

- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- There is no spec, because this is Tier 1. I used the intent's Approach as the end-to-end path.
- The register on issues needs a live GitHub to run for real. I ran the closest path the change's own tests exercise, which uses the fake `gh`.
- The builder added a body-marker rule beyond the Approach's checks (decision D1, default). It only ever stops a write, so it can't cause one. I take no issue with it.
- The same skip-for-good fault is in `_post_once()`, which handles design notes and triage verdicts. It is outside this change's files and is already listed in `notes.md` (D3).
- The builder's `_forget_holder()` fix (D2) is covered by the nit-theme and kind cases of the A, B, A, B test.

## Evidence

I read `intent.md`, `decisions.md`, the build's round-1 notes and the gate record. The gate record shows `GATE: PASS` for `./check.sh --round --remote`, exit 0. I didn't run the gate or the whole suite again.

I ran only the tests this change touches: `tests/test_register_github.py` and `tests/test_register_move.py`, on the fake `gh`, with `-n` set from `SDLC_CPUS`. All 130 passed. They cover each Outcome line in the intent:
- A new title or kind reaches the issue's title and body.
- An edit that keeps both makes no extra call.
- An issue someone else filed, and one a change has taken, keeps its words.
- Text, priority and theme set A, B, A, B read back correctly.
- A run stopped at any write and rerun writes nothing twice, with and without a lagging listing.

The `test_register_move.py` change is legitimate. It looked the issue up by its first title after the entry had been retitled, which was the first fault itself. It now finds the issue under its new title and asserts the old title is gone.

The builder also reports breaking each guard on purpose and watching the matching test fail, ten breaks in all. I didn't repeat them, because that would mean editing files, which this check doesn't do.
