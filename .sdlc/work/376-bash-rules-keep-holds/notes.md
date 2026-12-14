# Notes

- [x] Matcher drift on a later `claude`: since D1, `deny` and `ask` rules always fall back, so → seed: 2026-12-14-27
  drift can no longer unbind one; a later release that matched the wrapper could still make a
  host's narrow `allow` rule stop matching under `auto`, sending a call to the classifier. A
  follow-up could rerun the capture's recipe as a person's step on each `claude` update. Not in
  this change's scope.
- The capture's recipe uses `touch`, not the spec's `echo`: under `default`, `echo` is read-only
  and runs unasked, so `plain` ran and the run said nothing about the allow rule. That first run
  still showed the deny rule refusing `echo sdlc-denied` while the wrapper's script began
  `source …`, the same finding. Also seen: an `ask` Bash rule is refused under
  `bypassPermissions` in `-p` (the fixture's `asked` row), and `--permission-mode default` is
  accepted though `claude --help` lists `manual`.
