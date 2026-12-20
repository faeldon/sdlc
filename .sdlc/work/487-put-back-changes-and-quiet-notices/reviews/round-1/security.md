VERDICT: PASS

## Notes

**Trust boundaries the diff touches.**
- **Git reads in `scripts/sdlc.py:put_back()`.** These run from `status` and the board. The branch name and the base branch name go into `git log --grep=^Close <branch>$` and `git show refs/heads/<branch> refs/heads/<branch>:<work>/<branch>/intent.md`. Both commands take their arguments as a list with no shell, through `_git()`. Every ref starts with `refs/heads/` and the pattern sits inside `--grep=`, so a name starting with `-` can't be read as an option. The branch name comes from the change's own folder and the base branch from the repo's config, both already trusted.
- **What git returns goes to `factory_records.landed_tip()`.** That function is pure: a substring test and a line-by-line `key: value` split, with no YAML, `eval` or template. A crafted commit message or `intent.md` can only switch one hint between `/sdlc-factory:land` and `/sdlc:close`. It can't run anything.
- **`CLAUDE_SEEN` in the git common dir.** `rules_told()` and `command_slots()` now read it, update it and write it back. Bad JSON or a non-object value is handled: `rules_told()` falls back to a new object, and `command_slots()` ignores `AttributeError` and `ValueError`. Writes go through `_record_write()`, which replaces the file atomically, so a link planted at the path is replaced rather than written through. The file lives in the person's own git common dir, the same place as every other factory record.
- **The board.** The only new field in `/state.json` is a true/false `put_back`, served on `127.0.0.1` as before. The page still builds every node with `textContent`. Nothing sensitive is exposed.

**STRIDE, briefly.**
- Tampering: a hand-written `Sdlc-Landed:` trailer on a hand-shipped branch would make the hint say `/sdlc-factory:land`, the path through the gate. That is the stricter step, so no control is bypassed.
- Elevation: the bug this fixes was itself a gate bypass. `status` advised `/sdlc:close` for a change a train put back, which landed it without the train's tip gate. The change reduces exposure.
- Denial of service: two read-only git calls for each shipped card or status line, with nothing unbounded.
- Information disclosure and repudiation: nothing new.

**Race (Low, no fix needed).** `command_slots()` and `rules_told()` can rewrite `CLAUDE_SEEN` at the same time. The worst case is the note said twice, or a `told` lost so the note is said again. `rules_told()` writes `told` before it returns the note, so the note is never silently dropped, which is what the change's constraint asks.

**Destructive operations.** None. `put_back()` is read-only, and the one new write is the factory's own record file.

**Dependencies.** None added.

**Decisions D1–D4** (the hook stays as it is, pinned by a test) carry no security risk. They are about scope only.

**What I checked.**
- I read `intent.md`, `plan.md`, `decisions.md` and the gate record: `build/round-1.gate.md` is PASS, with `Scope: round`.
- I read the whole non-test diff.
- I compared `put_back()` with the factory's `_unlanded_shipped()` and `_landing_commit()` (it uses the same `--grep` form and the same landing-commit rule).
- I read `_git()` (argument list, no shell, `None` on failure) and `_record_write()` (atomic replace, refuses a link when appending).
- I ran no tests.
