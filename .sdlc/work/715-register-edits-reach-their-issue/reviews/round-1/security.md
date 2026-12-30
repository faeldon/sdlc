VERDICT: PASS

## Notes

**Trust boundaries checked**
- **The person's text reaching `gh`.** The new title is one argv element after `--title`, in `subprocess.run(["gh", ...])` with no shell. The body still goes in on stdin (`--body-file -`). gh's flag parser takes the value after `--title` even when it starts with `-`, so a title can't be read as a flag. This is the same path `open_holder()` already uses for titles.
- **What GitHub returns, which outside filers can edit.** `retitle()` writes only to `found["issue"]`, the issue whose entry comment `view()` read. That comment counts only when its author's association is in `TRUSTED` (`register_github.py:96`, `:266`), so a non-collaborator can't pick which issue gets rewritten. The issue body is read only to stop a write: the seed-marker check (D1) can only rule an issue out. The labels the checks read (`sdlc`, the kind labels) need triage rights to set. "Whose words an issue holds" is decided first by the trusted entry (`filed_from_itself()` on the entry before and after the edit), then by the `adopt:` record and the change label, as the intent's Constraints require.
- **Records that stop a write from being sent twice.** `_supersede()` drops only keys of the same kind, with three parts, on the same target. That leaves the register move's two-part `move:<id>` marker and the `unlabel:`, `block:`, `rename:` and `close:` records alone. `_forget_holder()` matches `open:`/`open-nits:` records by the recorded number, and `adopt:` records by their last part. `inbox-commit` holds `closing._main_lock()` (`sdlc.py:14355`), so the read-modify-write of `sdlc-register-sends.json` can't race another register write on this machine.
- **Destructive operations.** The new write replaces the title and body of an issue the register opened itself, behind the existing `inbox-commit` yes. GitHub keeps edit history, so the overwrite can be undone. No new deletion, force push or publish is added.
- **Secrets and dependencies.** No secret, token or new dependency is added. The tests use the existing fake `gh`.

**Low / Info**
- **Info: a filer can expose their own issue to a rewrite.** On a machine with no `adopt:` record, once an edit drops the entry's `Issue:` line, a filer who puts `<!-- sdlc:seed:<id> -->` into their own issue body makes the next retitle overwrite their own title and body with the register's text. Only the filer, or someone with write access, can do this, and only to that one issue, which keeps its edit history. Nothing to fix.
- **Info: mentions in titles.** The body template copies `entry['title']` in as it is, so an `@name` in a title is now sent again on each retitle. The text is the person's own and `open_holder()` already does this, so I'm not raising a finding.

**What's done well:** D1's marker check makes the body something that can only stop a write. D2 also fixes holders that were closed and then reused, which was the same kind of fault, wider than the intent described.

**What I checked and ran:** I read `intent.md`, `decisions.md`, the gate record (`build/round-1.gate.md`: PASS, `Scope: round`), and the diff of `scripts/register_github.py`, `scripts/trackers/github.py`, both docs and both test files. I traced the key formats passed to `once()`, the `TRUSTED` filters, `gh` argv construction and `inbox-commit`'s lock. I ran no tests: the gate is green and nothing I flagged needed one.
