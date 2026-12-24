ACCEPT: PASS

## Attempt 1

Held: The docs say GitHub is read: `joined() { tr -s '[:space:]' ' ' < "$1"; } says() { joined "$1" | grep -qF -- "$2" || { echo "$1 doesn't say: $2"; exit 1; }; } never() { if joined "$1" | grep -qF -- "$2"; then echo "$1 still says: $2"; exit 1; fi; } never docs/REFERENCE.md 'never ask GitHub' says docs/REFERENCE.md 'sdlc-pull-requests.json' says docs/REFERENCE.md 'at most once every five minutes' says docs/REFERENCE.md 'the newest 100' says docs/REFERENCE.md '`On the remote`' never AGENTS.md 'read it alone, never the tracker' says AGENTS.md 'sdlc-pull-requests.json' says docs/CONTRIBUTING.md '`open_proposals(base, limit, timeout)`' for key in approved changes_requested behind; do says docs/CONTRIBUTING.md "$key" done says docs/FEATURES.md 'what GitHub says of it now' says docs/FEATURES.md "teammate's open pull request" says skills/status/SKILL.md "GitHub couldn't be read" says skills/status/SKILL.md 'information, never a step' says skills/close/SKILL.md 'once it has merged' never skills/close/SKILL.md 'only close learns that it merged'` isn't read-only: `(` outside single quotes
Build: 2252379ab287d12f
By: precheck

- held: The docs say GitHub is read: `joined() { tr -s '[:space:]' ' ' < "$1"; } says() { joined "$1" | grep -qF -- "$2" || { echo "$1 doesn't say: $2"; exit 1; }; } never() { if joined "$1" | grep -qF -- "$2"; then echo "$1 still says: $2"; exit 1; fi; } never docs/REFERENCE.md 'never ask GitHub' says docs/REFERENCE.md 'sdlc-pull-requests.json' says docs/REFERENCE.md 'at most once every five minutes' says docs/REFERENCE.md 'the newest 100' says docs/REFERENCE.md '`On the remote`' never AGENTS.md 'read it alone, never the tracker' says AGENTS.md 'sdlc-pull-requests.json' says docs/CONTRIBUTING.md '`open_proposals(base, limit, timeout)`' for key in approved changes_requested behind; do says docs/CONTRIBUTING.md "$key" done says docs/FEATURES.md 'what GitHub says of it now' says docs/FEATURES.md "teammate's open pull request" says skills/status/SKILL.md "GitHub couldn't be read" says skills/status/SKILL.md 'information, never a step' says skills/close/SKILL.md 'once it has merged' never skills/close/SKILL.md 'only close learns that it merged'` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: 2252379ab287d12f

- The docs say GitHub is read: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 4af7c04ab114153e
By: train

- The docs say GitHub is read: exit 0, passed
    (no output)
