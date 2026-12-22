ACCEPT: PASS

## Attempt 1

Held: The docs name the skill and the panel: `joined() { tr -s '[:space:]' ' ' < "$1"; } reference=docs/REFERENCE.md readme=plugins/factory/README.md orienting=plugins/factory/prompts/orienting.md joined AGENTS.md | grep -qE "and the factory's (\`[a-z]+\`,? (and )?)*\`instruct\`" || exit 1 joined "$readme" | grep -qF '/sdlc-factory:instruct' || exit 1 joined "$reference" | grep -qF '/sdlc-factory:instruct' || exit 1 part=$(joined "$orienting" | sed 's/.*### How to check //; s/ ### .*//') printf '%s' "$part" | grep -qF '/sdlc-factory:instruct' || exit 1 if printf '%s' "$part" | grep -qF 'Words about the queue'; then exit 1; fi for file in AGENTS.md "$readme" "$reference" "$orienting" scripts/board.html; do if joined "$file" | grep -qF 'Focus priorities'; then exit 1; fi done` isn't read-only: `(` outside single quotes
Build: f6557bd97261966d
By: precheck

- held: The docs name the skill and the panel: `joined() { tr -s '[:space:]' ' ' < "$1"; } reference=docs/REFERENCE.md readme=plugins/factory/README.md orienting=plugins/factory/prompts/orienting.md joined AGENTS.md | grep -qE "and the factory's (\`[a-z]+\`,? (and )?)*\`instruct\`" || exit 1 joined "$readme" | grep -qF '/sdlc-factory:instruct' || exit 1 joined "$reference" | grep -qF '/sdlc-factory:instruct' || exit 1 part=$(joined "$orienting" | sed 's/.*### How to check //; s/ ### .*//') printf '%s' "$part" | grep -qF '/sdlc-factory:instruct' || exit 1 if printf '%s' "$part" | grep -qF 'Words about the queue'; then exit 1; fi for file in AGENTS.md "$readme" "$reference" "$orienting" scripts/board.html; do if joined "$file" | grep -qF 'Focus priorities'; then exit 1; fi done` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: 19f68caffe7a1a72

- The docs name the skill and the panel: exit 0, passed
    (no output)
