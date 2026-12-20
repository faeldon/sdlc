I've fixed all three kept changes from round 1, and the full gate passes again (7436 passed, 69 skipped, ruff clean, both manifests valid).

## The kept changes

- **code, `factory.py`, the clarified finding's walk (R2):** you were right that a blank line counted as indented, so the sub-line landed after the blank line, just before the next entry. The walk now stops at the first line that is blank or not indented, using `lines[end][:1] in (" ", "\t")`. `test_tell_answers_a_finding_with_a_clarified_text` now runs two cases: the next entry straight after the finding, and after a blank line. It also checks the RISK line sits just above the sub-line. Before the fix, the blank-line case went red on its placement assertion: line 8 was the blank line, not the sub-line. That run was the code broken, so it is this test's proof. It is green after the fix.
- **docs, `docs/REFERENCE.md` *Your instructions*:** the paragraph now lists a clarified line's `clarified from:` words before its how-to-check words, and points to *A factory run's words mid-run*.
- **docs, `docs/REFERENCE.md` *Directions*:** the lead now says the line holds the person's words or, with `--clarified`, a text they approved as shown.

## Other changes

- `plan.md`: its *Reused* note now says the finding's run is walked as `ledger_risk()` walks it, except that a blank line ends it.
- The first gate run this round failed on one line over 100 characters in the updated test's docstring. I rewrapped it, and the rerun is green.

The `tell` tests pass (15, including the new blank-line case). The three `checks.md` sections still pass, and no test pins the REFERENCE wording I changed. `notes.md` is unchanged.

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "tell" tests/test_factory_edits.py
$ uv run --quiet --script scripts/sdlc.py accept 497
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 497
```
