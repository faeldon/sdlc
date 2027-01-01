1 finding:

1. `scripts/sdlc.py:11606`: If the changelog path is an existing directory, the release crashes instead of printing the new refusal. `path.is_file()` is False for a directory, so `_add_section` adds the path to `rel.created`. `write_bytes` then raises `IsADirectoryError`, and `_restore_release` calls `(home / rel_path).unlink(missing_ok=True)` on that directory, which raises again (`IsADirectoryError` or `PermissionError`) outside any handler. `{name}` makes this easier to hit: `changelog = "{name}"` resolves to the unit's own folder, such as `reader/`. Fix: add to `created` only when the path does not exist at all (`not path.exists()`), and report a directory as its own reason.

   Failure scenario: [[release.unit]] name="reader", paths=["reader/"], changelog="{name}" → release runs _add_section → IsADirectoryError on write → _restore_release tries to unlink reader/ → uncaught exception and traceback, with no 'changelog failed:' refusal.
