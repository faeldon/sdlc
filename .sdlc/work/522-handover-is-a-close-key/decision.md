DECISION: READY

**Why:** `commands.land_deploy_handover` is now in `CLOSE_KEYS`, in the position the intent's Approach gives, with a test covering set, changed, removed and left as forked. All five round 1 reviews pass, the round gate is green, and there is no `notes.md` or `decisions.md`, so nothing is left undone or undecided.

**Open items:** none. No reviewer asked for a change.

**Decisions to confirm:** none.

**For the person at ship**
- **Look first:** `plugins/factory/scripts/landing.py`, `CLOSE_KEYS` and the comment above it. This is a `[review] sensitive` file, and the tuple now ends in `# fmt: skip`.
- **Approved contract:** the landing gains one more `commands` signal, so a change that sets, changes or removes this key no longer auto-approves and autopilot holds it. You approved this in the intent's *Affected* contracts and Approach. Close's own reading of the key is unchanged.
- **Signal wording:** when the base doesn't have the key, the signal reads `unset → [77]`, as the Approach says. The Outcome's `[] → [77]` appears only when the base sets `[]` explicitly.
- **Minor nit not filed (docs, F1):** the lead-in at `docs/REFERENCE.md:150` still says "a key a close reads for what it runs". The parenthetical after the new key keeps it accurate.
- **Gate scope:** the recorded gate is `./check.sh --round`, not the full suite.

- IMPACT: patch — the landing now flags a change to an existing key that it previously let through unshown; nobody has to change anything.
