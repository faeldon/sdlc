VERDICT: PASS

I found no Critical or Required findings. I read the diff and the round-1 gate record, which shows PASS. I ran no tests myself.

- **Requirements covered:** The wording now says close takes the entry out of the register, in the guide, the template and the idea skill. The `sdlc.py` refusals and the `tests/test_bugs.py` pins match.
- **Prompts:** The arbiter and all seven reviewer prompts carry the same extended gate clause.
- **No stale wording left:** A grep of `docs`, `guide`, `templates` and `skills` finds no remaining "retires at ship" or "removes it at ship" wording.
- **`checks.md` and RECOVER:** `checks.md` covers the wording that only a revert could break. The builder's report says it put "at ship" back, saw the check fail, then restored the text. The `- RECOVER:` line for `templates/` is left to the approver, and `plan.md`'s Rollback gives its text.

## Notes
- The change also fixes `docs/REFERENCE.md`, which the intent didn't name. `plan.md` records it.
- Done well: the builder's first `checks.md` check passed when it should have failed, because "at ship" was split across a line break. The builder noticed and fixed it by joining lines before searching.
- Ran: `git diff`, `grep` and a read of the gate record. I did not run `checks.md` or the gate.
