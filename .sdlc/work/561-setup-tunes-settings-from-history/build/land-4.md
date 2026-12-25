I resolved the one conflict in `AGENTS.md`, in the "Updates" paragraph, and no markers remain. I ran no tests. The change is a documentation paragraph and the conflict touched no test.

- **From 558 (HEAD side):** I kept its whole paragraph. That includes the `REGISTER_CACHE` / `sdlc-register.json` entry, the "five writes" count, and the shorter ship-marker wording ("written by ship's steps only with `--shipping`").
- **From 561:** I carried over only its addition. The paragraph now ends "setup stops on `update --installed`'s `restart_first`; `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`)", followed by the REFERENCE.md pointer.
- **What I dropped:** the older paragraph text from 561's side. It still said "four writes" and used the old ship-marker wording, which 558's HEAD side had already updated.

I noticed nothing else to report.

## Evidence

```
$ ! grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md
```
