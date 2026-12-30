VERDICT: PASS

I checked the docs against the diff and found nothing false and nothing a reader needs that is missing. I read the code only to confirm what the docs claim. The checks below came out as stated.

- **Ten-second limit:** `ROLE_TIMEOUT = 10.0` in `closing.py` matches the "within ten seconds" in REFERENCE.md.
- **Role read:** `gh repo view --json viewerPermission` is what `github.py` runs.
- **`git.direct` warning:** `sdlc.py` warns on any value other than the roles it allows, as REFERENCE.md says.
- **Tracker interface:** CONTRIBUTING.md documents the new `permission(timeout)` method.
- **`close` skill files:** `skills/close/SKILL.md` and `pull-request.md` describe the `direct.offered` answer and the `--way direct` call.
- **Landing signal:** the factory README and land `SKILL.md` list `git.direct` among the keys that raise a `commands` signal.
- **Trailer and state:** `FEATURES.md` covers `Sdlc-LandedVia: way=direct`, and `PROCESS.md` covers the new `direct` state.

## Notes
- NIT: AGENTS.md:394-413: the "Only the named steps push" bullet was re-wrapped at a different width, so most of its lines show as changed and the real addition is hard to see. The content is correct. {docs S low}
- NIT: docs/REFERENCE.md:165-166: the `commands`-signal sentence is now one very long line. {docs S low}
- Done well: the new rules are each written once in REFERENCE.md. AGENTS.md, the skill files and the factory README only point to it. The REFERENCE.md text states plainly that the key is no boundary and that GitHub's reply to the push is the authority.
- Not checked: I did not run any commands or tests. I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the diff.
