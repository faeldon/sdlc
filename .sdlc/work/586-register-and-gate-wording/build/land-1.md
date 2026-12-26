`.sdlc/setup.json` is resolved. It parses as JSON, and `sdlc.py drift` no longer reports `guide-changed`.

**What conflicted.** Only the `docs.process.guide` hash. 584 and 586 both edited `guide/process.md`, so each recorded a different hash of it. 584 recorded `sha256:179d83c350d62993` and 586 recorded `sha256:11baa14d884501d5`. Neither is right for the merged guide.

**What I did.**
- **`docs.process.guide`:** I set it to `sha256:ff32fb8356905236`. That is the hash of the merged `guide/process.md`, computed with the script's own `unit_hash`. It records what the merged guide actually is, so this is a recomputed value and neither side's.
- **586's other change to this file:** its `templates.inbox.md` hash change (`77c328fc…` → `78e2543777b42790`) didn't conflict, so I left it as merged.

**Not kept.** Nothing. Every change's intent holds.

**Noticed and left alone.** Nothing else came up. The only `drift` output left is the unrelated `.sdlc/PRODUCT.md` "differs" entry, which I didn't touch.

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py drift
$ python3 -c "import json;json.load(open('.sdlc/setup.json'))"
$ ! grep -n '<<<<<<<\|>>>>>>>' .sdlc/setup.json
```

I ran `drift` piped through `grep -c`, which printed 0 matches for `guide-changed`. The citation above is the same command unpiped. I ran no tests, because only the JSON manifest changed.
