ACCEPT: PASS

## Attempt 1

Held: start has no spec purpose: `uv run --quiet --script plugins/factory/scripts/factory.py start --help | grep -qF -- '--for {build}'` isn't read-only: `uv` isn't a read-only program the list names
Build: 7370be7670b6bad3
By: precheck

- held: start has no spec purpose: `uv run --quiet --script plugins/factory/scripts/factory.py start --help | grep -qF -- '--for {build}'` isn't read-only: `uv` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: 7370be7670b6bad3

- start has no spec purpose: exit 0, passed
    (no output)
- AGENTS.md names no factory spec skill: exit 0, passed
    (no output)
- the docs name the rewrite: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 111888dbfb29ddbe
By: train

- start has no spec purpose: exit 0, passed
    (no output)
- AGENTS.md names no factory spec skill: exit 0, passed
    (no output)
- the docs name the rewrite: exit 0, passed
    (no output)
