- KEPT: security: C1: plugins/factory/scripts/factory.py:1995: the narrowed `SECRET_NAME` ends with `(?![A-Za-z0-9_])`, so a name with a suffix after the secret word is no longer redacted (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`, `token_value`, `password_file`). 244's pattern caught these, and the record is committed and pushed. Keep the wide match and carve out only the `tokens` plural or a numeric/boolean value, then add the redacted cases to the test.

## Notes
I ran nothing. I read the pattern and the diff.

For `SECRET_KEY_BASE`, the `secret` alternative is followed by `_`, so the lookahead rejects it. The `secret[-_]?key` alternative matches `SECRET_KEY` and is followed by `_`, so the lookahead rejects that too. `DB_PASSWORD_PROD` fails the same way.

The intent only asks that `max_tokens` and `num_tokens` survive while token, secret and password values are still redacted. A suffix such as `_PROD` or `_BASE` is not part of that carve-out.
