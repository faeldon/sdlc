I've finished checking the diff. One small gap remains, a nit and not a blocker. Here is the review.

VERDICT: PASS

- NIT: plugins/factory/scripts/landing.py:957: `CLOSE_HIDDEN` leaves out category `Cc`. `json.dumps(..., ensure_ascii=False)` escapes only characters below U+0020, so DEL (U+007F) and the C1 controls (U+0080–U+009F) still reach the question raw. U+0085 (NEL) is a line break to Python's `str.splitlines()` (`"a\x85b".splitlines() == ['a', 'b']`), the same break the change closes for Zl and Zp. U+009B is an 8-bit CSI to terminals that act on C1 controls. The fix is to add `"Cc"` to `CLOSE_HIDDEN` and a `\x85` case to `test_a_close_value_escapes_hidden_characters`. A plain value still renders byte for byte, because `json.dumps` has already escaped every Cc below U+0020 {robustness S med}

## Notes

**Trust boundaries the diff touches.** There is one. A change's own `.sdlc/config.toml` comes from the builder, so it is untrusted text. It is parsed by `tomllib` and its close keys (`land_deploy`, `close_cleanup`, `git.push`, …) are rendered by `_close_value()` into the `commands` signal of the landing's WAIT. That text is what the person reads before saying yes to a close that runs them.

- **Spoofing and tampering (STRIDE).** The danger is a value that reads differently from what `sh -c` will run: a right-to-left override that reorders the line, a zero-width character inside a word, or a separator that breaks the line. The change escapes Cf (bidi overrides and isolates, ZWJ/ZWSP, BOM, soft hyphen, tag characters past the BMP), Zl and Zp as `\uXXXX` / `\UXXXXXXXX`. It does this after `json.dumps`, which already escapes `"`, `\` and C0 controls.
  - The escape cannot be confused with an input that holds a literal backslash-u: `json.dumps` turns that backslash into `\\`, so the two render differently.
  - The escape adds no characters the WAIT's line-based readers could split on.
  - The risk signal from 452 still fires on any close-key change, whatever the value, so this change makes the value honest without being the only control.
- **What is left.** Only the C1/DEL gap in the nit above is left. I don't rate it Medium or higher:
  - the `commands` signal already stops the batch from approving itself;
  - NEL renders as nothing or a space in most UTF-8 terminals;
  - a forged line still sits inside a question the person must answer.

  Zs spaces (U+00A0, U+3000), the Hangul fillers (Lo) and homoglyphs also pass through. They look like the characters they imitate but cannot reorder or break a line. That is beyond this change's scope and not worth escaping here.
- **The browser tests.** These are test-only code with no security effect:
  - `add_init_script` replaces `navigator.clipboard.writeText` in a throwaway Playwright context;
  - the clipboard permissions are granted only to that context;
  - the board's own code is unchanged, as the constraint requires.

  The browser contexts `_copy_says()` opens are never closed. That is for the test reviewer, not a security point.
- **Other categories.** Nothing in the diff touches secrets, dependencies (only stdlib `unicodedata` is added), auth, destructive operations or agent permissions.

**What I checked and ran:**
- Read `intent.md`, `plan.md`, the gate record (`build/round-1.gate.md`: PASS, `Scope: round`), `git status` and `git diff`.
- Read the caller, `close_keys_set()`, and the signal rendering at `landing.py:1365`.
- Read the register entry 2026-12-19-1 that this change takes in.
- Ran `python3 -I` to confirm how `json.dumps(ensure_ascii=False)` and `unicodedata.category()` treat U+007F, U+0085, U+009B, U+00A0, U+0336, U+E000, U+E0041, U+115F and U+3164, and how `str.splitlines()` treats U+0085 and U+2028.

I did not run the gate.
