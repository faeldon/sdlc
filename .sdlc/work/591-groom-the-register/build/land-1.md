I resolved both conflicts in `scripts/sdlc.py`. Each one was two adjacent additions, so I kept both sides. I ran no tests, only a compile check.

- **`status` printing (around line 17409).** I kept 589's `Register move:` line from `a["register_move"]` and 591's `Groom due:` line from `a["groom_due"]`. The register move prints first, then the groom nudge, so each is still shown on its own.
- **`status` data gathering (around line 17668).** I kept 589's `a["register_move"] = record_said(..., "register")` and 591's `a["groom_due"] = groom_due(home, cfg)` with its comment. Both are set one after the other.

I didn't touch anything from 602, 609 or 610. They don't conflict here.

I noticed nothing else to flag.

## Evidence

```
$ grep -c '^<<<<<<<\|^>>>>>>>' scripts/sdlc.py
```
This printed 0, so no conflict markers are left.

```
$ python3 -m py_compile scripts/sdlc.py
```
This exited 0, so the file compiles.

```
$ grep -n "^def groom_due\|^def record_said" scripts/sdlc.py
```
This showed that `record_said` (line 5848) and `groom_due` (line 13275) are both defined.
