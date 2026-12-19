I built the fix: a citation like `$'\u00a0'` now matches the call the session recorded with the non-breaking space itself, and the reverse. The evidence, modules and agent test files pass (444 tests), and ruff check and format are clean on both changed files. I didn't run the full suite; the gate will.

**What I built**

1. **The match key** (`plugins/factory/scripts/evidence.py`). A command with a `$'…'` word or a non-ASCII space is now read the way the shell reads it:
   - `$'…'` words are decoded by bash's ANSI-C rules (`\uXXXX`, `\UXXXXXXXX`, `\xHH`, octal, `\cX`, `\t`, `\n`, `\'`, `\\` and the rest) and written back in one standard form.
   - Inside any quotes, a non-ASCII space is part of its word.
   - Runs of ASCII whitespace still collapse, as before.
   - A quote left open is read exactly as before.
   - Any other command goes through the old code path unchanged, so its key is exactly what it was.
2. **Matching parts of a call.** Parts of a chained call now use the same quote-aware reading, so a quoted non-breaking space isn't split there either.
3. **Refusal messages.** Every refusal that quotes a command shows a non-ASCII space as its `\uXXXX` escape. The rule is now described once in the module's docstring.

**The open question in the intent:** the record (`build/*.evidence.md`) stores each call as the session ran it, and keys are built when comparing, so the decode runs on both sides. The only stored value that changes is the citations digest (`Replaced:`), and only for citations holding a `$'…'` word or a quoted non-ASCII space.

**Tests added**, in `tests/test_evidence_record.py`. The intent named `tests/test_evidence.py`, but that file tests a different module (this repo's own `.sdlc/evidence.py`); the factory's evidence tests live here.
- `test_an_ansi_c_word_keys_by_its_value`: each escape matches its character either way round; near misses still differ (`\u00a0` vs `\u00a1`, `\u00a0` vs a space, one backslash vs two); an unclosed `$'` and ordinary commands keep their old keys.
- `test_a_quoted_non_ascii_space_is_part_of_its_word`: a non-breaking space inside `'…'`, `"…"` and `$'…'` stays in its word; outside quotes it still splits words.
- `test_a_citation_with_an_ansi_c_escape_matches_its_call`: the case from issue #474 end to end, either way round and as part of a chain; a near miss is still refused, with the call's space shown as `\u00a0`, including in the "can't split" refusal.

All three failed before the fix for the expected reason: the recorded call was keyed as `$' '`.

**`plan.md`:** written, though this is Tier 1, because the task asked for it. Nothing departed from it.

**`notes.md`:** two unticked items.
- The code that splits a call into parts, and the check for a citation running onto the next line, still read `$'it\'s'` as if `\'` closed the quote.
- A decoded `\u2028`, `\x85` or `\x1c` breaks a line in the record, so a citation of such a call wouldn't match.

- DECISION: [default: spec] Let a quoted non-breaking space stop matching a plain space? The intent's second outcome ("part of its word") and third ("every citation that passes today still passes") conflict for `'a<NBSP>b'` cited as `'a b'`, which matches today. Going ahead with the second outcome unless told otherwise.
  - OPTION: part of its word — the shell runs different words, so the match was wrong; a citation that retyped the space as a plain one now fails
  - OPTION: keep reading it as a space inside quotes — nothing that passes today fails; two different commands still match
  - WHY: the intent's constraint says nothing may pass unless the shell would run the same words

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py tests/test_factory_agent.py
$ cd <path-to-clone>/.claude/worktrees/477-ansi-c-citation-matches && git diff --stat && uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
```
