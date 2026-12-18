ACCEPT: PASS

## Attempt 1

Held: Skills read the sweep: `for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -q 'scripts/factory.py sweep$' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'After a context summary, and before answering "what'"'"'s next",' || exit 1; done` isn't read-only: `$` outside single quotes
Build: 42d78ca2c5448899
By: precheck

- held: Skills read the sweep: `for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -q 'scripts/factory.py sweep$' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'After a context summary, and before answering "what'"'"'s next",' || exit 1; done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 42d78ca2c5448899

- Skills read the sweep: exit 0, passed
    (no output)
- Docs name the stalled reading: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: ce24a20ab2857017
By: train

- Skills read the sweep: exit 0, passed
    (no output)
- Docs name the stalled reading: exit 0, passed
    (no output)
