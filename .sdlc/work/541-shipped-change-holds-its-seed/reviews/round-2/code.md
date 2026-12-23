VERDICT: PASS

The one change kept from last round was made. `docs/REFERENCE.md` (lines 1453-1455) now says the Seeds button counts seeds "that no change holds, whether open or shipped and not yet closed". This agrees with the new sentence at lines 1125-1127 on what holds a seed, and the rework raises nothing new.

## Notes

- NIT: scripts/sdlc.py:15373: `status`'s `■ Bugs` line still builds `fixing` from `a["open"]`, so a bug that a shipped, unclosed change fixes is counted as open there while Next up counts it as being built. This was already so, and the intent keeps `open`'s readers unchanged; using `a["holding"]` here would make the two agree {robustness S low}
- NIT: plugins/factory/scripts/factory.py:11916: the seed path's refusal says "already taken by open change NNN", which now also covers a shipped change waiting on its close {style S low}

**Done well:** the rework is a tight edit that uses the same wording for a held seed as the rest of the section.

**Commands run:** `git status --short`, `git diff --stat`, `git diff -- docs/REFERENCE.md`, a read of `build/round-2.gate.md` (GATE: PASS, `./check.sh --round`, scope round), and `grep` to confirm both nits are still true. I ran no tests, since the rework is documentation only.
