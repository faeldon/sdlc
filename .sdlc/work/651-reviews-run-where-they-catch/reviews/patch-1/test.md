VERDICT: PASS

The patch-round gate (`build/patch-1.gate.md`) is PASS with exit 0 and the tree unchanged. I also ran `tests/test_patch_round.py -k "security_read or say_who_reviews or not_reviewed"` myself: 3 passed.

D1 is the rule that a due patch round touching a `[review] sensitive` path also gets a `security` review. Each part of it has a test that fails without it:
- **Person's round on a sensitive path:** `test_a_due_round_on_a_sensitive_path_gets_a_security_read` asserts the roles are `["code", "security"]` and the why names the sensitive path.
- **Panel without security:** the same test, with a reviewer list of only `code` and `test`, asserts the roles stay `["code"]`.
- **Train round building a kept line:** the same test asserts `security` is among the roles and missing.
- **Train round that only fixes a red gate:** the same test asserts `next == "check"` with `security` alone. Off a sensitive path, `test_an_empty_or_gate_fault_patch_round_is_not_reviewed` still covers no reviewer.
- **Question and preview wording:** `test_the_patch_question_and_preview_say_who_reviews` pins "…and security on its sensitive path" in both the details and the preview.
- **Landing question clauses:** the pins in `tests/test_land.py` and `tests/test_train.py` match the new `PATCHED_SAID` and `PATCHED_KEPT_SAID` text.

The builder's report says it broke each guard and watched its test go red. I did not rerun those breaks.

## Notes
- NIT: tests/test_patch_round.py:1250: the train red-only case on a sensitive path is tested with `security` in the panel only; a panel without `security` gives `with_security([], …)` an empty roles list on a due round, and no test pins what the round does then {tests S low}
- NIT: tests/test_patch_round.py:1218: the new test packs four scenarios into one function, so the first failing assert hides the rest {tests S low}
- Tests run: the three above, 3 passed. The round gate covers the rest. `checks.md` is unchanged this round.
