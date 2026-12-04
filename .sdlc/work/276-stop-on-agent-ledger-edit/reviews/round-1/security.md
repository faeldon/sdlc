VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:4198: Problem: the restore copy `runs/<name>.before` can be supplied by the agent. It isn't in `WATCHED`, it isn't vouched, and `session_edits()` writes it only `if ... not copy.exists()`. Exploit: a builder (which has Write and Bash) writes its own `runs/decisions.md.before` holding the ledger with its `→ decided:` tick, in this session or an earlier one, then ticks `decisions.md`. The script keeps the agent's copy, and `edit_problems()` (line ~4229) tells the person to "restore it (as it was: runs/decisions.md.before)". Following that advice puts in place the very answer the check exists to refuse. The same path also cites a stale copy left from an earlier incident that the person has since cleared: restoring that one would wipe answers the person gave in between. Fix: tie the copy to the record. Either write it every time a section is recorded, to a name unique to the session (e.g. `runs/<name>.<session>.before`), or make `edit_problems()` cite a copy only when its sha256 equals that section's `WAS:` digest and otherwise say "restore it to WAS <digest>". Add a test where a pre-placed `.before` is not offered as the restore source.

## Notes

**Trust boundary.** The untrusted party is the builder's and the resolver's session. Both can write anywhere in the change's worktree, the change folder included, and both have Bash. The asset is the person's answers in `decisions.md` and the approved `spec.md`.

STRIDE, briefly:
- **Tampering:** this is the change's subject. It is covered by comparing the files' bytes before and after each session in `cmd_agent()`. The record watches itself, so a session can't clear an earlier stop by deleting or rewriting `runs/edited.md`. A forged record is refused by `RECORD_GLOBS`/`forged_records()` and by `vouched()` in `edit_problems()`.
- **Repudiation:** each section names the role, the task and the session.
- **Elevation:** an agent "answering for the person" is the threat. It is closed except for the restore path above.

**Medium:**
- An agent can edit after its session has ended, through a detached child (`nohup … &`, or `setsid` launched through Bash). The snapshot after the session is taken once, when `_claude()` returns. A write landing after that, before the next session's "before" snapshot, is taken for the script's own write. Possible fix: in `session_edits()`, also compare the next session's "before" snapshot against the last "after" snapshot this script recorded. That would need a stored hash, the option D2 set aside. This sits in the same class of same-user, deliberate evasion that AGENTS.md already accepts for autopilot's marker, so I'm noting it, not blocking on it. It's worth one sentence in the README so nobody reads the check as a sandbox.
- If `session_edits()` itself raises something other than `OSError` inside `_vouch()` (e.g. a `UnicodeDecodeError` can't happen, because of `errors="replace"`), the agent's reply is never filed. That's acceptable, but the order is subtle.

**Low:**
- A builder can still reach another change's worktree by absolute path through Bash, and only its own folder is watched. That's out of the intent's scope.
- `copy.write_bytes()` and `path.write_text()` follow a symlink the agent planted under `runs/`. This gives the agent nothing it couldn't already do as the same user, so there's no privilege gained.
- NIT: plugins/factory/README.md:477: say that the check compares the files before and after each session and isn't a sandbox: a detached process the agent started writes after the snapshot {docs S med}

**Done well:**
- The record watches itself, so a stop can't be cleared by a later session.
- The agent's reply is still filed for the person, while the run stops.
- The stop is never mendable.
- `RECORD_GLOBS` and the vouch cover forgery.
- Watching only the roles that can edit (D1) matches the agents' actual tool lists: only `builder` and `resolver` have Edit/Write. Reviewers with Bash are an accepted gap.

**Checked:**
- Read `intent.md`, `plan.md` and `decisions.md` (Tier 1, so there's no `spec.md`), the full diff, and the new tests.
- Read the tools in the agents' frontmatter.
- Read the `_claude()` timeout handling.
- Read the gate record `build/round-1.gate.md`: PASS, exit 0.
- I ran no tests myself.
