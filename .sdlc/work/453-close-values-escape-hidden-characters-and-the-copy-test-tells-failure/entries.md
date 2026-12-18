# 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure — entries

Retire 2026-12-18-24: taken in by 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure
Retire 2026-12-19-1: taken in by 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure

## [2026-12-19-3] [nit] `CLOSE_HIDDEN` leaves out category `Cc`.

Raised by the security review of 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure, round 1: plugins/factory/scripts/landing.py:957: `CLOSE_HIDDEN` leaves out category `Cc`. `json.dumps(..., ensure_ascii=False)` escapes only characters below U+0020, so DEL (U+007F) and the C1 controls (U+0080–U+009F) still reach the question raw. U+0085 (NEL) is a line break to Python's `str.splitlines()` (`"a\x85b".splitlines() == ['a', 'b']`), the same break the change closes for Zl and Zp. U+009B is an 8-bit CSI to terminals that act on C1 controls. The fix is to add `"Cc"` to `CLOSE_HIDDEN` and a `\x85` case to `test_a_close_value_escapes_hidden_characters`. A plain value still renders byte for byte, because `json.dumps` has already escaped every Cc below U+0020

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure (contract)
