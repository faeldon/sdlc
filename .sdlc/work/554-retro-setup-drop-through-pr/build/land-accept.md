ACCEPT: PASS

## Attempt 1

Held: Its limits: `set -e way=$(awk '/^### Landing through a pull request/{p=1; print; next} /^### /{p=0} p' docs/REFERENCE.md) limits=$(printf '%s\n' "$way" | awk '/^\*\*Its limits:\*\*/{p=1; next} p' | tr -s '[:space:]' ' ') test -n "$limits" for name in /sdlc:idea /sdlc:bug /sdlc:triage; do printf '%s' "$limits" | grep -qF "$name" done if printf '%s' "$limits" | grep -qiE 'setup|retrospective|`Drop`|a drop'; then exit 1; fi for name in Sdlc-Counted sdlc-records.json sdlc-retro- sdlc-setup- refs/sdlc/dropped/; do printf '%s' "$way" | grep -qF "$name" done` isn't read-only: `$` outside single quotes
Build: 065b0cd94f5cc8a6
By: precheck

- held: Its limits: `set -e way=$(awk '/^### Landing through a pull request/{p=1; print; next} /^### /{p=0} p' docs/REFERENCE.md) limits=$(printf '%s\n' "$way" | awk '/^\*\*Its limits:\*\*/{p=1; next} p' | tr -s '[:space:]' ' ') test -n "$limits" for name in /sdlc:idea /sdlc:bug /sdlc:triage; do printf '%s' "$limits" | grep -qF "$name" done if printf '%s' "$limits" | grep -qiE 'setup|retrospective|`Drop`|a drop'; then exit 1; fi for name in Sdlc-Counted sdlc-records.json sdlc-retro- sdlc-setup- refs/sdlc/dropped/; do printf '%s' "$way" | grep -qF "$name" done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 065b0cd94f5cc8a6

- Its limits: exit 0, passed
    (no output)
- pr-check: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: c0105e7356e20691

- Its limits: exit 0, passed
    (no output)
- pr-check: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: 2eaa406ebca68df3
By: train

- Its limits: exit 0, passed
    (no output)
- pr-check: exit 0, passed
    (no output)
